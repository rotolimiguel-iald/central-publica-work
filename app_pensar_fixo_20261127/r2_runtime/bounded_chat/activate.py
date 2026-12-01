"""Activate only the reviewed loopback R2 candidate and run the predeclared single probe."""
import http.client
import json
from pathlib import Path
import re
import sys
import time
from contextlib import closing

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent))
import install_service_v3 as tx

tx.D = D
MODEL_PINS = tx.APP / "iald_r2_pins.json"
MODEL = tx.read(MODEL_PINS)["runtime"]["model"]
UNIT = "F9.APP_PENSAR_FIXO_20261127"
QUESTION = "Quanto é 8 × 9? Responda somente com o número."
COUNTS = {"input_tokens", "output_limit", "generated_tokens", "visible_tokens",
          "budget_closes", "greedy_eos_redirects", "open_markers", "close_markers"}
REQ = {"model":MODEL,"messages":[{"role":"user","content":QUESTION}],
       "chat_template_kwargs":{"enable_thinking":True}, "temperature":0, "max_tokens":256, "stream":False}

def safe_result(status, header_id, raw, elapsed, input_count):
    result = {"status_http":status, "elapsed_s":round(elapsed, 3), "correct":False,
              "diagnostic_valid":False, "body_received":True}
    try:
        obj = json.loads(raw)
        diag = obj["r2_diagnostic"]
        if not (isinstance(header_id, str) and re.fullmatch(r"chatcmpl-[0-9a-f]{32}", header_id)
                and diag["id"] == header_id and diag["outcome"] in ("completed", "missing_final", "generation_error")
                and (type(diag["last_token_eos"]) is bool or diag["last_token_eos"] is None)
                and all(diag[k] is None or type(diag[k]) is int and 0 <= diag[k] <= 4096 for k in COUNTS)
                and diag["input_tokens"] == input_count and diag["output_limit"] == 256):
            return result
        result.update(diagnostic_valid=True, diagnostic={k:diag[k] for k in COUNTS | {"id","outcome","last_token_eos"}})
        if status == 200:
            choice, = obj["choices"]
            usage = obj["usage"]
            result["correct"] = (obj["id"] == header_id and obj["model"] == MODEL
                and diag["outcome"] == "completed" and 0 < diag["visible_tokens"] <= diag["generated_tokens"] <= 256
                and choice["message"]["role"] == "assistant" and choice["index"] == 0
                and re.fullmatch(r"72[.]?", choice["message"]["content"].strip()) is not None
                and choice["finish_reason"] == ("stop" if diag["last_token_eos"] else "length")
                and usage["completion_tokens"] == diag["generated_tokens"] and usage["prompt_tokens"] == input_count
                and usage["total_tokens"] == input_count + diag["generated_tokens"])
    except (TypeError, KeyError, ValueError, AttributeError):
        pass
    return result

def idle(p, timeout):
    until = time.monotonic() + timeout
    while True:
        tx.process_chain(p)
        try:
            tx.queue()
            tx.require(tx.sockets() == p.pid, "R2 listener changed")
            return
        except RuntimeError:
            if time.monotonic() >= until:
                raise
            time.sleep(1)

def verify():
    raw = (D / "PINS.json").read_bytes()
    plan = json.loads(raw)
    review = tx.read(D / "REVIEW.json")
    tx.require(review["verdict"] == "PASS" and review["pins_sha256"] == tx.sha(raw),
               "Independent review missing or mismatched")
    tx.require(plan["unit"] == UNIT and Path(plan["target"]) == tx.DEST
               and Path(plan["candidate"]) == D / "servir_pub011.py", "Wrong plan")
    for name, digest in plan["files"].items():
        path = Path(name)
        tx.require(path.resolve(strict=True) == path and tx.sha(path.read_bytes()) == digest, "Pinned input changed")
    source = (D / "servir_pub011.py").read_bytes()
    original = tx.DEST.read_bytes()
    tx.require(tx.read(D/"TESTS.json")["status"] == "PASS" and tx.sha(source) == plan["after"]
               and tx.sha(original) == plan["before"] == tx.read(D.parent/"PINS.json")["before"],
               "Input bytes/fixtures mismatch")
    return raw, original, source

