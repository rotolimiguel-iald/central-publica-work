from pathlib import Path
import json,hashlib,random
W=Path(__file__).resolve().parent
E=W.parent/'rtx5090_lotes_v413_20261121'/'corpus'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def brute(row):
 return sum(all(any(bool(a&(1<<(abs(v)-1)))==(v>0) for v in clause) for clause in row['clauses']) for a in range(1<<row['n']))
if __name__=='__main__':
 corpus=json.loads((E/'corpus.json').read_bytes()); oracle=json.loads((E/'CPU_REFERENCE.json').read_bytes())
 assert sha(E/'corpus.json')==oracle['corpus_sha256']
 cases=[dict(formula={k:r[k] for k in ('n','clauses')},K=oracle['cases'][r['id']]['K'],source_id=r['id'],origin=r['source']) for r in corpus]
 rng=random.Random(413509021)
 for i in range(32):
  n=i%9
  row=dict(n=n,clauses=[[rng.choice((-1,1))*rng.randrange(1,n+1) for _ in range(rng.randrange(5))] if n else [] for _ in range(rng.randrange(9))])
  cases.append(dict(formula=row,K=brute(row),source_id='independent-random-'+str(i),origin='Synthetic exhaustive CPU validation, seed413509021'))
 out=dict(cases=cases,sources=[dict(path=str(E/n),sha256=sha(E/n)) for n in ['corpus.json','CPU_REFERENCE.json']],scope='Testing only; never imported by runtime; no external provider call')
 with (W/'TEST_CASES.json').open('x',encoding='utf8') as f:json.dump(out,f,ensure_ascii=False,indent=2)
 print(len(cases),'cases')
