"""Reproduce aggregate observations and synthetic checks. No writes to app or user records."""
from pathlib import Path
import datetime, json, sys, sqlite3, statistics, hashlib, importlib.util, subprocess, math, ast
ROOT=Path("C:/IALD/projetos_pyhton/IALD")
HERE=Path(__file__).resolve().parent
def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+'.py'))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj
def literal(file,key):
    mod=ast.parse((ROOT/file).read_text('utf8'))
    return next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')==key)
def probe():
    p=ROOT/'.iald_runtime/app_evaluation/metrics.sqlite3'
    db=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True)
    db.execute('PRAGMA query_only=on')
    db.execute('BEGIN')
    order=literal('iald_task_policy.py','AUTOMATIC_ORDER')
    ids=literal('iald_task_policy.py','EXECUTOR_MODELS')
    version=literal('iald_routing_metrics.py','VERSION')
    med={'image':0,'video':0,'audio':0}
    rule=load('iald_adaptive_routing')
    base='with x as (select data from turns order by rowid desc limit 200) '
    total,done,tagged,start,end=db.execute(base+"""select count(*),sum(json_extract(data,'$.status')='completed'),count(json_extract(data,'$.task')),min(substr(json_extract(data,'$.utc'),1,10)),max(substr(json_extract(data,'$.utc'),1,10)) from x""").fetchone()
    sql=base+"""select json_extract(data,'$.elapsed_seconds'),json_extract(data,'$.first_text_seconds'), json_array_length(data,'$.calls'),(select count(*) from json_each(x.data,'$.calls') j where json_type(j.value,'$.cost_estimate_usd') in ('real','integer') and json_extract(j.value,'$.cost_estimate_usd')>=0)
    from x where json_extract(data,'$.provider')=? and json_extract(data,'$.model')=? and json_extract(data,'$.task_source')=? and json_extract(data,'$.task')='conversation' and json_extract(data,'$.status')='completed' and json_extract(data,'$.modality_counts.image')=0 and json_extract(data,'$.modality_counts.audio')=0 and json_extract(data,'$.modality_counts.video')=0 and (select count(*) from json_each(x.data,'$.modality_counts'))=3"""
    groups={}
    for k in ['kimi','mimo','deepseek']:
        samples=db.execute(sql,(k,ids[k],version)).fetchall()
        n=sum(1 for t,first,n,c in samples if isinstance(t,(int,float)) and math.isfinite(t) and t>=0 and n and n==c)
        tt=[first for t,first,_,_ in samples if isinstance(first,(float,int)) and first>=0]
        groups[k]=dict(model=ids[k],matched=len(samples),paired=n,first_n=len(tt),ttft_median_s=statistics.median(tt) if tt else None)
    db.close()
    pool=['kimi','mimo']
    def exercise(k,m):
        rows={p:dict(model_id=ids[p],task='conversation',modality_counts=med,paired_samples=z[0],median_cost_usd=z[1],median_seconds=z[2]) for p,z in zip(pool,[k,m])}
        choice,r=rule.select(pool,ids,'conversation',dict(providers=rows),order,modality_counts=med)
        return dict(choice=choice,basis=r['basis'],reason=r.get('reason'),qualified=r.get('qualified'))
    tests=[exercise((1,.03,12),(7,.01,6)),exercise((5,.03,12),(7,.01,6)),exercise((5,.01,12),(7,.03,6))]
    assert [s['choice'] for s in tests]==['kimi','mimo','kimi']
    sources=['iald_auto_router.py','iald_adaptive_routing.py','iald_jev_control.py','iald_app_providers.py','iald_task_policy.py','iald_task_artifacts.py','iald_auto_recovery.py','iald_app_memory.py','iald_routing_metrics.py','app/iald.js','app/iald.css','app/index.html','app/iald_transport.mjs','app/chat_wire_codec.mjs','holographic_memory.py','psinet_engine.py','iald_web_server.py']
    wire=json.loads(subprocess.check_output(['node',str(HERE/'codec.mjs')],cwd=HERE))
    return dict(datetime_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),scope='Read-only aggregates from last 200 evaluation rows at most. No payload or identity. Not a v417 benchmark.',history=dict(rows=total,completed=done,tagged=tagged,start_utc=start,end_utc=end,text_conversation=groups,minimum=rule.MIN_SAMPLES,task_source=version),synthetic_policy=tests,wire=wire,sha256={x:hashlib.sha256((ROOT/x).read_bytes()).hexdigest() for x in sources})
if __name__=='__main__':print(json.dumps(probe(),ensure_ascii=False))
