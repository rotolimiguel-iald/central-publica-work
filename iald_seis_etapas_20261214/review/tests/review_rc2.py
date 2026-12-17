"""Offline review. No application server import and no network or persistent storage."""
import sys, json, time, hashlib, gzip, base64, types, itertools, collections, os
from pathlib import Path
from unittest.mock import patch
g,a,s,r=map(Path,sys.argv[1:])
sys.path[:0]=[str(s),str(a)]
import iald_pilot as pilot, iald_pilot_catalog as cat, iald_pilot_wire as wire
import iald_jev_control as ctl
from flask import Flask, session, request, Response
from types import SimpleNamespace as NS
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
report={}
meta=read(next((g/'integration').glob('catalog_*.json')))
path=s/'.iald_runtime/pilot'/meta['file']
data=json.loads(gzip.decompress(path.read_bytes()))
snap=NS(manifest_sha256=meta['manifest'],identity=data['identity'])
assert cat.load(s,meta,snap)==data
assert (meta['bytes']==path.stat().st_size and meta['counts']==data['counts']
        and data['pr']==meta['pr'] and data['manifest']==meta['manifest'])
try:cat.load(s,meta,NS(manifest_sha256='bad',identity=data['identity']))
except ValueError: pass
else:raise AssertionError('stale manifest')
q='P=NP e PR\nCNF 3: [[1,-2],[3]]'
note=cat.prepare(s,meta,snap,q)
assert note['sim']['models']==3
report['prepare']={'sources':len(note['sources']),'simulation_models':note['sim']['models'],'pr':note['pr_status']}
for size in (1000,29950,35000):
    body={'model':ctl.MODEL,'state':{'request':q,'fixed':'x'*size},'questions':ctl.questions(True)}
    tier=pilot.attach(body,note,ctl)
    expanded={'model':ctl.MODEL,'state':dict(body['state'],typed_pins=note),'questions':body['questions']}
    check=ctl.check_payload(expanded,long_context=True)
    report['routing_'+str(size)]={'tier':tier,'long_accepts_full':True,'state_bytes_with_full':check['state_bytes']}
assert report['routing_1000']['tier']=='full'
choices={'scientific_mode':'explanation','work_path':'operator_bench','memory_action':'verify_sources'}
answers={k:dict(type='choice',choice=choices[k],confidence=1,probabilities={i:int(i==choices[k]) for i in v['criteria']}) for k,v in ctl.questions(True).items()}
decision=ctl.resolve(answers,['mimo'],'synthetic',True)
report['control_only']={'listed':ctl.allowed_tool_names(decision,['bench_plan','bench_run','fetch_tgl']),'bench_used':False}
assert 'operator_bench' not in ctl.questions(False)['work_path']['criteria']
marks=[]
def metric(msg,withdraw=False):
    events=[{'choices':[{'delta':{'content':'abc'}}]}]
    if withdraw:events.append({'iald_aviso':{'retirar_resposta':True,'tipo':'moderacao'}})
    raw=(''.join('data: '+json.dumps(x)+'\n\n' for x in events)+'data: [DONE]\n\n').encode()
    with patch.object(pilot,'allowed',return_value=True),patch.object(pilot,'_metrics',side_effect=marks.append):
        obj=Response(iter([raw[:12],raw[12:]]),mimetype='text/event-stream')
        meta={'pilot_decision':pilot.decision(['mimo'],'mimo','mimo','text',{'mimo':'mock'})}
        out=pilot.observe(obj,'luiz',meta,time.monotonic())
        assert b''.join(out.response)==raw
        report[msg]=marks[-1][7]
metric('normal')
metric('withdrawn',True)
app=Flask('review')
app.secret_key=os.urandom(32)
fixture=dict(enabled=True,schema='iald-owner-pilot-1',features=dict.fromkeys(pilot.FEATURES,True),subject='fixture',catalog=meta)
class Config:
    def __truediv__(self,x):
        assert x=='owner.json'
        return NS(read_bytes=lambda:json.dumps(fixture).encode())
pilot.register(app,lookup=lambda u:'fixture',guard=lambda k:(request.json,None))
with patch.object(pilot,'_root',return_value=Config()),patch.object(pilot,'_snapshot',return_value=snap):
    with app.test_request_context('/api/iald/pilot'):
        report['feature_counts']={}
        for label,user,subject in [('wrong','test','fixture'),('changed','luiz','other'),('normal','luiz','fixture')]:
            session.update(username=user,authenticated=True)
            fixture['subject']=subject
            res=app.view_functions['iald_pilot_status']()
            report['feature_counts'][label]=len(res.json['features'])
        assert report['feature_counts']=={'wrong':0,'changed':0,'normal':6}
        report['status_has_account']='account' in res.json
        fixture['features']['wire']=False
        assert not pilot.allowed('luiz','wire')
        fixture['features']['wire']=1
        assert not pilot.allowed('luiz','tools')
        fixture['features']['wire']=True
        assert not pilot.allowed('luiz','unknown')
    with app.test_request_context('/api/iald/pilot/pins',method='POST',json={'op':'sources'}):
        for u,want in [('test',404),('luiz',200)]:
            session.update(username=u,authenticated=True)
            assert app.view_functions['iald_pilot_pins']().status_code==want
    with app.test_request_context('/api/iald/pilot/pins',method='POST',json={'op':'simulate','n':2,'clauses':[[0]]}):
        session.update(username='luiz',authenticated=True)
        assert app.view_functions['iald_pilot_pins']().status_code==422
