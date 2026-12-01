"""Offline protocol tests using the installed R2 tokenizer and Transformers processors."""
import ast
from contextlib import nullcontext, redirect_stdout
from email.message import Message
from http.server import BaseHTTPRequestHandler
import io
import json
from pathlib import Path
import sys
import threading
import time
from types import SimpleNamespace
import unittest
import uuid

import torch
import transformers
from transformers import AutoTokenizer, TextStreamer, LogitsProcessorList

D = Path(__file__).resolve().parent
origin = Path(r"C:\IALD\TGL_IALD_NATIVE_QWEN5090\09_evaluation\tensores_v409_20261108\ORIGEM_BF16.json")
tokenizer_dir = Path(json.loads(origin.read_bytes())["destino"])
tok = AutoTokenizer.from_pretrained(tokenizer_dir, local_files_only=True)
eos = json.loads((tokenizer_dir / "generation_config.json").read_bytes())["eos_token_id"]
tree = ast.parse((D / "servir_pub011.py").read_bytes())
tree.body = [n for n in tree.body if getattr(n, "name", None) in
             {"Handler", "FinalAnswerTokens", "ThinkingBudget", "thinking_requested"}]
using_floor = lambda *args, **kwargs: nullcontext()
exec(compile(tree, "staged_r2", "exec"), globals())
torch.set_num_threads(1)
vocab_size = len(tok)
markers = FinalAnswerTokens(tok)
start, end = markers.start, markers.end
private, answer = [tok.encode(text, add_special_tokens=False)[0] for text in ("X", "A")]
body = {"messages": [{"role": "user", "content": "fixture"}], "chat_template_kwargs": {"enable_thinking": True}}
diag_keys = {"id", "input_tokens", "output_limit", "outcome", "generated_tokens", "visible_tokens",
             "last_token_eos", "open_markers", "close_markers", "budget_closes", "greedy_eos_redirects"}

def http(script, data, path="/v1/chat/completions", locked=False):
    calls = []
    def generate(input_ids, **kwargs):
        calls.append(kwargs)
        processors = LogitsProcessorList(kwargs.get("logits_processor", []))
        streamer = kwargs.get("streamer")
        if streamer:
            streamer.put(input_ids)
        ids = input_ids
        for token in script[:kwargs["max_new_tokens"]]:
            scores = torch.full((1, vocab_size), -100.0)
            if isinstance(token, tuple):
                first, second = token
                scores[0, second] = 10.0
                token = first
            scores[0, token] = 20.0
            selected = processors(ids, scores).argmax(-1)
            ids = torch.cat([ids, selected[:, None]], dim=1)
            if streamer:
                streamer.put(selected)
            if selected.item() in eos:
                break
        if streamer:
            streamer.end()
        return ids
    model = SimpleNamespace(generation_config=SimpleNamespace(eos_token_id=eos), generate=generate)
    rt = SimpleNamespace(model=model, tok=tok, layer=SimpleNamespace(self_attn=None))
    h = Handler.__new__(Handler)
    h.server = SimpleNamespace(engine=SimpleNamespace(rt=rt, mode=lambda _: nullcontext()),
        receipt={"model": "fixture"}, window=4096, lock=threading.Lock(), framing=set(tok.all_special_tokens))
    if locked:
        h.server.lock.acquire()
    h.path, h.headers = path, Message()
    raw = json.dumps(data).encode()
    h.headers["Content-Type"], h.headers["Host"], h.headers["Content-Length"] = "application/json", "127.0.0.1", str(len(raw))
    h.rfile, h.wfile = io.BytesIO(raw), io.BytesIO()
    headers, status = {}, []
    h.send_response = status.append
    h.send_header = headers.__setitem__
    h.end_headers = lambda: None
    out = io.StringIO()
    with redirect_stdout(out):
        h.do_POST()
    diag = json.loads(out.getvalue())["r2_chat_diagnostic"] if out.getvalue() else None
    if diag:
        assert set(diag) == diag_keys and diag["id"] == headers["X-IALD-R2-ID"]
        assert all(type(v) in (int, bool, type(None)) for k, v in diag.items() if k not in ("id", "outcome"))
    assert len(status) == 1
    return status[0], h.wfile.getvalue(), diag, calls

