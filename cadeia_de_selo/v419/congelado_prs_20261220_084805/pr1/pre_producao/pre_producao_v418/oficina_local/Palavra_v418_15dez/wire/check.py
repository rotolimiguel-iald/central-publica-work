"""Verify exact projection, independent decoding, cost and hostile orders."""
from collections import Counter
from hashlib import sha256
from itertools import product,combinations
from pathlib import Path
from random import Random
from types import FunctionType
import json
import sys
from forward import encode
from decoder import decode

here=Path(__file__).resolve().parent

# Rebind the exact decoder code in a fresh namespace. No imports, caller variables,
# raw CNF, solver symbols, files, evaluation or external libraries are available.
safe={f.__name__:f for f in (bool,bytes,dict,int,len,range,type,ValueError,zip)}
read_alone=FunctionType(decode.__code__,{'__builtins__':safe})
assert decode.__closure__ is None and not read_alone.__code__.co_freevars


def truth(f,word):
    return all(any(word[abs(lit)]==(lit>0) for lit in row) for row in f)


def test_packet(f,r,payload):
    model,back=read_alone(payload)
    assert (model,back)==decode(payload)
    assert r['ref']['sent_bytes']==back['bytes_read']==len(payload)
    assert r['ref']['frames_bytes']<=min(r['ref']['positive_baseline_bytes'],
                                         r['ref']['negative_baseline_bytes'])
    if r['status']=='SAT':
        assert truth(f,model)
        assert back['frames']==r['steps']
        assert back['tails']==r['ref']['tail_rows_encoded']
        assert back['literals']==r['ref']['tail_slots_encoded']
    else:
        assert r['status']=='UNSAT' and model is None and payload==bytes([0])
    assert r['cost']['partition_visits']==r['plan']['rows_scanned']
    assert r['cost']['pairs']<=r['plan']['sum_estimated_pairs']
    assert r['peaks']['after_rows']<=r['peaks']['unique_rows']<=r['peaks']['raw_rows']
    assert r['peaks']['after_slots']<=r['peaks']['unique_slots']<=r['peaks']['raw_slots']
    # Reference only. Exact byte count of the unnormalized signed CNF in the
    # same varint alphabet (domain, row count, then lengths and literals).
    names=sorted({abs(x) for c in f for x in c})
    ids={x:i for i,x in enumerate(names)}
    r['input_bytes']=len(u(len(names)))+sum(len(u(x)) for x in names)+len(u(len(f)))+sum(
        len(u(len(c)))+sum(len(u(2*ids[abs(x)]+int(x>0))) for x in c) for c in f)
    r['back']=back
    r['payload_sha256']=sha256(payload).hexdigest()
    return model


