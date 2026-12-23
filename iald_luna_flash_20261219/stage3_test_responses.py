"""Offline only. Run with python -B test_responses.py."""
import ast
import hashlib
import json
from pathlib import Path
import queue
import sys
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch, Mock

sys.path.insert(0, str(Path(__file__).parent / "stage3"))
import iald_openai_responses as a

START = "\n<IALD_COMMON_MEMORY_V1>\n"
END = "\n</IALD_COMMON_MEMORY_V1>"
PREFIX = "synthetic \u03bb" * 10000
SECRET = "synthetic-private"
TOOL = dict(type="function", function=dict(name="lookup", parameters=dict(
    type="object", properties={"n": {"type": "integer"}}, required=["n"], additionalProperties=False)))
CALL = dict(type="function_call", status="completed", call_id="call_a", id="fc_a",
            name="lookup", arguments='{"n":1}')
R = dict(type="reasoning", id="rs_a", summary=[], encrypted_content="opaque-fixture")
TEXT = dict(type="message", status="completed", role="assistant", phase="final_answer",
            content=[dict(type="output_text", text="abc")])
U = dict(input_tokens=25, input_tokens_details=dict(cached_tokens=15),
         output_tokens=12, output_tokens_details=dict(reasoning_tokens=8), total_tokens=37)


def payload():
    return dict(model=a.MODEL, messages=[dict(role="developer", content=PREFIX+START+"v1"+END),
                 dict(role="user", content="hello")], store=False, stream=True,
                 max_completion_tokens=2048, prompt_cache_key="cache", safety_identifier="test")


def complete(*items, **kwargs):
    response = dict(model=a.MODEL, id="resp_1", output=list(items), usage=U, status="completed")
    response.update(kwargs)
    return dict(type="response.completed", response=response)


def upstream(*events):
    lines = []
    for e in events:
        lines.extend([b"event: "+e["type"].encode(), b"data: "+json.dumps(e).encode(), b""])
    source = Mock(status_code=200)
    source.iter_lines.return_value = iter(lines)
    return source


def consume(r):
    raw = b"\n".join(r.iter_lines())
    assert raw.endswith(b"data: [DONE]\n")
    assert all(s not in raw for s in (SECRET.encode(), b"opaque-fixture", b"encrypted_content"))
    return [json.loads(line[6:]) for line in raw.splitlines() if line.startswith(b"data: {")]


def append_turn(p, frames):
    choices = [e["choices"][0] for e in frames]
    assert choices[-1]["finish_reason"] == "tool_calls"
    calls = choices[-1]["delta"]["tool_calls"]
    for i, call in enumerate(calls):
        assert call.pop("index") == i
    text = "".join(c["delta"].get("content", "") for c in choices)
    p["messages"].append(dict(role="assistant", content=text or None, tool_calls=calls))
    for c in calls:
        p["messages"].append(dict(role="tool", tool_call_id=c["id"], content="result "+c["id"]))


