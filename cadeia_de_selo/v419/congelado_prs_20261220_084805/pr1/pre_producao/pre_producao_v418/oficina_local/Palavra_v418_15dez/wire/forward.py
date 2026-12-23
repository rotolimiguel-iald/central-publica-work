"""One-sided reference tape for exact signed CNF elimination.
The elimination core is the local symbolic reader; serialization is new.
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


def size(v):
    return max(1,(v.bit_length()+6)//7)


def emit(dst,value):
    while value>=128:
        dst.append((value&127)|128)
        value >>= 7
    dst.append(value)


def tail_size(row):
    a,b=row
    return size(width(row))+sum(size((i<<1)|int(bool((a>>i)&1))) for i in indices(a|b))


def frame(i,side,tails):
    packet=bytearray()
    emit(packet,2*i+int(side))
    emit(packet,len(tails))
    for a,b in tails:
        emit(packet,(a|b).bit_count())
        for j in indices(a|b):
            emit(packet,(j<<1)|int(bool((a>>j)&1)))
    return bytes(packet)


def measure(i,side,tails):
    return size(2*i+int(side))+size(len(tails))+sum(map(tail_size,tails))


def reference(i,pos,neg,ref):
    plus=measure(i,True,pos)
    minus=measure(i,False,neg)
    sign=plus<=minus
    tails=pos if sign else neg
    out=frame(i,sign,tails)
    assert len(out)==min(plus,minus)
    ref['positive_baseline_bytes']+=plus
    ref['negative_baseline_bytes']+=minus
    ref['tail_rows_inspected']+=len(pos)+len(neg)
    ref['tail_slots_inspected']+=sum(map(width,pos))+sum(map(width,neg))
    ref['positive_frames' if sign else 'negative_frames']+=1
    ref['ties']+=int(plus==minus)
    ref['larger_count_for_fewer_bytes']+=int(len(tails)>min(len(pos),len(neg))
                                            and plus!=minus)
    ref['pivot_token_bytes']+=size(2*i+int(sign))
    ref['reference_bytes']+=len(out)-size(2*i+int(sign))
    ref['frames_bytes']+=len(out)
    ref['max_frame_bytes']=max(ref['max_frame_bytes'],len(out))
    ref['tail_rows_encoded']+=len(tails)
    ref['tail_slots_encoded']+=sum(map(width,tails))
    ref['max_frame_tails']=max(ref['max_frame_tails'],len(tails))
    return out


def project(rows,index,cost,peaks,ref):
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
    packet=reference(index,pos,neg,ref)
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
    return antichain(unique,cost),packet,count,slots


def encode(formula,policy='economy',audit=None):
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
        audit(ids,None,None,rows,None)
    plan=Counter(rows_scanned=0,literals_scanned=0,pivot_candidates=0,
                 sum_estimated_pairs=0,sum_estimated_slots=0)
    cost=Counter(partition_visits=0,pairs=0,joined_literal_slots=0,tautologies=0,
                 duplicate_literals=0,duplicates=0,pure_steps=0,distinct_insertions=0,
                 subsumption_tests=0,subsumed=0)
    peaks=Counter(raw_rows=0,raw_slots=0,pairs_one_step=0,unique_rows=0,
                  unique_slots=0,after_rows=0,after_slots=0,after_width=0)
    ref=Counter(frames_bytes=0,pivot_token_bytes=0,reference_bytes=0,positive_baseline_bytes=0,negative_baseline_bytes=0,
                tail_rows_encoded=0,tail_slots_encoded=0,max_frame_bytes=0,
                max_frame_tails=0)
    trail=[]
    while rows and rows[0]!=(0,0):
        i,pairs,slots=choose(rows,policy,plan)
        after,packet,count,joined=project(rows,i,cost,peaks,ref)
        assert (pairs,slots)==(count,joined)
        if audit is not None:
            audit(ids,i,rows,after,packet)
        trail.append(packet)
        peaks['after_rows']=max(peaks['after_rows'],len(after))
        peaks['after_slots']=max(peaks['after_slots'],sum(map(width,after)))
        peaks['after_width']=max(peaks['after_width'],max(map(width,after),default=0))
        rows=after
    assert cost['pairs']==cost['tautologies']+cost['duplicates']+cost['distinct_insertions']
    assert len(trail)<=len(names)
    n,t=len(names),len(trail)
    # Integral check of the bound, avoiding floating-point roundoff.
    unit=size(2*n)
    excess=max(0,ref['frames_bytes']-t*(unit+1))
    assert excess**2<=(1+n*unit)**2*t*cost['pairs']
    if rows:
        payload=bytes([0])
        ref['header_bytes']=1
        ref['discarded_bytes']=ref['frames_bytes']
    else:
        header=bytearray([1])
        emit(header,n)
        for x in names:
            emit(header,x)
        emit(header,t)
        ref['header_bytes']=len(header)
        ref['discarded_bytes']=0
        payload=bytes(header)+b''.join(reversed(trail))
    ref['sent_bytes']=len(payload)
    assert ref['reference_bytes']+ref['pivot_token_bytes']==ref['frames_bytes']
    assert ref['sent_bytes']==ref['header_bytes']+ref['frames_bytes']-ref['discarded_bytes']
    return payload,dict(n=n,steps=t,status='UNSAT' if rows else 'SAT',policy=policy,
                        init=init,plan=plan,cost=cost,peaks=peaks,ref=ref)
