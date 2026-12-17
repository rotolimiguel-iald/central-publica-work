"""No HTTP outside Flask fixture. Stop at the actual JEV dispatcher before networking."""
import sys, json,hashlib,types,tempfile,os,time,shutil,ast
from pathlib import Path
from unittest.mock import patch
base=Path(__file__).resolve().parents[1]
stage=base/'stage'
appdir=Path('C:/IALD/projetos_pyhton/IALD')
sys.path[:0]=[str(stage),str(appdir)]
import iald_pilot as pilot,iald_pilot_wire as wire,iald_auto_router as router
import iald_science_snapshot as science
from flask import Flask,session,Response,request
app=Flask(__name__)
app.secret_key=os.urandom(32)
pins=stage/'.iald_runtime/pilot'
buckets=wire.load_bases(appdir/'TRUSTED_PREFIXES.json')
assert len(buckets)>0
manifest=appdir/'iald_nucleo_fixo.json'
report={'packs':len(buckets)}
def record_snapshot():
    return science.ScienceSnapshot.capture(manifest)
def test(d):
    root=Path(d)
    runtime=root/'.iald_runtime/pilot'
    shutil.copytree(pins,runtime)
    cfg=json.loads((runtime/'owner.json').read_bytes())
    current='synthetic'
    cfg['subject']=hashlib.sha256(current.encode()).hexdigest()
    tmp=runtime/'fixture_policy'
    tmp.write_bytes(json.dumps(cfg).encode());tmp.replace(runtime/'owner.json')
    pilot.ROOT=root
    pilot._snapshot=lambda:snap
    pilot.register(app,lookup=lambda u:hashlib.sha256(current.encode()).hexdigest(),guard=lambda _: (request.json,None))
    with app.test_client() as c:
        def user(name):
            with c.session_transaction() as s:
                s.clear()
                if name:s.update(username=name,authenticated=True)
        url='/api/iald/pilot'
        assert c.get(url).status_code==401
        for u in ['owner','tester','Luiz','luiz ']:
            user(u);assert c.get(url).json['enabled']==False
            assert c.post(url+'/pins',json={'op':'sources'}).status_code==404
        user('luiz')
        assert len(c.get(url).json['features'])==6
        assert c.get(url).json['account']==cfg['subject']
        assert 'no-store' in c.get(url).headers['Cache-Control']
        current='revoked'
        assert not c.get(url).json['enabled']
        current='synthetic'
        def req(**payload):return c.post(url+'/pins',json=payload)
        assert req(op='simulate',n=3,clauses=[[1,-2],[3]]).json['result']['models']==3
        assert req(op='simulate',n=21,clauses=[]).status_code==422
        assert req(op='read',key='../outside').status_code==422
        assert req(op='sources',query='PIgualNP').json['result']['items']
        assert req(op='read',key='@index').json['result']['pr']['head']==cfg['catalog']['pr']['head']
        report['identity_guard']=True
    r=pilot.decision(['mimo','openai'],'openai','mimo','text',{'mimo':'mimo-test'})
    assert r['different'] and r['delivery']['witness']==[1,0]
    for frame in (['data: {"iald_status":{"fase":"pensando"}}\n\n','data: {"choices":[{"delta":{"content":"alpha"}}]}\n\n','data: [DONE]\n\n'],
                  ['data: {"choices":[{"delta":{"content":"beta"}}]}\n\n'],['data: [DONE]\n\n'],['data: {"iald_aviso":{"retirar_resposta":true}}\n\n','data: {"choices":[{"delta":{"content":"beta"}}]}\n\n','data: [DONE]\n\n'],
                  ['data: {"choices":[{"delta":{"content":"beta"}}]}\n\n','data: {"iald_aviso":{"retirar_resposta":true}}\n\n','data: [DONE]\n\n'],
                  ['data: {"choices":[{"delta":{"content":"beta"},"finish_reason":"length"}]}\n\n','data: [DONE]\n\n']):
        raw=''.join(frame).encode()
        resp=Response(iter([raw[:19],raw[19:]]),mimetype='text/event-stream')
        assert b''.join(pilot.observe(resp,'luiz',{'pilot_decision':r},time.monotonic()).response)==raw
    report['stream']=pilot.aggregate()
    assert report['stream'][0]['text_and_done']==1 and report['stream'][0]['seen']==6
    assert b'alpha' not in (runtime/'telemetry.sqlite').read_bytes()
    q='Explique o_chao_e_zero_sse_tem_nome'
    msgs=[{'role':'user','content':q}]
    original=snap.pre_retrieve(msgs)
    assert original==pilot.retrieve(snap,msgs,pilot=True)
    report['memory_exact']=True
    receipt=[]
    class Stop(Exception):pass
    def intercept(*args,**kwargs):
        receipt.append(kwargs['json'])
        raise Stop
    mod=types.SimpleNamespace(availability=lambda:dict(status='ready'),validate_prompt=lambda x:None,ENDPOINT='https://example.invalid',_key=lambda:'synthetic')
    with patch.object(router,'backend',return_value=mod),patch.object(router,'available',return_value=True),patch.object(router.app_memory,'http_call',side_effect=intercept),patch.object(router,'observations',return_value={}):
        for u in (None,'other','luiz'):
            try:router.choose(q,['mimo'],root=root,post=intercept,science_snapshot=snap,pilot_user=u,operator_context={'role':'operador'} if u=='luiz' else None)
            except Stop:pass
            else:raise AssertionError('not intercepted')
    assert len(receipt)==3 and all('typed_pins' not in t['state'] for t in receipt[:2])
    assert receipt[0]==receipt[1]
    note=receipt[-1]['state']['typed_pins']
    assert 'sim' not in note and note['pr_status']=='UNRATIFIED'
    hit=note['sources'][0]
    assert hit['unit']=='OChaoDoEspectro.lean' and hit['line']==106 and hit['layer']=='PR_CANDIDATE' and hit['type']=='lexical_theorem'
    report['location']=hit
    assert receipt[0]['state']['canonical_memory']==receipt[-1]['state']['canonical_memory']
    assert 'base64' not in json.dumps(note)
    report['JEV']=dict(authorized_only=True,source_unchanged=True,without_cnf=True,admission=router.jev_control.check_payload(receipt[-1]))
    assert 'operator_context' not in receipt[-1]['state']
    assert 'operator_bench' not in receipt[-1]['questions']['work_path']['criteria']
    assert all(pilot.is_pinned('teste '+name) for name,_ in pilot.catalog.TOPICS)
    from types import SimpleNamespace as NS
    for op,available,tools in [('operator_bench',False,[]),('answer',True,[]),('answer',False,[{'function':{'name':'bench_run'}}])]:
        try:pilot.simulation_guard(dict(control={'work_path':op,'operator_available':available},pilot_pins=note),NS(tools=tools))
        except PermissionError:pass
        else:raise AssertionError('bench outside pilot scope')
    pilot.simulation_guard(dict(control={'work_path':'answer','operator_available':False},pilot_pins=note))
    import copy
    for length in (31000,37000,255000):
        data=copy.deepcopy(receipt[0]);data['state']['fixture']='x'*length
        try:tier=pilot.attach(data,note,router.jev_control,long_context=length==31000)
        except router.jev_control.ControlError:
            assert length==255000
            continue
        assert length<255000 and tier=='long' and data['state']['typed_pins']==note
        assert router.jev_control.check_payload(data,long_context=True)['transport_headers']
    report.update(long_preserved=True,overflow_refused=True,bench_denied=True,names=14)
    report['status']='PASS'
snap=record_snapshot()
with tempfile.TemporaryDirectory(dir=base/'tests') as d:test(d)
print(json.dumps(report,ensure_ascii=False))
