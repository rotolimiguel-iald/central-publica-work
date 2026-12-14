from pathlib import Path
import hashlib,json,subprocess,sys,os
W=Path(__file__).resolve().parent
A=Path(r'C:\IALD\projetos_pyhton\IALD')
G=Path(r'C:\IALD\Artigo\the_boundary')
M=Path(r'C:\IALD\MEMORIA_IALD')
def rd(p):return json.loads(Path(p).read_bytes())
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def ev(p):return {'path':str(p),'sha256':sha(p)}
def save(p,obj):
 raw=json.dumps(obj,ensure_ascii=False,indent=2).encode('utf8')
 if p.exists():
  if p.read_bytes()!=raw:raise ValueError('receipt exists: '+str(p))
  return
 t=p.with_suffix('.tmp')
 with t.open('xb') as f:f.write(raw)
 assert t.read_bytes()==raw
 t.rename(p)
def runcli(d,cli='mission_cli.py'):
 p=subprocess.run([sys.executable,'-B','-X','utf8',str(M/cli)],input=json.dumps({'reference':str(W/'SESSION_REFERENCE.json'),**d},ensure_ascii=False).encode(),capture_output=True)
 val=json.loads(p.stdout)
 if not val.get('ok'):raise RuntimeError(val)
 return val['result']
def project():return runcli({'operation':'project','max_chars':100000})
def act(op,**fields):
 p=project()
 return runcli({'operation':op,'actor':{'kind':'agent','id':'codex-app-bancada-v417-01a094df'},'expected_revision':p['receipt']['revision'],'projection_sha256':p['projection_sha256'],**fields})

import argparse
from shutil import copyfile
T=A/'canonical_releases/v410_608b7108977e/continuous_update'
sys.path.insert(0,str(T))
from continuous_update_adapter import Adapter
from continuous_source_prepare import git, immutable, dump
from continuous_update_plan import build_plan

def custody():
    vault=(W.parents[1]/'vault/originals_copy/um_unificado_v417').resolve(strict=True)
    manifest=vault/'CUSTODY_MANIFEST.json'
    before=ev(manifest)
    data=rd(manifest)
    assert data['version']=='v417' and data['mismatches']==0, 'unverified vault'
    files=[]
    for row in data['artifacts']:
        p=(vault/row['file']).resolve(strict=True)
        assert p.is_relative_to(vault) and sha(p)==row['sha256'],row['file']
        files.append(ev(p))
    assert files and len(set(f['path'] for f in files))==len(files)
    assert len(files)==data.get('n_artifacts',len(files))
    expected=rd(W/'PUBLICACAO_CONFERIDA.json')
    for entry in expected['sources']:
        assert sha(vault/Path(entry['path']).name)==entry['sha256'],entry['role']
    assert before==ev(manifest)
    receipt={'versao':'v417','total':len(files),'ok':len(files),'pin':sha(vault/'um.py'),
             'manifest':before,'files':files,'publication':ev(W/'PUBLICACAO_CONFERIDA.json')}
    save(W/'CUSTODIA_CONFERIDA.json',receipt)
    return receipt

def preflight(task):
    r=project()['projection']
    row,=[x for x in r['active'] if x['id']==task]
    if row['status']=='open':
        claim=act('claim',task_id=task,lease_seconds=21600,event_id='v417-claim-'+task)
        save(W/('MISSION_CLAIM_'+task+'.json'),claim)
        row=claim['task']
    result=act('check',task_id=task,lease_id=row['lease']['id'])
    assert result['ready']
    return result['lease_id']

def candidate(path):
    adapter=Adapter(T/'config.json')
    c=Path(path).resolve(strict=True)
    assert c.parent==adapter.root/'candidates'
    identity=rd(c/'package/release.json')['identity']
    assert identity['release']=='v417' and identity['source_sha256']==custody()['pin']
    base=rd(W/'PUBLICACAO_CONFERIDA.json')
    assert base['remote_main']==identity['commit']
    for entry in base['sources']:
        assert git(G,'rev-parse',identity['commit']+':'+entry['path']).decode().strip()==entry['git_blob']
    assert adapter.authorize(identity)
    return c,adapter

