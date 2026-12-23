"""Exact local existential projections of closed neighborhoods.
Only accept replacements that do not increase the clause count.
Use a signed equivalence quotient and the binary reader after projection.
"""
from collections import defaultdict
from itertools import product, combinations
from cover import normalize
from quotient import decide as signed
from eliminate import ok, tape

def expressions(boundary,models):
    """Use a binary description exactly if its full truth table agrees."""
    if not models:
        return [()]
    rows=[]
    for n in (1,2):
        for sub in combinations(range(len(boundary)),n):
            seen={tuple(word[i] for i in sub) for word in models}
            for bits in product((False,True),repeat=n):
                if bits not in seen:
                    rows.append(tuple(-boundary[i] if v else boundary[i] for i,v in zip(sub,bits)))
    blocked=[]
    for word in product((False,True),repeat=len(boundary)):
        if word not in models:
            blocked.append(tuple(-i if v else i for i,v in zip(boundary,word)))
    if len(rows)<=len(blocked) and all(ok(rows,dict(zip(boundary,word)))==(word in models)
             for word in product((False,True),repeat=len(boundary))):
        return rows
    return blocked

def local_pass(f,cap,stats):
    scopes=[frozenset(map(abs,c)) for c in f]
    incidence=defaultdict(set)
    for j,scope in enumerate(scopes):
        for x in scope:
            incidence[x].add(j)
    bags={}
    for x,js in incidence.items():
        if len(js)>stats['max_occurrences']:
            stats['max_occurrences']=len(js)
        bag=frozenset().union(*(scopes[j] for j in js))
        if len(bag)>cap or bag in bags:
            continue
        incident=set().union(*(incidence[y] for y in bag))
        inside={j for j in incident if scopes[j]<=bag}
        private={v for v in bag if incidence[v]<=inside}
        if private:
            bags[bag]=(inside,private)
    stats['tested_bags']+=len(bags)
    ordered=sorted(bags,key=lambda s:(-len(bags[s][1]),-len(bags[s][0]),sorted(s)))
    erased=set()
    reserved=set()
    added=[]
    lifts=[]
    for bag in ordered:
        if not reserved.isdisjoint(bag):
            continue
        inside,private=bags[bag]
        boundary=sorted(bag-private)
        local=[f[j] for j in sorted(inside)]
        models={}
        stats['tables']+=1
        stats['input_words']+=1<<len(bag)
        for word in product((False,True),repeat=len(bag)):
            a=dict(zip(sorted(bag),word))
            if ok(local,a):
                key=tuple(a[v] for v in boundary)
                models.setdefault(key,{v:a[v] for v in private})
        rows=expressions(boundary,models)
        if len(rows)>len(local):
            stats['rejected']+=1
            continue
        assert all(ok(rows,dict(zip(boundary,b)))==(b in models)
                   for b in product((False,True),repeat=len(boundary)))
        stats['accepted']+=1
        stats['eliminated']+=len(private)
        reserved.update(bag)
        erased.update(inside)
        added.extend(rows)
        lifts.append((boundary,models))
    g=normalize([c for j,c in enumerate(f) if j not in erased]+added)
    assert len(g)<=len(f)
    return g,lifts

def solve(f,cap=7,passes=1):
    """One batch by default. At most n successful batches even without a cap on passes."""
    stats=dict(max_occurrences=0,tested_bags=0,tables=0,input_words=0,
               accepted=0,rejected=0,eliminated=0)
    names={abs(a) for c in f for a in c}
    g=normalize(f)
    lift=[]
    for _ in range(min(passes,len(names))):
        g,step=local_pass(g,cap,stats)
        if not step or () in g:
            break
        lift.extend(step)
    s=signed(g)
    a=s.pop('witness')
    if a is not None:
        for boundary,models in reversed(lift):
            for i in boundary:
                a.setdefault(i,False)
            a.update(models[tuple(a[v] for v in boundary)])
        for i in names:
            a.setdefault(i,False)
        assert ok(f,a)
    return dict(status=s['status'],initial_N=tape(f),initial_rows=len(f),
                remaining_rows=len(g),local=stats,tail=s,witness=a)

def woven(t):
    """Six triples on seven letters, plus one link per block."""
    if t<3:
        raise ValueError('at least three blocks required')
    rows=[]
    for i in range(t):
        a,b,c,d,e,f,g=range(7*i+1,7*i+8)
        rows.extend([(b,d,f),(b,e,g),(a,d,e),(a,f,g),(c,d,g),(c,e,f)])
    rows.extend((7*i+2,7*i+3,7*((i+1)%t)+1) for i in range(t))
    return [tuple(sign*x for x in row) for row in rows for sign in [1,-1]]
