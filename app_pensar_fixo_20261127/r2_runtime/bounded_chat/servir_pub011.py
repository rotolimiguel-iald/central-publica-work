"""Loopback-only textual deployment of the completed R2 BF16 campaign."""
import argparse
import hashlib
import io
import json
import os
import sys
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "11_scripts" / "treino_recuperavel_pub011"
PLAN = SCRIPTS / "planos" / "integral_r2.json"
sys.path.insert(0, str(SCRIPTS))
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
os.environ["HF_HUB_OFFLINE"] = "1"
import torch
from transformers import TextStreamer
from modelo_treino import Engine, seed_all, state_hash, using_floor
from treinar import _read_static_plan


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load_runtime():
    plan = _read_static_plan(PLAN)
    location = Path(plan["primary"])
    result = json.loads((location / "resultado.json").read_bytes())
    progress = json.loads((location / "progresso.json").read_bytes())
    step = plan["steps"]
    chk = progress["checkpoint"]
    manifest_hash = chk["manifest_sha256"]
    if not (result["completed"] is True and result["step"] == progress["step"] == chk["step"] == step
            and result["canonical_preserved"] is True and result["plan_sha256"] == digest(PLAN.read_bytes())):
        raise ValueError("Completed pinned final campaign required")
    folder = f"step-{step:012d}-{manifest_hash}"
    for root in (location, Path(plan["mirror"])):
        raw = (root / folder / "manifest.json").read_bytes()
        manifest = json.loads(raw)
        payload = (root / folder / "state.pt").read_bytes()
        if not (digest(raw) == manifest_hash and manifest["step"] == step and
                digest(payload) == chk["payload_sha256"] == manifest["sha256"]):
            raise ValueError("Final checkpoint replica failed verification")
    state = torch.load(io.BytesIO(payload), map_location="cpu", weights_only=True)
    pin = state_hash(state["adapter"])
    if not (pin == result["fingerprints"]["adapter"] == progress["adapter_sha256"]
            and state["step"] == step and state["next_batch_sha256"] is None):
        raise ValueError("Adapter does not match final training receipt")
    seed_all(plan["config"]["seed"])
    engine = Engine(plan["config"])
    engine.layers.load_state_dict(state["adapter"], strict=True)
    engine.layers.eval().requires_grad_(False)
    if state_hash(engine.layers.state_dict()) != pin or engine.canonical_read() != result["canonical"]:
        raise ValueError("Loaded tensors failed canonical validation")
    return engine, {"model": "iald-q38-r2-pub011-" + pin[:12], "step": step,
                    "adapter_sha256": pin, "plan_sha256": result["plan_sha256"],
                    "checkpoint_sha256": chk["payload_sha256"], "precision": "CPU BF16 / LoRA FP32"}


def thinking_requested(body):
    options = body.get("chat_template_kwargs", {})
    if not isinstance(options, dict) or set(options) - {"enable_thinking"}:
        raise ValueError("Opções de conversa R2 inválidas.")
    enabled = options.get("enable_thinking", False)
    if type(enabled) is not bool:
        raise ValueError("enable_thinking deve ser booleano.")
    return enabled


class FinalAnswerTokens:
    """Only deliver answer tokens after the model closes its reasoning segment."""
    def __init__(self, tokenizer):
        markers = [tokenizer.encode(tag, add_special_tokens=False) for tag in ("<think>", "</think>")]
        if (any(len(ids) != 1 for ids in markers) or markers[0] == markers[1]
                or [tokenizer.convert_ids_to_tokens(ids[0]) for ids in markers] != ["<think>", "</think>"]):
            raise ValueError("Delimitadores de raciocínio R2 incompatíveis.")
        self.start, self.end = (ids[0] for ids in markers)
        self.visible = False

    def take(self, tokens):
        answer = []
        for token in tokens:
            if token == self.start:
                self.visible = False
            elif token == self.end:
                self.visible = True
            elif self.visible:
                answer.append(token)
        return answer


