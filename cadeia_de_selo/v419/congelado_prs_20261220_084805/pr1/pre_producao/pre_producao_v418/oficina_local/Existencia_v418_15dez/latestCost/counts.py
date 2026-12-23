"""Aggregate multiplicity of ordered clauses without expanding duplicate lists."""
from collections import Counter
from pathlib import Path
import hashlib,json

def step(rows):
    result=rows.copy()
    for i in (1,2):
        for c,m in rows.items():
            if i not in c or any(abs(x)>i for x in c):
                continue
            for d,n in rows.items():
                if -i not in d or any(abs(x)>i for x in d):
                    continue
                raw=tuple(x for x in c if x!=i)+tuple(x for x in d if x!=-i)
                res=tuple(reversed(dict.fromkeys(reversed(raw))))
                if len(res)<=2:
                    result[res]+=m*n
    return result

def run():
    rows=Counter([(2,-1),(-2,1)])
    out=[]
    for t in range(11):
        assert () not in rows and len(rows)<=3
        assert t<2 or rows[(-1,1)]>=2**(2**(t-2))
        old=rows
        rows=step(rows)
        assert rows[(-1,1)]>=old[(-1,1)]+old[(-1,1)]**2
        out.append(dict(round=t,distinct=len(old),length=sum(old.values()),seed=old[(-1,1)]))
    misses=set(step(Counter({r:1 for r in rows}))) - set(rows)
    assert not misses
    return dict(head=json.loads((Path(__file__).resolve().parent.parent/'head'/'sources.json').read_text(encoding='utf8'))['head'],
                program=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),table=out)

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