def main():
    pins, before, after = verify()
    tx.queue()
    p = tx.process_chain(tx.psutil.Process(tx.sockets() or 0))
    for _ in range(3):
        idle(p, 10)
        tx.props(False, MODEL)
        time.sleep(1)
    tx.require(verify() == (pins, before, after), "Preflight drift")
    tx.record("INSTALL_INTENT", model=MODEL, old_pid=p.pid, created=p.create_time(), pins_sha256=tx.sha(pins),
              before=tx.sha(before), after=tx.sha(after), backup=str(tx.BACKUP), active_jobs=0, active_connections=0)
    tx.exclusive(tx.BACKUP, before)
    try:
        tx.replace_live(p, before, after, "bounded")
        fresh, identity = tx.reopen(True, MODEL)
        tx.require(p != fresh and tx.DEST.read_bytes() == after, "Process or file mismatch")
        tx.record("PROPS_READY", pid=fresh.pid, created=fresh.create_time(), props=identity, installed=tx.sha(after))
        print("PROPS_READY", fresh.pid, flush=True)
        idle(fresh, 15)
        prompt = tx.endpoint("/apply-template", REQ)["prompt"]
        tx.require(prompt.endswith("<think>\n") and "Reasoning effort is set to low." in prompt
                   and QUESTION in prompt, "Unexpected template")
        input_count = len(tx.endpoint("/tokenize", {"content":prompt})["tokens"])
        tx.require(0 < input_count <= 4096-256, "Invalid budget")
        tx.record("TEMPLATE_READY", prompt_sha256=tx.sha(prompt.encode()), input_tokens=input_count, effort="low")
        idle(fresh, 15)
        tx.require(tx.DEST.read_bytes() == after, "Daemon bytes changed")
        tx.record("INFERENCE_INTENT", question=QUESTION, expected="72", request_sha256=tx.sha(json.dumps(REQ).encode()),
                  input_tokens=input_count, limit=256, close_by=192, reserved=64, attempts=1, pid=fresh.pid,
                  capture="HTTP status and allowlisted r2_diagnostic before accepting response")
        start = time.monotonic()
        try:
            with closing(http.client.HTTPConnection(tx.HOST, tx.PORT, timeout=600)) as conn:
                conn.request("POST", "/v1/chat/completions", json.dumps(REQ).encode(), {"Content-Type":"application/json"})
                response = conn.getresponse()
                raw = response.read(65537)
                result = safe_result(response.status, response.getheader("X-IALD-R2-ID"), raw,
                                     time.monotonic()-start, input_count)
        except (OSError, http.client.HTTPException) as exc:
            tx.record("INFERENCE_UNCERTAIN", error_type=type(exc).__name__, elapsed_s=round(time.monotonic()-start,3))
            raise tx.StartupPending("Inference transport uncertain; reconcile before any action") from None
        tx.record("INFERENCE_RESULT", **result)
        tx.require(result["correct"] is True and result["diagnostic_valid"], "Probe failed; see safe receipt")
        tx.process_chain(fresh)
        tx.require(tx.sockets(False) == fresh.pid and tx.DEST.read_bytes() == after, "Post-test drift")
        tx.props(True, MODEL)
        tx.record("DEPLOYMENT", status="PASS", pid=fresh.pid, task=tx.NAME, model=MODEL, original=tx.sha(before),
                  backup=str(tx.BACKUP), installed=tx.sha(after), pins_sha256=tx.sha(pins), attempts=1)
        print("PASS", flush=True)
    except tx.StartupPending as exc:
        tx.record("RECONCILIATION_PENDING", kind=type(exc).__name__, reason=str(exc))
        raise
    except BaseException as exc:
        state = {"status":"FAILED", "type":type(exc).__name__, "disk_sha256":tx.sha(tx.DEST.read_bytes())}
        try:
            if tx.DEST.read_bytes() == after:
                pid = tx.sockets(False)
                if pid:
                    idle(tx.process_chain(tx.psutil.Process(pid)), 60)
                state["restored"] = tx.rollback(before, after, MODEL)
            elif tx.DEST.read_bytes() == before:
                # replace_live can have restored the bytes before it returned. Never start twice.
                live, _ = tx.reopen(False, MODEL)
                state["original_pid"] = live.pid
            else:
                state["reconciliation_required"] = "external_disk_change"
        except Exception as recovery:
            state["reconciliation_required"] = type(recovery).__name__
        tx.record("FAILURE", **state)
        raise

if __name__ == "__main__":
    main()