class Tests(unittest.TestCase):
    def setUp(self):
        session = patch.object(a.requests, "Session")
        self.session = session.start().return_value
        self.addCleanup(session.stop)
        self.post = self.session.post
        self.adapter = a.ResponsesAdapter(SECRET)
        self.p = payload()

    def test_app_stream_and_cost(self):
        # Read only these pure functions. Never import or start the server.
        path = Path("C:/IALD/projetos_pyhton/IALD/iald_motores.py")
        tree = ast.parse(path.read_text(encoding="utf-8-sig"))
        tree.body = [n for n in tree.body if isinstance(n, ast.FunctionDef) and
                     n.name in {"transmitir", "linhas_com_espera", "custo_usd"}]
        env = dict(json=json, threading=threading, queue=queue,
                   app_memory=SimpleNamespace(thread_target=lambda f: f))
        exec(compile(tree, str(path), "exec"), env)
        self.post.return_value = upstream(dict(type="response.output_text.delta", delta="a"), complete(R, TEXT))
        counts = []
        text = []
        events = list(env["transmitir"](lambda: self.adapter(self.p, (10, 42)), counts.append, text.append))
        self.assertEqual(text, ["a", "bc"])
        self.assertIn("[DONE]", events[-1])
        u, = counts
        self.assertEqual(u["completion_tokens_details"]["reasoning_tokens"], 8)
        cost = env["custo_usd"](u["prompt_tokens"], u["prompt_tokens_details"]["cached_tokens"],
                                u["completion_tokens"], (2, 1, 5))
        self.assertEqual(cost, 95/1e6)
        args, kw = self.post.call_args
        self.assertEqual(args, ("https://api.openai.com/v1/responses",))
        self.assertFalse(self.session.trust_env or kw["allow_redirects"])
        self.assertTrue(kw["verify"] and kw["stream"])
        self.assertEqual(kw["timeout"], (10, 42))
        body = kw["json"]
        self.assertEqual(body["input"], self.p["messages"])
        self.assertEqual(body["max_output_tokens"], 2048)
        self.assertEqual(body["include"], ["reasoning.encrypted_content"])
        self.assertFalse(body["store"])
        self.assertNotIn("previous_response_id", body)
        self.assertEqual(body["reasoning"]["effort"], "low")
        self.assertEqual(body["prompt_cache_key"], "cache")
        self.assertEqual(body["safety_identifier"], "test")
        with self.assertRaises(a.AdapterError):
            self.adapter(self.p)
        self.post.assert_called_once()

    def test_parallel_and_multiple_rounds(self):
        p = self.p
        p.update(tools=[TOOL], tool_choice="required", reasoning_effort="max", parallel_tool_calls=True)
        second = dict(CALL, call_id="call_b", id="fc_b")
        third = dict(CALL, call_id="call_c", id="fc_c")
        r2 = dict(R, id="rs_b")
        self.post.side_effect = [upstream(complete(R, TEXT, CALL, second)),
                                 upstream(complete(r2, third)), upstream(complete(TEXT))]
        append_turn(p, consume(self.adapter(p)))
        p["messages"][0]["content"] = PREFIX+START+"v2"+END
        p["tool_choice"] = "auto"
        append_turn(p, consume(self.adapter(p)))
        del p["tools"], p["tool_choice"]
        consume(self.adapter(p))
        first = self.post.call_args_list[0].kwargs["json"]
        self.assertEqual(first["tools"][0]["name"], "lookup")
        self.assertEqual(first["reasoning"]["effort"], "max")
        final = self.post.call_args.kwargs["json"]
        output = lambda cid: dict(type="function_call_output", call_id=cid, output="result "+cid)
        self.assertEqual(final["input"], p["messages"][:2]+[R, TEXT, CALL, second,
                         output("call_a"), output("call_b"), r2, third, output("call_c")])
        self.assertNotIn("tools", final)

    def test_model_identity_before_accounting(self):
        for name in ('gpt-6-luna-other','other'):
            adapter=a.ResponsesAdapter(SECRET)
            self.post.return_value=upstream(complete(CALL,model=name))
            with self.assertRaises(a.AdapterError):
                next(adapter(dict(self.p,tools=[TOOL])).iter_lines())

    def test_default_serial_refuses_parallel(self):
        self.post.return_value=upstream(complete(CALL,dict(CALL,id='fc_b',call_id='call_b')))
        with self.assertRaises(a.AdapterError):
            consume(self.adapter(dict(self.p,tools=[TOOL])))
        self.assertIs(self.post.call_args.kwargs['json']['parallel_tool_calls'],False)

    def test_changed_history(self):
        for field in ("content", "tool_call_id", "prefix"):
            adapter = a.ResponsesAdapter(SECRET)
            p = dict(payload(), tools=[TOOL])
            self.post.side_effect = [upstream(complete(R, CALL)), upstream(complete(dict(CALL, call_id="next")))]
            append_turn(p, consume(adapter(p)))
            if field == "content":
                append_turn(p, consume(adapter(p)))
                p["messages"][3]["content"] = "changed"
            elif field == "prefix":
                p["messages"][0]["content"] = "changed"
            else:
                p["messages"][-1][field] = "changed"
            before = self.post.call_count
            with self.assertRaises(a.AdapterError):
                adapter(p)
            self.assertEqual(before, self.post.call_count)

    def test_no_early_tools(self):
        p = dict(self.p, tools=[TOOL])
        partial = dict(type="response.output_item.done", item=CALL, output_index=0)
        for final in [None, dict(type="error", message=SECRET), dict(type="response.failed"),
                      dict(type="response.incomplete", response=dict(usage=U)),
                      complete(dict(CALL, call_id="different")), complete(CALL, status="incomplete"), complete(CALL, CALL),
                      complete(CALL, model="other"), complete(CALL, usage=dict(U, total_tokens=0)),
                      complete(CALL, usage=dict(U, input_tokens_details={"cached_tokens": 26})),
                      complete(dict(R, encrypted_content=None), CALL), complete(dict(CALL, name="unknown")),
                      complete(dict(CALL, arguments='{"n":1,"n":2}')), complete(dict(CALL, arguments="[]")),
                      complete(dict(CALL, arguments='{"n":true}')), complete(dict(CALL, arguments="{")),
                      complete(dict(CALL, status="in_progress")), complete(CALL, error={"message": SECRET})]:
            with self.subTest(case=str(final)[:40]):
                self.post.return_value = upstream(partial, *([final] if final else []))
                adapter = a.ResponsesAdapter(SECRET)
                lines = []
                with self.assertRaises(a.AdapterError) as err:
                    for line in adapter(p).iter_lines():
                        lines.append(line)
                self.assertNotIn(SECRET, str(err.exception))
                self.assertNotIn(b"tool_calls", b"".join(lines))
                self.assertNotIn(b"[DONE]", b"".join(lines))
                self.assertTrue(self.post.return_value.close.called)

    def test_memory_boundary(self):
        path = Path("C:/IALD/projetos_pyhton/IALD/iald_activity_operations.py")
        tree = ast.parse(path.read_text(encoding="utf-8-sig"))
        tree.body = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "Response"]
        archive = []
        env = dict(json=json, hashlib=hashlib, archive_wire=lambda _, raw, *args: archive.append(raw))
        exec(compile(tree, str(path), "exec"), env)
        op = Mock(done=False, id="fixture")
        op.complete.side_effect = lambda result: setattr(op, "done", True)
        self.post.return_value = upstream(dict(type="response.reasoning_summary_text.delta", delta=SECRET),
                                         complete(R, TEXT))
        consume(env["Response"](self.adapter(self.p), op))
        self.assertTrue(op.done and archive)
        for raw in archive:
            self.assertNotIn(SECRET.encode(), raw)
            self.assertNotIn(b"opaque-fixture", raw)
            self.assertIn(b"[DONE]", raw)

    def test_stream_timeout(self):
        source = upstream()
        self.post.return_value = source
        source.iter_lines.side_effect = a.requests.ReadTimeout(SECRET)
        with self.assertRaisesRegex(a.AdapterError, "luna_timeout"):
            consume(self.adapter(self.p))
        self.assertTrue(source.close.called)
        self.post.assert_called_once()

    def test_tool_choice_none(self):
        self.post.return_value = upstream(complete(CALL))
        with self.assertRaisesRegex(a.AdapterError, "unexpected_tool"):
            consume(self.adapter(dict(self.p, tools=[TOOL], tool_choice="none")))

    def test_timeout(self):
        self.post.side_effect = a.requests.Timeout(SECRET)
        with self.assertRaisesRegex(a.AdapterError, "luna_timeout"):
            self.adapter(self.p)
        with self.assertRaises(a.AdapterError):
            self.adapter(self.p)
        self.post.assert_called_once()

    def test_http(self):
        for status in (302, 401, 429, 500):
            self.post.return_value = Mock(status_code=status, content=SECRET.encode())
            response = a.ResponsesAdapter(SECRET)(self.p)
            self.assertEqual(response.status_code, status if status >= 400 else 502)
            self.assertNotIn(SECRET, response.text)
            self.assertNotEqual(response.json()["error"]["code"], "rate_limit_exceeded")
        self.assertEqual(self.post.call_count, 4)

    def test_invalid_input(self):
        for kw in [dict(reasoning_effort="unknown"), dict(store=True), dict(model="other"),
                   dict(tools=[TOOL, TOOL]), dict(tools=[dict(type="function", function=dict(
                   name="remote", parameters={"$ref": "https://invalid.invalid/"}))])]:
            with self.assertRaises(a.AdapterError):
                a.ResponsesAdapter(SECRET)(dict(self.p, **kw))
        self.post.assert_not_called()

    def test_image_and_floor(self):
        self.p.update(reasoning_effort="none")
        self.p["messages"][-1]["content"] = [dict(type="text", text="hello"),
            dict(type="image_url", image_url=dict(url="data:image/png;base64,AAAA"))]
        self.post.return_value = upstream(complete(TEXT))
        consume(self.adapter(self.p))
        body = self.post.call_args.kwargs["json"]
        self.assertEqual(body["input"][-1]["content"][1]["type"], "input_image")
        self.assertEqual(body["reasoning"]["effort"], "low")


if __name__ == "__main__":
    unittest.main(verbosity=2)
