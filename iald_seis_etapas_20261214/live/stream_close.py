import ast,time,threading,re,json,textwrap,codecs
from types import SimpleNamespace
from contextlib import nullcontext
from pathlib import Path
a=Path('C:/IALD/projetos_pyhton/IALD')
def fragment(lib,first,last=None):
    text=(a/lib).read_text('utf-8-sig').splitlines(True)
    return textwrap.dedent(''.join(text[first-1:last]))
def function(lib,name):
    text=(a/lib).read_text('utf-8-sig')
    return ast.get_source_segment(text,next(x for x in ast.walk(ast.parse(text)) if isinstance(x,ast.FunctionDef) and x.name==name))
MAX_EVENT_BYTES=16777216
for lib,name in [('iald_chat_jobs.py','sse_events'),('iald_pilot.py','observe')]:
    exec(function(lib,name))
exec('def ledger(response,task):\n'+textwrap.indent(fragment('iald_wallet_routes.py',100,148),'    '))
runtime=SimpleNamespace(bind=lambda task:nullcontext())
def allowed(*x):return True
measure=[]
def _metrics(raw):measure.append(raw[7])
class MockResponse:
    mimetype='text/event-stream'
    def __init__(self,frames):self.response=iter(frames)
    def call_on_close(self,cb):self.cb=cb
    def close(self):self.response.close();self.cb()
mark=dict(mode='shadow',category='calculation',used='fixture',suggested='fixture',model='fixture',different=False)
def case(consume,stop):
    measure.clear()
    states=[]
    task=SimpleNamespace(release=states.append,finalize=lambda:None)
    r=MockResponse([b'data: {"choices":[{"delta":{"content":"text"}}]}\n\n',b'data: [DONE]\n\n'])
    r=ledger(observe(r,'fixture',dict(pilot_decision=mark),time.monotonic()),task)
    seen=False
    try:
        for e in sse_events(r.response):
            if stop:break
            if e=='[DONE]':
                seen=True
                if not consume:break
    finally:r.close()
    return [seen,measure[0],states[0]]
rows=[case(False,False),case(True,False),case(False,True)]
assert rows==[[True,'interrupted','cancelled'],[True,'text_and_done','completed'],[False,'interrupted','cancelled']],rows
print(json.dumps(rows))