blocks=wire.Blocks(clock=lambda:0)
blocks._arm=lambda:None
value=b"\n\n[ARQUIVO: synthetic]\nthis is an example\n[FIM]\n"
key=sha(b'synthetic')
scope=(key,'room')
item=dict(kind='text',size=len(value),sha256=sha(value))
slot=blocks.plan(scope,[item])[0]
blocks.put(scope,slot['ref'],0,sha(value),value)
for pair in [(key,'another'),(sha(b'other'),'room')]:
    try:blocks.lookup(pair,slot['ref'])
    except wire.WireError as ex:assert ex.status==410
    else:raise AssertionError('wrong scope')
assert blocks.lookup(scope,slot['ref']).content()==value.decode()
blocks.clock=lambda:901
try:blocks.lookup(scope,slot['ref'])
except wire.WireError as ex:assert ex.status==410
else:raise AssertionError('expired slot')
report['wire']={'scope':'isolated','ttl':'expired','bases':len(wire.load_bases(a/'TRUSTED_PREFIXES.json'))}

base=(a/'canonical_releases'/data['release']).resolve(strict=True)
assert base.parent==(a/'canonical_releases').resolve()
link=read(a/'iald_nucleo_fixo.json')['science_snapshot']
assert Path(link['path']).resolve()==base/'release.json'
assert link['sha256']==sha((base/'release.json').read_bytes())==data['manifest']
release=read(base/'release.json')
assert release['identity']==data['identity']
assert data['identity']['source_sha256']==meta['program']==data['pins']['documents/program.py']['sha256']
kernel=read(base/'kernel_verification.json')['files']
arts={row['path']:row['sha256'] for row in release['artifacts']}
pr=g/'github'/data['pr']['head']
assert read(pr/'head.json')==data['pr']
verified={'pr/'+v['path']:v for v in read(pr/'verified.json')}
changed={'pr/'+v['filename']:v for v in read(pr/'files.json')}
omitted=sorted(set(changed)-set(verified))
counts=collections.Counter()
for name,entry in data['pins'].items():
    layer=entry['layer']
    counts[layer]+=1
    if layer=='PR_CANDIDATE':
        raw=base64.b64decode(entry['base64'],validate=True)
        git=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        assert git==entry['blob']==verified[name]['git_blob']==changed[name]['sha']
        assert sha(raw)==verified[name]['sha256']
    else:
        assert name.startswith(('documents/','kernel/')) and (base/name).resolve().is_relative_to(base)
        raw=(base/name).read_bytes()
        if layer=='RELEASE_DOCUMENT':
            assert arts[name]==entry['sha256']
        else:
            want=kernel[name.removeprefix('kernel/')]
            assert want['file_sha256']==entry['sha256']
            assert want['status']=='SOURCE_MATCHES_PUBLISHED_FORMAL_REPORT'
    assert len(raw)==entry['bytes'] and sha(raw)==entry['sha256']
assert counts==meta['counts'] and counts['PR_CANDIDATE']==len(verified)
assert len(kernel)==counts['THIRD_PARTY']+counts['SEALED_RELEASE']
assert cat.page(a,data,'@canonical',0)['size']==len(data['canonical_section'])
report['catalog']={'counts':dict(counts),'total':sum(counts.values()),'excluded':omitted,
    'manifest':data['manifest'],'program':meta['program'],'pr_head':data['pr']['head'],'sha256':meta['sha256']}
report['keywords']={key:bool(cat.PATTERN.search(cat.plain(key))) for key in ['P=NP','PIgualNP','ADescidaPinadaEmMemoria','OAlgoritmoPenP','ADerivadaEOPolinomio','J_residuo_de_boole','TraduçãoTuring','PiDescidaPinada']}
report['topic_presence']={key:sum(Path(f).stem==key for f in data['pins']) for key,_ in cat.TOPICS}
report['oracle_count']=0
for n in range(5):
    options=[[],[1],[-1],[1,-1]] if n else [[]]
    if n>1:options+=[[2],[-1,-2],[1,2],[2,-2]]
    for row in itertools.product(options,repeat=2):
        result=cat.cnf.run(n,list(row))
        expected=collections.Counter(sum(not any(val[abs(lit)-1]==(lit>0) for lit in clause) for clause in row)
            for val in itertools.product([False,True],repeat=n))
        assert result['cost_histogram']==expected
        report['oracle_count']+=1