class Cases(unittest.TestCase):
    def test_official(self):
        self.assertEqual(transformers.__version__, "5.13.0")
        self.assertEqual((start, end, eos), (248068, 248069, [248046, 248044]))
        for options in ({}, {"chat_template_kwargs": {"enable_thinking": False}}, body):
            request = {"messages": body["messages"], **options}
            enabled = options == body
            expected = tok.apply_chat_template(request["messages"], tokenize=False, add_generation_prompt=True,
                enable_thinking=enabled, **({"reasoning_effort":"low"} if enabled else {}))
            status, raw, diag, calls = http([], request, "/apply-template")
            self.assertEqual((status, json.loads(raw)["prompt"], diag, calls), (200, expected, None, []))
            if enabled:
                self.assertIn("effort is set to low", expected)
                self.assertTrue(expected.endswith("<think>\n"))
        _, raw, _, _ = http([], {"content":"figure"}, "/tokenize")
        self.assertEqual(json.loads(raw)["tokens"], tok.encode("figure", add_special_tokens=False))

    def case(self, script, expected, stream=False, limit=256, **extra):
        status, raw, diag, calls = http(script, dict(body, max_tokens=limit, stream=stream, **extra))
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["max_new_tokens"], limit)
        self.assertNotIn(b'"X"', raw)
        if stream:
            self.assertEqual(status, 200)
            chunks = [json.loads(line[6:]) for line in raw.splitlines() if line.startswith(b"data: {")]
            self.assertTrue(all(c["id"] == diag["id"] for c in chunks))
            self.assertEqual(raw.endswith(b"data: [DONE]\n\n"), expected is not None)
            self.assertEqual("".join(c["choices"][0]["delta"].get("content","") for c in chunks), expected or "")
        else:
            result = json.loads(raw)
            self.assertEqual(result["r2_diagnostic"], diag)
            self.assertEqual(result["id"], diag["id"])
            if expected is not None:
                self.assertEqual((status, result["choices"][0]["message"]["content"]), (200, expected))
                self.assertEqual(result["usage"]["completion_tokens"], diag["generated_tokens"])
            else:
                self.assertEqual((status, result["error"]["code"]), (400, "missing_final"))
        self.assertEqual(diag["outcome"], "completed" if expected is not None else "missing_final")
        return diag

    def test_early_eos_and_final_eos(self):
        for stream in (False, True):
            for early in eos:
                d = self.case([private, early, answer, eos[-1]], "A", stream)
                self.assertEqual((d["generated_tokens"], d["visible_tokens"], d["greedy_eos_redirects"],
                                  d["last_token_eos"], d["budget_closes"]), (4, 1, 1, True, 0))
    def test_budget(self):
        for stream in (False, True):
            d = self.case([private]*192 + [answer]*64, "A"*64, stream)
            self.assertEqual((d["budget_closes"], d["visible_tokens"], d["generated_tokens"],
                              d["close_markers"], d["last_token_eos"]), (1, 64, 256, 1, False))
    def test_reopen(self):
        for stream in (False, True):
            d = self.case([end, answer, start, private, end, answer, eos[0]], "AA", stream)
            self.assertEqual((d["open_markers"], d["close_markers"], d["budget_closes"]), (1, 2, 0))
            d = self.case([end, start, private, answer], "A", stream, 4)
            self.assertEqual((d["open_markers"], d["close_markers"], d["budget_closes"]), (1, 2, 1))
    def test_final_reserve_blocks_reopening(self):
        for stream in (False, True):
            for preferred in (start, end):
                suffix = [(preferred, answer)]*64
                d = self.case([private]*192 + suffix, "A"*64, stream)
                self.assertEqual((d["open_markers"], d["visible_tokens"]), (0, 64))
                d = self.case([private]*190 + [end, (preferred, answer)] + suffix, "A"*65, stream)
                self.assertEqual((d["budget_closes"], d["open_markers"], d["visible_tokens"]), (0, 0, 65))
            d = self.case([private]*191 + [end, (start, eos[0])], None, stream)
            self.assertTrue(d["last_token_eos"])
    def test_missing(self):
        for stream in (False, True):
            for script in ([private], [end, eos[0]], [end, start, private]):
                self.case(script, None, stream)
    def test_tiny(self):
        for stream in (False, True):
            status, _, _, calls = http([private], dict(body, max_tokens=1, stream=stream))
            self.assertEqual((status, calls), (400, []))
            for n in (2, 3, 4):
                d = self.case([private]*(n-1) + [answer], "A", stream, n)
                self.assertEqual((d["output_limit"], d["generated_tokens"]), (n, n))
    def test_sampler(self):
        for temp in (0.7, 1.0, 2.0, 1e-310):
            budget = ThinkingBudget(markers, eos, 1, 256, temp)
            scores = torch.full((1, vocab_size), -float("inf"))
            scores[0, [end, *eos]] = torch.tensor([1., 3., 2.])
            scores[0, answer] = 4.
            actual = LogitsProcessorList([budget])(torch.tensor([[42]]), scores)
            self.assertTrue(torch.isneginf(actual[0, eos]).all())
            self.assertTrue(torch.isfinite(actual[0, end]))
            self.assertEqual(actual[0, answer], scores[0, answer])
            if temp > 0.1:
                probs = torch.softmax(scores / temp, dim=-1)
                merged = torch.softmax(actual / temp, dim=-1)
                torch.testing.assert_close(merged[0, end], probs[0, [end, *eos]].sum())
            self.assertIs(budget(torch.tensor([[42, end]]), scores), scores)
    def test_legacy(self):
        for extra in ({}, {"chat_template_kwargs":{"enable_thinking":False}}):
            for stream in (False, True):
                status, raw, diag, calls = http([answer,eos[0]], dict(messages=body["messages"], stream=stream, **extra))
                self.assertEqual((status, diag, len(calls)), (200, None, 1))
                self.assertNotIn("logits_processor", calls[0])
                self.assertNotIn(b"r2_diagnostic", raw)
                self.assertIn(b'"A"', raw)
    def test_admission(self):
        _, raw, _, _ = http([], body, "/apply-template")
        n = len(tok.encode(json.loads(raw)["prompt"], add_special_tokens=False))
        self.case([end, answer, eos[0]], "A", limit=4096-n)
        for changes in ({"max_tokens":4097-n}, {"model":"other"}, {"chat_template_kwargs":{"enable_thinking":1}},
                        {"chat_template_kwargs":{"reasoning_effort":"none"}}, {"tools":[{}]}):
            status, _, _, calls = http([], dict(body, **changes))
            self.assertEqual((status, calls), (400, []))
        status, _, _, calls = http([], body, locked=True)
        self.assertEqual((status, calls), (503, []))

if __name__ == "__main__":
    result = unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Cases))
    if not result.wasSuccessful():
        sys.exit(1)
    print(json.dumps({"status":"PASS", "test_methods":result.testsRun, "weights_loaded":False,
        "model_calls":0, "transformers":transformers.__version__, "tokenizer":"installed",
        "close_at":192, "visible_reserve":64, "window":4096, "eos":eos,
        "effort":"low", "json":True, "sse":True}))
