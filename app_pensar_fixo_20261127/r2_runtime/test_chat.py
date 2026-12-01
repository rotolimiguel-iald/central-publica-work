"""Exercise the deployed tokenizer with the new R2 request and response boundaries."""
from pathlib import Path
import ast
import io
import json
import sys
from contextlib import nullcontext
from http.server import BaseHTTPRequestHandler
from types import SimpleNamespace
import time
import uuid

import torch
from transformers import AutoTokenizer, TextStreamer

D = Path(__file__).resolve().parent
origin = Path(r"C:\IALD\TGL_IALD_NATIVE_QWEN5090\09_evaluation\tensores_v409_20261108\ORIGEM_BF16.json")
tokenizer = AutoTokenizer.from_pretrained(json.loads(origin.read_bytes())["destino"], local_files_only=True)
tree = ast.parse((D / "servir_pub011.py").read_bytes())
tree.body = [node for node in tree.body if getattr(node,"name",None) in {"thinking_requested","FinalAnswerTokens","Handler"}]
using_floor = lambda *args, **kwargs: nullcontext()
exec(compile(tree, "r2-staged-handler", "exec"), globals())
start, end = (tokenizer.encode(t, add_special_tokens=False)[0] for t in ("<think>", "</think>"))
def tokens(text):
    return tokenizer.encode(text, add_special_tokens=False)
body = {"messages":[{"role":"user", "content":"Quanto é seis vezes sete?"}],
        "chat_template_kwargs":{"enable_thinking":True}}
h = Handler.__new__(Handler)
rt = SimpleNamespace(tok=tokenizer, layer=SimpleNamespace(self_attn=None))
h.server = SimpleNamespace(engine=SimpleNamespace(rt=rt,mode=lambda _:nullcontext()),
                           framing=set(tokenizer.all_special_tokens),receipt={"model":"fixture"})
assert h.render(body).endswith("<think>\n")
assert h.render({"messages":body["messages"]}).endswith("</think>\n\n")
assert h.render(dict(body, chat_template_kwargs={"enable_thinking":False})).endswith("</think>\n\n")
for bad in (None, 1, "true", []):
    try:
        h.render(dict(body, chat_template_kwargs={"enable_thinking":bad}))
    except ValueError:
        pass
    else:
        raise AssertionError(bad)
def run(generated,stream):
    def generate(input_ids,**kwargs):
        streamer = kwargs.get("streamer")
        if streamer:
            streamer.put(input_ids)
            for token in generated:
                streamer.put(torch.tensor([token]))
            streamer.end()
        return torch.tensor([input_ids[0].tolist() + generated])
    rt.model = SimpleNamespace(generate=generate,generation_config=SimpleNamespace(eos_token_id=tokenizer.eos_token_id))
    result = []
    h.send_json = lambda status,v: result.append(v)
    h.wfile = io.BytesIO()
    h.send_response = h.send_header = h.end_headers = lambda *args:None
    h.generate([1,2],len(generated),dict(body,stream=stream))
    if stream:
        events = [json.loads(l[6:]) for l in h.wfile.getvalue().splitlines() if l.startswith(b"data: {")]
        assert h.wfile.getvalue().endswith(b"data: [DONE]\n\n")
        return "".join(e["choices"][0]["delta"].get("content","") for e in events)
    value, = result
    assert value["usage"]["completion_tokens"] == len(generated)
    return value["choices"][0]["message"]["content"]
for stream in (False, True):
    generated = [*tokens("oculto"),end,*tokens("42"),start,*tokens("interno"),end,*tokens("."),tokenizer.eos_token_id]
    assert run(generated,stream) == "42."
    for incomplete in (tokens("oculto"),[end,tokenizer.eos_token_id]):
        try:
            run(incomplete,stream)
        except ValueError:
            assert b"[DONE]" not in h.wfile.getvalue() and b"oculto" not in h.wfile.getvalue()
        else:
            raise AssertionError("Expected incomplete generation to fail")
print(json.dumps(dict(status="PASS",real_tokenizer=True,weights_loaded=False,template_variants=3,invalid_options=4,response_modes=2,missing_final_tests=4)))