fixtures={'iald_web_server.py':'integration/base_iald_web_server.py','iald_auto_router.py':'integration/base_iald_auto_router.py',
 'iald_science_snapshot.py':'memory/baseline/iald_science_snapshot.py','iald_task_session.py':'tools/baseline/iald_task_session.py',
 'app/iald.js':'client/baseline/app/iald.js','app/iald.css':'client/baseline/app/iald.css','iald_chat_jobs.py':'wire/baseline/iald_chat_jobs.py'}
for relative,fixture in fixtures.items():
    assert (a/relative).read_bytes()==(g/fixture).read_bytes(),relative
report['base_matches']=len(fixtures)
for f in s.rglob('*.py'):compile(f.read_bytes(),str(f),'exec')
report['parsed_python']=len(list(s.rglob('*.py')))

from iald_task_verification import verify_export
with patch.object(pilot,'allowed',side_effect=lambda u,f: u=='luiz' and f=='tools'):
    payload=b'synthetic'
    export=verify_export('luiz','txt',payload)
    assert export['status']=='STRUCTURE_CHECKED' and export['sha256']==sha(payload)
    assert verify_export('luiz','txt',b'')['status']=='NOT_VERIFIED'
    assert verify_export('test','txt',payload) is None
    report['tools']={'structure_ok':True,'refused_empty':True,'nonowner_hidden':True}
from iald_retrieval import terms
stub=types.ModuleType('iald_kernel')
stub.KernelCatalog=object
stub.execute_tool=None
with patch.dict(sys.modules,{'iald_kernel':stub}):
    from iald_science_snapshot import ScienceSnapshot
    import importlib.util
    spec=importlib.util.spec_from_file_location('baseline_retrieval',a/'iald_science_snapshot.py')
    production=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=production
    spec.loader.exec_module(production)
def unit(i,t):
    return dict(id=i,text=t,sha256=sha(t.encode()),label='',document_id='mock',_terms=frozenset(terms(i+' '+t)))
rows=(unit('result_global_statutes','fixture'),unit('u1','apple'),unit('u2','orange'),unit('u3','apple'))
params=(None,'mock',{'release':'v417'},'',None,{},dict(mock={'sha256':sha(b'mock')}),rows,'',{})
baseline=production.ScienceSnapshot(*params)
stage=ScienceSnapshot(*params)
for query in ['apple orange','apple','fetch_tgl u2 0','missing']:
    msg=[dict(role='user',content=query)]
    assert baseline.pre_retrieve(msg)==pilot.retrieve(stage,msg,pilot=False)==pilot.retrieve(stage,msg,pilot=True)
report['shadow']={'same_packets':4,'shadow_counts':pilot._shadow_counts}
with app.test_request_context('/'):
    session.update(username='luiz',authenticated=True)
    def guard(**options):
        p=wire.Pilot(account_key=lambda u:key,allowed=lambda u,f:options.get('allowed',True),
                      public_scope=lambda c:options.get('public',True),origin_ok=lambda:options.get('origin',True),bases={},blocks=blocks)
        return p.check('luiz',options.get('key',key),'room')
    assert guard()==scope
    for options in [{'allowed':False},{'public':False},{'origin':False},{'key':sha(b'replaced')}]:
        try:guard(**options)
        except wire.WireError as ex: assert ex.status in (403,409)
        else:raise AssertionError('scope expected refusal')
report['wire']['negative_checks']=4
report['exact_topics_hit']=[name for name,_ in cat.TOPICS if cat.PATTERN.search(cat.plain(name))]

rc=s.parent
plan=read(rc/'PLAN.json')
assert sha((g/'integration/pilot_install.py').read_bytes())==plan['installer']
assert sha((a/'iald_nucleo_fixo.json').read_bytes())==plan['science_pin']
assert plan['identity']==dict(data['identity'],manifest_sha256=data['manifest'])
assert plan['identity']==read(a/'iald_nucleo_fixo.json')['selected_science_identity']
assert plan['owner_only'] is True
assert len(plan['rows'])==len({row['key'] for row in plan['rows']})==18
listed={row['key'] for row in plan['rows']}
assert listed=={f.relative_to(s).as_posix() for f in s.rglob('*') if f.is_file()}
delta=[]
for row in plan['rows']:
    name=row['key']
    dest=a/name
    src=s/name
    assert src.resolve(strict=True)==src and dest.resolve()==dest and not dest.is_symlink()
    assert src.stat().st_size==row['size'] and sha(src.read_bytes())==row['after']
    if row['before'] is None:assert not dest.exists()
    else:
        assert name in fixtures
        assert sha(dest.read_bytes())==row['before']
    if sha((g/'rc1/stage'/name).read_bytes())!=row['after']:delta.append(name)
report['rc2']={'delta':delta,'plan_sha256':sha((rc/'PLAN.json').read_bytes()),'installer':plan['installer'],'rows':len(listed)}
print(json.dumps(report))
