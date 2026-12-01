from pathlib import Path
import sys,json,time,hashlib,math
W=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 source=Path(sys.argv[1]);tag=sys.argv[2]
 sys.path.insert(0,str(source));import sat_exact
 cases=json.loads((W/'TEST_CASES.json').read_bytes())['cases']
 bench=json.loads(Path(r'C:\IALD\Bancada_Um\canonical_contracts.json').read_bytes())
 import urllib.request
 with urllib.request.urlopen('http://127.0.0.1:18777/api/contratos',timeout=15) as f:canon=json.load(f)
 assert canon['ok'] and canon['canonical_version']=='v413'
 beta=canon['alpha']*math.sqrt(math.e)
 groups=[cases[:34],cases[34:]]
 for n in [20,22,24]:
  # Timed four families are identified by the source corpus, not guessed names.
  corpus=json.loads((W.parent/'rtx5090_lotes_v413_20261121'/'corpus'/'corpus.json').read_bytes())
  ids={r['id'] for r in corpus if r['n']==n and r.get('timed')}
  rows=[r for r in cases if r['source_id'] in ids]
  assert len(rows)==4
  groups.append(rows*16)
 records=[]
 try:
  for i,group in enumerate(groups):
   payload={'formulas':[r['formula'] for r in group]}
   out=sat_exact.count(payload,beta=beta)
   assert out['ok'] and len(out['results'])==len(group)
   for expected,actual in zip(group,out['results']):
    assert actual['K']==expected['K'] and actual['j']==4*expected['K'], (expected['source_id'],actual)
   records.append(dict(index=i,formulas=len(group),ids=[r['source_id'] for r in group],result=out))
 finally:sat_exact.close()
 result=dict(status='PASS',count_checks=sum(r['formulas'] for r in records),records=records,source=dict(path=str(source/'sat_exact.py'),sha256=sha(source/'sat_exact.py')),cases_sha256=sha(W/'TEST_CASES.json'),canonical=canon,scope='GPU integration correctness, not universal performance evidence')
 with (W/(tag+'.json')).open('x',encoding='utf8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
 print(result['status'],result['count_checks'],[(r['formulas'],[(g['mode'],g['size']) for g in r['result']['groups']]) for r in records])
if __name__=='__main__':main()
