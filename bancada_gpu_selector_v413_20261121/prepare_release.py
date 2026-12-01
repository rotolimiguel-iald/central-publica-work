from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,ast,copy,sys
W=Path(__file__).resolve().parent
B=Path(r'C:\IALD\Bancada_Um');A=Path(r'C:\IALD\projetos_pyhton\IALD')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write_new(p,obj):
 data=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
 if p.exists():
  if p.read_bytes()!=data:raise RuntimeError('Reconcile existing release: '+str(p))
  return
 t=p.with_suffix(p.suffix+'.tmp');t.write_bytes(data);assert t.read_bytes()==data;t.rename(p)
def row(src,dst):
 raw=src.read_bytes()
 if src.suffix=='.py':ast.parse(raw)
 return dict(source=str(src),destination=str(dst),before=sha(dst) if dst.exists() else None,after=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
if __name__=='__main__':
 if sys.flags.optimize:raise RuntimeError('Run without -O')
 out=W/'release';out.mkdir(exist_ok=True)
 baseline=json.loads((W/'integration'/'BASELINE.json').read_bytes())
 rows=[]
 for x in baseline:
  src=W/'integration'/x['staged'];dst=Path(x['destination'])
  item=row(src,dst);assert item['before']==x['before'];rows.append(item)
 rows.append(row(W/'selector'/'sat_exact.py',B/'bancada'/'sat_exact.py'))
 for name in ['config.json','batch_reader.dll','frontier_fast.dll']:
  rows.append(row(W/'selector'/'sat_cuda'/name,B/'bancada'/'sat_cuda'/name))
 rows.append(row(W/'deployment_helpers'/'iniciar_persistente.py',B/'ferramentas'/'iniciar_persistente.py'))
 baseline_root=json.loads((W/'BASELINE.json').read_bytes())
 manifest_raw=(B/'canonical_contracts.json').read_bytes()
 manifest_before=hashlib.sha256(manifest_raw).hexdigest()
 if manifest_before!=baseline_root['manifest']['sha256']:raise RuntimeError('Canonical baseline changed')
 original=json.loads(manifest_raw);manifest=copy.deepcopy(original)
 manifest['deployment_id']='B21-v413-GPU1'
 # Leave original scientific identity and all declared contracts intact.
 codes={x['path'].replace('\\','/'):x for x in manifest['code']}
 for r in rows:
  dest=Path(r['destination'])
  if not dest.is_relative_to(B) or dest.parent==B/'ferramentas':continue
  name=dest.relative_to(B).as_posix()
  codes[name]=dict(codes.get(name,{}),path=name,bytes=r['bytes'],sha256=r['after'])
 manifest['code']=list(codes.values())
 manifest['extensions']={**manifest.get('extensions',{}),'sat_exact':dict(algorithm_origin='v413',default_mode='auto',schema=1,integer_count='K and j=4K',input='CNF signed integer literals; 0..24 variables',scope='Finite exact model counting; engineering extension, no change of scientific gate',operator_request_sha256=sha(W/'ORIGINAL.txt'))}
 assert manifest['canonical']==original['canonical'] and manifest['contracts']==original['contracts']
 mp=out/'canonical_contracts.json';write_new(mp,manifest)
 rows.append(dict(row(mp,B/'canonical_contracts.json'),before=manifest_before))
 write_new(out/'BANCADA_PLAN.json',dict(files=[r for r in rows if Path(r['destination']).is_relative_to(B)]))
 write_new(out/'APP_PLAN.json',dict(files=[r for r in rows if Path(r['destination']).is_relative_to(A)]))
 write_new(out/'PLAN.json',dict(files=rows,science_unchanged=True,builds_required=False,scope='Backend Bancada and app operator tools only',original=sha(W/'ORIGINAL.txt')))
 print('prepared',len(rows),'files',sha(out/'PLAN.json'))
