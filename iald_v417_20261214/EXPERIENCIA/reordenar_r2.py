"""Explore only a permutation of original complete units. Never send or replace a stored answer."""
import json,hashlib,re,math,sys,time,statistics
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
HERE=Path(__file__).resolve().parent
from busca import ROOT,plain,ScienceSnapshot,terms
from iald_science_snapshot import encoded,digest
def run():
    lab=json.loads((HERE/'BUSCA.json').read_bytes())
    assert lab['reader']==digest((ROOT/'iald_science_snapshot.py').read_bytes())
    s=ScienceSnapshot.capture(ROOT/'iald_nucleo_fixo.json')
    assert s.manifest_sha256==lab['manifest']
    start=time.perf_counter()
    df=Counter(k for u in s._units for k in u['_terms'])
    index={u['id']:u for u in s._units}
    build=(time.perf_counter()-start)*1000
    rows=[]
    for row in lab['results']:
        msgs=[dict(role='user',content=row['question'])]
        raw=s.pre_retrieve(msgs)
        r=raw['receipt']
        first,*prior=r['units']
        assert first['id']=='result_global_statutes'
        assert [x['id'] for x in prior]==row['current']['ids']
        start=time.perf_counter()
        wanted=set(terms(' '.join(dict.fromkeys(terms(row['question'])))))
        weights={k:math.log(1+(len(s._units)-df[k]+.5)/(df[k]+.5)) for k in wanted}
        def score(u):
            keys=index[u['id']]['_terms']
            return sum(weights[k] for k in sorted(wanted&keys))+2*sum(weights[k] for k in sorted(wanted&set(terms(u.get('label','')))))
        ordered=sorted(prior,key=lambda u:-score(u))
        seq=[first]+ordered
        new={**r,'source_ids':[u['id'] for u in seq],'selection_sha256':digest(encoded(seq)),'units':seq}
        ms=(time.perf_counter()-start)*1000
        assert sorted(digest(encoded(i)) for i in seq)==sorted(digest(encoded(i)) for i in r['units'])
        assert len(encoded(new))==len(encoded(r)) and len(raw['prompt'].encode())<=120000
        assert r['selection_sha256']==digest(encoded(r['units']))
        pos=next((i+1 for i,u in enumerate(ordered) if re.search(row['pattern'],plain(u['text']))),None)
        assert bool(pos)==bool(row['current']['first_anchor'])
        rows.append(dict(question=row['question'],baseline=row['current']['first_anchor'],position=pos,ms=round(ms,3),before=r['selection_sha256'],after=new['selection_sha256'],same_units=True,same_serialized_length=True))
    return dict(scope='Exploratory post-hoc same 16 topic markers. Optional units only. No provider, no change in production, equal bytes do not imply equal tokens.',manifest=s.manifest_sha256,index_build_ms=round(build,3),median_reorder_ms=statistics.median(r['ms'] for r in rows),first=sum(r['position']==1 for r in rows),covered=sum(bool(r['position']) for r in rows),rows=rows)
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False))