class ThinkingBudget:
    """Close the current reasoning block within the caller's one generation."""
    def __init__(self, markers, eos_ids, prompt_length, limit, temperature):
        self.start, self.end = markers.start, markers.end
        self.eos = list(eos_ids) if isinstance(eos_ids, (list, tuple)) else [eos_ids]
        if not self.eos or any(type(t) is not int or t < 0 for t in self.eos):
            raise ValueError("Configuração EOS inválida.")
        if len(set([self.start, self.end, *self.eos])) != len(self.eos) + 2:
            raise ValueError("Delimitadores e EOS incompatíveis.")
        self.prompt_length = prompt_length
        self.close_at = limit - max(1, (limit + 3) // 4)
        if self.close_at < 1:
            raise ValueError("Reserva insuficiente para fechamento e resposta final.")
        self.temperature = temperature
        self.hidden = True
        self.budget_closes = 0
        self.eos_closes = 0

    def __call__(self, input_ids, scores):
        emitted = input_ids.shape[1] - self.prompt_length
        if input_ids.shape[0] != 1 or scores.shape[0] != 1 or emitted < 0:
            raise ValueError("Forma de geração R2 incompatível.")
        if emitted:
            last = input_ids[0, -1].item()
            if last == self.end:
                self.hidden = False
            elif last == self.start:
                self.hidden = True
        if not self.hidden:
            if emitted + 1 < self.close_at:
                return scores
            # Do not spend the final reserve on another reasoning block or empty close markers.
            visible = scores.clone()
            visible[:, [self.start, self.end]] = -float("inf")
            if not torch.isfinite(visible).any():
                raise ValueError("Sem token final admissível.")
            return visible
        if emitted + 1 >= self.close_at:
            self.budget_closes += 1
        elif self.temperature == 0:
            if scores[0].argmax().item() not in self.eos:
                return scores
            self.eos_closes += 1
        else:
            # Pool only the framing alternatives before the sampler's temperature warper.
            # A sampled closing marker has no individually knowable source EOS.
            redirected = scores.clone()
            alternatives = scores[:, [self.end, *self.eos]].to(torch.float64)
            peak = alternatives.max(dim=1, keepdim=True).values
            if torch.isneginf(peak).all():
                return scores
            pooled = peak[:, 0] + self.temperature * torch.logsumexp(
                (alternatives - peak) / self.temperature, dim=1)
            redirected[:, self.end] = pooled.to(scores.dtype)
            redirected[:, self.eos] = -float("inf")
            return redirected
        forced = torch.full_like(scores, -float("inf"))
        forced[:, self.end] = 0
        return forced


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass  # Requests can contain private text.

    def send_json(self, status, data):
        raw = json.dumps(data, ensure_ascii=False, allow_nan=False).encode()
        self.send_response(status)
        if getattr(self, "chat_diag", None):
            self.send_header("X-IALD-R2-ID", self.chat_diag["id"])
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def trusted(self):
        return (not self.headers.get("Origin") and
                self.headers.get("Host", "").split(":")[0] in {"127.0.0.1", "localhost"})

    def do_GET(self):
        if not self.trusted():
            return self.send_json(403, {"error": "local server callers only"})
        receipt = self.server.receipt
        if self.path in ("/health", "/healthz"):
            return self.send_json(200, {"status": "ok", **receipt})
        if self.path == "/v1/models":
            return self.send_json(200, {"object": "list", "data": [
                {"id": receipt["model"], "object": "model", "owned_by": "iald"}]})
        if self.path == "/props":
            return self.send_json(200, {"default_generation_settings": {"n_ctx": self.server.window},
                "model_alias": receipt["model"], "modalities": {"vision": False, "audio": False},
                "tools": False, "pensar_chat": True, **receipt})
        self.send_json(404, {"error": "unknown endpoint"})

    def render(self, body):
        if body.get("tools") or body.get("tool_choice") not in (None, "none"):
            raise ValueError("Esta rota R2 atende conversa textual sem ferramentas.")
        messages = body.get("messages")
        if not isinstance(messages, list) or not messages:
            raise ValueError("Mensagens ausentes.")
        safe = []
        for item in messages:
            if not isinstance(item, dict) or item.get("role") not in ("user", "assistant", "system") or item.get("tool_calls"):
                raise ValueError("Papel de mensagem incompatível com a conversa textual R2.")
            content = item.get("content")
            if isinstance(content, list):
                if not all(isinstance(x, dict) and x.get("type") == "text"
                           and isinstance(x.get("text"), str) for x in content):
                    raise ValueError("A rota R2 recebe somente texto.")
                content = "\n".join(x["text"] for x in content)
            if not isinstance(content, str) or any(t in content for t in self.server.framing):
                raise ValueError("Texto inválido ou delimitador reservado.")
            safe.append({"role": item["role"], "content": content})
        thinking = thinking_requested(body)
        effort = {"reasoning_effort": "low"} if thinking else {}
        return self.server.engine.rt.tok.apply_chat_template(
            safe, tokenize=False, add_generation_prompt=True, enable_thinking=thinking, **effort)

    def do_POST(self):
        if not self.trusted():
            return self.send_json(403, {"error": "local server callers only"})
        if self.headers.get_content_type() != "application/json":
            return self.send_json(415, {"error": "JSON required"})
        self.streaming = False
        self.chat_diag = None
        try:
            size = int(self.headers.get("Content-Length", -1))
            if not 0 < size <= 8 * 1024 * 1024:
                return self.send_json(413, {"error": "invalid request size"})
            body = json.loads(self.rfile.read(size))
            if not isinstance(body, dict):
                raise ValueError("Corpo JSON inválido.")
            tok = self.server.engine.rt.tok
            if self.path == "/tokenize":
                if not isinstance(body.get("content"), str):
                    raise ValueError("Texto ausente.")
                return self.send_json(200, {"tokens": tok.encode(body["content"], add_special_tokens=False)})
            if self.path not in ("/apply-template", "/v1/chat/completions"):
                return self.send_json(404, {"error": "unknown endpoint"})
            prompt = self.render(body)
            if self.path == "/apply-template":
                return self.send_json(200, {"prompt": prompt})
            if body.get("model", self.server.receipt["model"]) != self.server.receipt["model"]:
                raise ValueError("Modelo solicitado incompatível.")
            ids = tok.encode(prompt, add_special_tokens=False)
            limit = body.get("max_completion_tokens", body.get("max_tokens", 256))
            if type(limit) is not int or limit < 1 or len(ids) + limit > self.server.window:
                raise ValueError("Entrada e reserva de saída excedem a janela desta implantação.")
            if not self.server.lock.acquire(blocking=False):
                return self.send_json(503, {"error": "O modelo R2 está atendendo outra conversa."})
            try:
                if thinking_requested(body):
                    self.chat_diag = {"id": "chatcmpl-" + uuid.uuid4().hex, "input_tokens": len(ids),
                        "output_limit": limit, "outcome": "generation_error", "generated_tokens": None,
                        "visible_tokens": None, "last_token_eos": None, "budget_closes": None,
                        "open_markers": None, "close_markers": None,
                        "greedy_eos_redirects": None}
                self.generate(ids, limit, body)
            finally:
                self.server.lock.release()
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            return
        except (KeyError, ValueError, TypeError) as exc:
            if not self.streaming:
                if self.chat_diag:
                    self.send_json(400, {"id": self.chat_diag["id"], "r2_diagnostic": self.chat_diag, "error": {
                        "code": self.chat_diag["outcome"], "message": "Falha na geração textual R2."}})
                else:
                    self.send_json(400, {"error": {"message": str(exc)[:250]}})
        except Exception as exc:
            print("Generation error:", type(exc).__name__, file=sys.stderr, flush=True)
            if not self.streaming:
                safe_diag = {"r2_diagnostic": self.chat_diag} if self.chat_diag else {}
                self.send_json(500, {"error": "Falha na inferência R2.", **safe_diag})
        finally:
            if self.chat_diag:
                print(json.dumps({"r2_chat_diagnostic": self.chat_diag}), flush=True)

    @torch.inference_mode()
    def generate(self, ids, limit, body):
        engine = self.server.engine
        tok = engine.rt.tok
        diag = getattr(self, "chat_diag", None)
        stamp = {"id": diag["id"] if diag else "chatcmpl-" + uuid.uuid4().hex, "created": int(time.time()),
                 "model": self.server.receipt["model"]}
        thinking = thinking_requested(body)
        answer_filter = FinalAnswerTokens(tok) if thinking else None
        streaming = body.get("stream", False)
        if type(streaming) is not bool:
            raise ValueError("stream deve ser booleano.")
        if body.get("n", 1) != 1 or body.get("stop") or body.get("response_format", {}).get("type", "text") != "text":
            raise ValueError("Esta rota atende uma resposta textual por pedido.")
        temp = float(body.get("temperature", 0))
        top_p = float(body.get("top_p", 1))
        if not 0 <= temp <= 2 or not 0 < top_p <= 1:
            raise ValueError("Amostragem inválida.")
        inp = torch.tensor([ids], dtype=torch.long)
        kwargs = {"do_sample": temp > 0, "max_new_tokens": limit, "num_beams": 1,
                  "pad_token_id": tok.pad_token_id, "use_cache": True}
        if thinking:
            budget = ThinkingBudget(answer_filter, engine.rt.model.generation_config.eos_token_id,
                                    len(ids), limit, temp)
            kwargs["logits_processor"] = [budget]
        if temp:
            kwargs.update(temperature=temp, top_p=top_p)

        def chunk(delta, reason=None):
            data = {**stamp, "object": "chat.completion.chunk", "choices": [
                {"index": 0, "delta": delta, "finish_reason": reason}]}
            self.wfile.write(b"data: " + json.dumps(data, ensure_ascii=False).encode() + b"\n\n")
            self.wfile.flush()

        if streaming:
            self.send_response(200)
            if diag:
                self.send_header("X-IALD-R2-ID", diag["id"])
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.streaming = True
            chunk({"role": "assistant"})

            class Streamer(TextStreamer):
                def put(self, value):
                    if answer_filter is None or self.next_tokens_are_prompt:
                        return super().put(value)
                    answer = answer_filter.take(value.reshape(-1).tolist())
                    if answer:
                        super().put(value.new_tensor(answer))

                def on_finalized_text(self, text, stream_end=False):
                    if text:
                        chunk({"content": text})

            kwargs["streamer"] = Streamer(tok, skip_prompt=True, skip_special_tokens=True)
        with engine.mode(True), using_floor(engine.rt.layer.self_attn, "massa", protected="first_and_self"):
            result = engine.rt.model.generate(input_ids=inp, attention_mask=torch.ones_like(inp), **kwargs)
        generated = result[0, len(ids):].tolist()
        eos = engine.rt.model.generation_config.eos_token_id
        reason = "stop" if generated and generated[-1] in (eos if isinstance(eos, list) else [eos]) else "length"
        if thinking:
            final_filter = FinalAnswerTokens(tok)
            answer_ids = final_filter.take(generated)
            answer = tok.decode(answer_ids, skip_special_tokens=True)
            if diag:
                diag.update(generated_tokens=len(generated),
                            visible_tokens=sum(t not in budget.eos for t in answer_ids),
                            open_markers=generated.count(budget.start), close_markers=generated.count(budget.end),
                            last_token_eos=reason == "stop", budget_closes=budget.budget_closes,
                            greedy_eos_redirects=budget.eos_closes)
            if not answer.strip() or not final_filter.visible:
                if diag:
                    diag["outcome"] = "missing_final"
                raise ValueError("A R2 encerrou o raciocínio sem produzir uma resposta final.")
        elif not streaming:
            answer = tok.decode(generated, skip_special_tokens=True)
        if streaming:
            chunk({}, reason)
            self.wfile.write(b"data: [DONE]\n\n")
            self.wfile.flush()
        else:
            safe_diag = {"r2_diagnostic": {**diag, "outcome": "completed"}} if diag else {}
            self.send_json(200, {**stamp, **safe_diag, "object": "chat.completion", "choices": [{"index": 0,
                "message": {"role": "assistant", "content": answer},
                "finish_reason": reason}], "usage": {"prompt_tokens": len(ids),
                "completion_tokens": len(generated), "total_tokens": len(ids) + len(generated)}})
        if diag:
            diag["outcome"] = "completed"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=18081)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler, bind_and_activate=False) as server:
        server.server_bind()  # Prevent two concurrent launches from loading two copies.
        server.engine, server.receipt = load_runtime()
        server.window = min(4096, server.engine.rt.text.config.max_position_embeddings)
        server.framing = set(server.engine.rt.tok.all_special_tokens)
        server.lock = threading.Lock()
        server.server_activate()
        print(json.dumps({"ready": True, **server.receipt}), flush=True)
        server.serve_forever()