def review_request(c,a):
    lease=preflight('package')
    assert not (c/'REVIEW_BINDING.json').exists()
    verified=a.verify_package(c)
    plan=build_plan(c,a.cfg)
    assert plan['runtime_updates'] is False
    assert plan['identity']['manifest_sha256']==verified['manifest_sha256']
    assert Path(rd(c/'next_catalog.json')['jev_control']['path']).name=='jev_control_v417.json'
    assert Path(plan['mutable_pointer']).read_bytes()==(c/'historical_catalog.json').read_bytes()
    immutable(c/'SESSION_REFERENCE.json',(W/'SESSION_REFERENCE.json').read_bytes())
    immutable(c/'expected_active.json',dump(a.active()))
    assert rd(c/'expected_active.json')['release']=='v416'
    for old in rd(W/'PRESERVATION_BASELINE.json'):
        assert sha(old['path'])==old['sha256']
    files=[c/n for n in ('candidate.json','SESSION_REFERENCE.json','source/source_manifest.json','package/release.json','package/jev_control_v417.json','install_plan.json','next_catalog.json','historical_catalog.json','expected_active.json')]
    files+=sorted(p for p in (c/'package/native').rglob('*') if p.is_file())
    evidence=[ev(p) for p in files]
    identity=plan['identity']
    ref={'directory':str(c),'commit':identity['commit'],'manifest':ev(c/'package/release.json'),'original_order':ev(W/'ORIGINAL.txt'),'session_reference':ev(W/'SESSION_REFERENCE.json'),'candidate_session_reference':ev(c/'SESSION_REFERENCE.json')}
    save(W/'CANDIDATE_REFERENCE.json',ref)
    save(c/'REVIEW_REQUEST_V417.json',{'status':'REVIEW_PENDING','requirement':'package','candidate':str(c),'reference':str(c/'SESSION_REFERENCE.json'),'identity':identity,'final_pins':evidence})
    evidence.extend(ev(p) for p in [c/'REVIEW_REQUEST_V417.json',W/'PUBLICACAO_CONFERIDA.json',W/'CUSTODIA_CONFERIDA.json',W/'PRESERVATION_BASELINE.json',W/'CANDIDATE_REFERENCE.json'])
    r=act('submit',task_id='package',lease_id=lease,event_id='v417-package-submit',evidence=evidence)
    save(W/'PACKAGE_SUBMISSION.json',r)
    print('review_pending',len(plan['files']),identity['manifest_sha256'])

def activate(c,a):
    preflight('app')
    assert not (c/'transaction.json').exists(), 'Resolve prior transaction before applying'
    verified=a.verify_package(c)
    assert a.review(c,verified['manifest_sha256'])
    plan=rd(c/'install_plan.json')
    expected=rd(c/'expected_active.json')
    assert expected==a.active() and expected['release']=='v416'
    for old in rd(W/'PRESERVATION_BASELINE.json'):
        assert sha(old['path'])==old['sha256']
    assert a.quiet(),'busy'
    save(W/'ACTIVATION_INTENT.json',{'verified':verified,'before':expected,'review':ev(c/'REVIEW_BINDING.json'),'plan':ev(c/'install_plan.json')})
    assert not (c/'transaction.json').exists(),'reconcile prior transaction first'
    a.deploy(c,expected)
    assert a.reconcile(c)=='ACTIVE'
    for row in plan['files']:
        assert sha(row['destination'])==row['sha256'],row['destination']
    for old in rd(W/'PRESERVATION_BASELINE.json'):
        assert sha(old['path'])==old['sha256']
    receipt={'status':'ACTIVATED_VERIFIED','identity':plan['identity'],'files':len(plan['files']),
             'loaded':ev(c/'loaded_verification.json'),'restart':ev(c/'restart.json'),'transaction':ev(c/'transaction.json')}
    save(W/'deployment.json',receipt)
    print('ACTIVATED_VERIFIED',len(plan['files']))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('op',choices=['custody','submit','activate'])
    parser.add_argument('candidate',nargs='?')
    args=parser.parse_args()
    if args.op=='custody': print('custody files verified',custody()['total'])
    else:
        c,adapter=candidate(args.candidate)
        if args.op=='submit':review_request(c,adapter)
        else:activate(c,adapter)