def u(v):
    # Independent integer encoding for the single-step tests.
    if v<128:
        return bytes([v])
    return bytes([128+v%128])+u(v//128)


def independent_frame(i,sign,old,n):
    tails=[]
    for p,q in old:
        if ((p if sign else q)>>i)&1:
            literals=[2*j+((p>>j)&1) for j in range(n) if j!=i and ((p|q)>>j)&1]
            tails.append(u(len(literals))+b''.join(map(u,literals)))
    return u(2*i+sign)+u(len(tails))+b''.join(tails)


def check_small(f,tally):
    names=sorted({abs(lit) for c in f for lit in c})
    n=len(names)
    words=list(product((False,True),repeat=n))
    models={w for w in words if truth(f,dict(zip(names,w)))}
    head=bytes([1])+u(n)+b''.join(map(u,names))+u(n)
    def audit(ids,i,old,new,frame):
        def sat(rows,w):
            return all(any((w[j] and (a>>j)&1) or (not w[j] and (b>>j)&1)
                           for j in range(n)) for a,b in rows)
        assert list(ids)==names
        if old is None:
            assert {w for w in words if sat(new,w)}==models
            return
        left,right=(independent_frame(i,b,old,n) for b in (1,0))
        assert frame==min([left,right],key=len)
        tally['positive_choice' if frame==left else 'negative_choice']+=1
        for w in words:
            if w[i]:
                continue
            paired=w[:i]+(True,)+w[i+1:]
            c0,c1=sat(old,w),sat(old,paired)
            tally['cofactors_'+str(int(c0))+str(int(c1))]+=1
            assert sat(new,w)==sat(new,paired)==(c0 or c1)
            # Fill all non-pivot bits by empty sides before the actual frame.
            givens=b''.join(u(2*j+int(not w[j]))+u(0) for j in range(n) if i!=j)
            m,_=read_alone(head+givens+frame)
            lifted=tuple(m[x] for x in names)
            assert lifted in (w,paired) and sat(old,lifted)==(c0 or c1)
            tally['fibers']+=1
        tally['steps']+=1
    for policy in ('economy','descending'):
        payload,r=encode(f,policy,audit)
        model=test_packet(f,r,payload)
        assert bool(models)==(r['status']=='SAT')
        if models:
            assert tuple(model[x] for x in names) in models
    tally[r['status']]+=1
    tally['cases']+=1
    tally['input_words']+=len(words)



def controls():
    rng=Random(418)
    groups={}
    for category in ('binary','random','edge'):
        cases=[]
        if category=='binary':
            rows=[tuple(s*(i+1) for i,s in enumerate(seq) if s)
                  for seq in product((-1,0,1),repeat=2)]
            cases=[[r for j,r in enumerate(rows) if (mask>>j)&1] for mask in range(512)]
        elif category=='random':
            for _ in range(480):
                names=rng.sample(range(1,500),rng.randint(1,7))
                cases.append([tuple(rng.choice(names)*rng.choice((-1,1))
                                    for _ in range(rng.randint(1,6)))
                              for _ in range(rng.randint(0,17))])
        else:
            cases=[[],[()],[(),(),(1,)],[(1,-1)],[(1,1,1),(1,-2,2)],
                   [(-10**22,3),(-3,10**22)],[(1,-2),(-1,2),(-1,-2),(1,2)],
                   [(1,2),(2,1),(1,2,3),(-1,2)],[(1,),(-1,)],
                   [(1,2,3),(-1,2,4),(2,3),(-2,)]]
        tally=Counter()
        for f in cases:
            check_small(f,tally)
        groups[category]=tally
    for f in [[(True,)],[(0,)],[(1,-1,'x')],[(1,2.0)]]:
        try:
            encode(f)
        except ValueError:
            continue
        raise AssertionError('invalid literal')
    return groups



def fixtures():
    # The largest pivot in the first sample has two short positive tails
    # and one longer negative tail. Choose in bytes, not by tail count.
    result=[]
    for f in [[(6,1),(6,2),(-6,1,2,3,4,5)],[(1,2),(-1,2),(1,-2)],[(1,),(-1,)]]:
        payload,r=encode(f,'descending')
        m=test_packet(f,r,payload)
        result.append(dict(formula=f,payload_hex=payload.hex(),model=m,**r))
    assert result[0]['ref']['larger_count_for_fewer_bytes']>=1
    return result


def malformed():
    f=[(-1,2),(1,-2),(1,2)]
    payload,_=encode(f)
    bad=[payload[:j] for j in range(len(payload))]
    bad+=[payload+b'x',b'\x02',b'\x00x',b'\x01\x80\x00\x00',
          bytes([1,2,1,1,0]),bytes([1,2,1,2,2,0,0,1,0]),
          bytes([1,1,7,1,0,1,1,0])]
    for data in bad:
        try:
            read_alone(data)
        except ValueError:
            continue
        raise AssertionError('bad packet accepted')
    return len(bad)


def profile(f,expected,policy='economy'):
    payload,r=encode(f,policy)
    test_packet(f,r,payload)
    assert r['status']==expected
    return r


def double_case(k):
    # Two reversed chains share an end pivot with opposite polarities.
    # Opposite guard literals in their starts make all terminal pairs tautologies.
    guard=4*k+1
    terminal=guard+1
    f=[]
    for h,b in enumerate((1,-1)):
        start=6*k+2-h*k
        f.append((start,b*guard))
        for i in range(k):
            dest=start-i-1 if i<k-1 else b*terminal
            for j in (0,1):
                f.append((-(start-i),1+2*i+j+2*h*k,dest))
    quick=profile(f,'SAT')
    hard=profile(f,'SAT','descending')
    assert hard['cost']['pairs']==4**k+4*2**k-4
    assert hard['cost']['tautologies']==4**k
    assert hard['ref']['max_frame_tails']==2**k
    assert hard['ref']['max_frame_bytes']==len(u(2*(terminal-1)+1))+len(u(2**k))+(k+2)*2**k
    return dict(k=k,economy=quick,descending=hard)


def triples(n):
    # Exist418.mark n on every ordered pair i,j with i != j (indices shifted by 1).
    f=[(n+1 if i==0 else -n-1,-i-1,j+1) for i in range(n) for j in range(n) if i!=j]
    assert len(f)==n*(n-1) and all(len(set(map(abs,c)))==3 for c in f)
    assert {a for c in f for a in c}=={i for i in range(-n-1,n+2) if i}
    r=profile(f,'SAT')
    assert r['cost']['pairs']==r['cost']['tautologies']==(n-1)**2
    assert r['steps']==(1 if n==2 else 2)
    assert r['peaks']['raw_rows']==(n-1)*(2*n-3)
    assert r['peaks']['after_rows']==(n-1)*(n-2)
    return dict(old_letters=n,**r)


def chain(n):
    # Invert the original zero-based names j -> 3n-j before signed serialization.
    q=lambda j:3*n-j+1
    return [(q(0),),(-q(n),)]+[(-q(i),q(n+1+2*i+s),q(i+1))
                               for i in range(n) for s in (0,1)]


def chain_case(n,prior):
    f=chain(n)
    r=profile(f,'SAT')
    assert r['cost']['pairs']==0
    out=dict(n=n,economy=r,previous_table_keys=prior.get(str(n)))
    if n<=16:
        bad=profile(f,'SAT','descending')
        assert bad['cost']['pairs']==3*2**n-2
        assert bad['peaks']['after_rows']==max(2**n+1,2*n+1)
        out['descending']=bad
    return out


def grid(n,odd):
    # The same signed graph parity family tested before affine elimination.
    edges=[(i,i+d) for i in range(n*n) for d in (1,n)
           if i+d<n*n and (d!=1 or i%n!=n-1)]
    f=[]
    for i in range(n*n):
        support=[j for j,e in enumerate(edges,1) if i in e]
        f.extend(tuple(-j if b else j for j,b in zip(support,bits))
                 for bits in product((0,1),repeat=len(support))
                 if sum(bits)%2!=int(odd and i==0))
    return dict(side=n,odd=odd,**profile(f,'UNSAT' if odd else 'SAT'))


def legacy(prior):
    result={}
    b3=list(map(tuple,prior['three']))
    b5=list(map(tuple,prior['five']))
    for name,samples in prior['previous_sweep'].items():
        cases=[]
        for sample in samples:
            n=sample['n']
            if n>256:
                continue
            sat=sample['status']=='SAT'
            if name=='ternary':
                f=b3+[row for j in range(7,n+1) for row in [(1,2,j),(3,4,-j)]]
            elif name=='five':
                f=b5+[row for j in range(10,n+1) for row in [(1,2,3,4,-j),(-5,-6,-7,-8,j)]]
            else:
                assert name=='growing_width'
                f=[] if sat else b3.copy()
                for i,j in combinations(range(2,n+1),2):
                    if not sat and j<=6:
                        continue
                    s=1 if (i+j)%2==0 else -1
                    f.append((s,-s*i,s*j))
            if sat and name!='growing_width':
                f=[(-c[0],)+c[1:] if min(c)>0 else c for c in f]
            assert len(f)==sample['m']==len({frozenset(map(abs,c)) for c in f})
            if name=='growing_width' or (not sat and name=='ternary'):
                assert {x for c in f for x in c}=={x for x in range(-n,n+1) if x}
            if n<=10:
                assert sat==any(truth(f,dict(enumerate(w,1))) for w in product((0,1),repeat=n))
            r=profile(f,sample['status'])
            cases.append(dict(previous_table_keys=sample['keys'],**r))
        result[name]=cases
    return result


def main():
    assert __debug__
    prior=json.loads((here/'inputs.json').read_bytes())
    return dict(seed=418,python=sys.version.split()[0],controls=controls(),
                triples=[triples(n) for n in (2,3,4,8,16,32,64,128)],
                chain=[chain_case(n,prior['previous_chain']) for n in (1,2,3,4,6,8,10,12,14,16,32,128,256)],
                grids=[grid(n,odd) for n in (2,3,4,5) for odd in (False,True)],
                legacy=legacy(prior),malformed_rejected=malformed(),
                isolated_builtins=sorted(safe),fixtures=fixtures(),
                doubled=[double_case(k) for k in (1,2,3,4,6,8,10)],
                sources={n:sha256((here/n).read_bytes()).hexdigest()
                         for n in ('forward.py','decoder.py','check.py','inputs.json')})

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
