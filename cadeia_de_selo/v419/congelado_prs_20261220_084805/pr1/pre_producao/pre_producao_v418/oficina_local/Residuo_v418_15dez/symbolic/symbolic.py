"""Exact Davis-Putnam elimination on signed integer clauses.

Each row is a pair of masks (positive, negative). Only the current CNF and the
positive tails needed to lift one witness are required. No boundary truth tables.
All candidate pairs are processed, including those filtered out immediately.
"""
from collections import Counter


def width(row):
    a,b = row
    return a.bit_count()+b.bit_count()


def indices(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask ^= low


def antichain(unique,cost):
    """Input has no duplicate or tautological rows. Compare only shorter rows."""
    layers = {}
    for row in unique:
        layers.setdefault(width(row),[]).append(row)
    out = []
    for k in sorted(layers):
        take = []
        for p,q in layers[k]:
            for a,b in out:
                cost['subsumption_tests'] += 1
                if a&p==a and b&q==b:
                    cost['subsumed'] += 1
                    break
            else:
                take.append((p,q))
        out.extend(take)
    return out


def initial(raw,ids,init):
    seen = {}
    for row in raw:
        p=q=0
        for lit in row:
            atom = 1 << ids[abs(lit)]
            if lit>0:
                p |= atom
            else:
                q |= atom
        init['repeated_literals'] += len(row)-width((p,q))
        if p&q:
            init['tautologies'] += 1
        elif (p,q) in seen:
            init['duplicates'] += 1
        else:
            seen[p,q] = None
    init['distinct_rows'] = len(seen)
    return antichain(seen,init)


def choose(rows,policy,plan):
    """Score all live variables. The descending control pays the same audit."""
    occurrence = {}
    for row in rows:
        size=width(row)
        for side,mask in enumerate(row):
            for i in indices(mask):
                cell=occurrence.setdefault(i,[0,0,0,0])
                cell[side]+=1
                cell[2+side]+=size-1
        plan['literals_scanned']+=size
    plan['rows_scanned']+=len(rows)
    plan['pivot_candidates']+=len(occurrence)
    best=None
    for i,(a,b,la,lb) in occurrence.items():
        pairs,slots=a*b,la*b+lb*a
        plan['sum_estimated_pairs']+=pairs
        plan['sum_estimated_slots']+=slots
        # Pure signs cost zero. Prefer to remove more rows on a tie.
        rank=(pairs,slots,-a-b,i) if policy=='economy' else (-i,)
        if best is None or rank<best[0]:
            best=rank,i,pairs,slots
    _,i,count,slots=best
    return i,count,slots


def project(rows,index,cost,peaks):
    """Join only the touched clauses, preserving the others once."""
    pos,neg=[],[]
    unique={}
    bit=1<<index
    for p,q in rows:
        if p&bit:
            pos.append((p^bit,q))
        elif q&bit:
            neg.append((p,q^bit))
        else:
            unique[p,q]=None
    cost['partition_visits']+=len(rows)
    if not pos or not neg:
        cost['pure_steps']+=1
    count=len(pos)*len(neg)
    cost['pairs']+=count
    keep=len(unique)
    kept_slots=sum(map(width,unique))
    cost['untouched_rows']+=keep
    # Logical volume before filtering. Pairs are streamed, not buffered.
    peaks['raw_rows']=max(peaks['raw_rows'],keep+count)
    peaks['pairs_one_step']=max(peaks['pairs_one_step'],count)
    slots=0
    for p,q in pos:
        for a,b in neg:
            provisional=width((p,q))+width((a,b))
            slots+=provisional
            u,v=p|a,q|b
            cost['duplicate_literals']+=provisional-width((u,v))
            if u&v:
                cost['tautologies']+=1
            elif (u,v) in unique:
                cost['duplicates']+=1
            else:
                unique[u,v]=None
    cost['joined_literal_slots']+=slots
    cost['distinct_insertions']+=len(unique)-keep
    peaks['raw_slots']=max(peaks['raw_slots'],kept_slots+slots)
    peaks['unique_rows']=max(peaks['unique_rows'],len(unique))
    peaks['unique_slots']=max(peaks['unique_slots'],sum(map(width,unique)))
    # If x has no negative occurrences then x=true is always safe.
    rule=pos if neg else None
    return antichain(unique,cost),rule,count,slots


def lift(trail,names,raw):
    word=0
    probes=0
    for i,tails in reversed(trail):
        if tails is None:
            word|=1<<i
        else:
            for p,q in tails:
                probes+=1
                if not (p&word or q&~word):
                    word|=1<<i
                    break
    witness={x:bool(word&(1<<i)) for i,x in enumerate(names)}
    if not all(any(witness[abs(a)]==(a>0) for a in c) for c in raw):
        raise AssertionError('witness lift failed')
    return witness,probes


def solve(formula,policy='economy',audit=None):
    if policy not in ('economy','descending'):
        raise ValueError('unknown policy')
    raw=[tuple(row) for row in formula]
    if any(type(x) is not int or x==0 for c in raw for x in c):
        raise ValueError('expected signed nonzero integer literals')
    names=sorted({abs(x) for c in raw for x in c})
    ids={x:i for i,x in enumerate(names)}
    init=Counter(clauses=len(raw),literals=sum(map(len,raw)))
    rows=initial(raw,ids,init)
    init['kept_rows']=len(rows)
    init['kept_slots']=sum(map(width,rows))
    if audit is not None:
        audit(ids,None,None,rows)
    plan=Counter(rows_scanned=0,literals_scanned=0,pivot_candidates=0,
                 sum_estimated_pairs=0,sum_estimated_slots=0)
    cost=Counter(partition_visits=0,pairs=0,joined_literal_slots=0,tautologies=0,
                 duplicate_literals=0,duplicates=0,pure_steps=0,distinct_insertions=0,
                 subsumption_tests=0,subsumed=0,retained_tails=0,retained_tail_slots=0)
    peaks=Counter(raw_rows=0,raw_slots=0,pairs_one_step=0,unique_rows=0,
                  unique_slots=0,after_rows=0,after_slots=0,after_width=0)
    trail=[]
    while rows and rows[0]!=(0,0):
        i,pairs,slots=choose(rows,policy,plan)
        after,rule,count,size=project(rows,i,cost,peaks)
        assert (pairs,slots)==(count,size)
        if audit is not None:
            audit(ids,i,rows,after)
        trail.append((i,rule))
        if rule is not None:
            cost['retained_tails']+=len(rule)
            cost['retained_tail_slots']+=sum(map(width,rule))
        peaks['after_rows']=max(peaks['after_rows'],len(after))
        peaks['after_slots']=max(peaks['after_slots'],sum(map(width,after)))
        peaks['after_width']=max(peaks['after_width'],max(map(width,after),default=0))
        rows=after
    assert cost['pairs']==cost['tautologies']+cost['duplicates']+cost['distinct_insertions']
    assert len(trail)<=len(names)
    model,lookups=(None,0) if rows else lift(trail,names,raw)
    return dict(status='UNSAT' if rows else 'SAT',policy=policy,n=len(names),init=init,
                plan=plan,cost=cost,peaks=peaks,pivots=[names[i] for i,_ in trail],
                terminal_rows=len(rows),lift_probes=lookups,witness=model)
