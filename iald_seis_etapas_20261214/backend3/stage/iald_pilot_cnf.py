"""Classical finite simulation of CNF projections. Independent of the Bancada.
No solver result or PR is an assertion about unrestricted complexity classes.
"""
from __future__ import annotations
import hashlib
import json
import math
import re
import time
from collections import Counter
from functools import lru_cache

class InvalidCNF(ValueError):pass
class BudgetExceeded(ValueError):pass
def _digest(raw):return hashlib.sha256(raw).hexdigest()
def _json(x):return json.dumps(x,separators=(',',':'),sort_keys=True,allow_nan=False).encode()

def normalize(n,clauses):
    if type(n) is not int or not 0<=n<=20:raise InvalidCNF('n must be 0..20')
    if type(clauses) is not list or len(clauses)>128:raise InvalidCNF('clauses')
    if any(type(c) is not list or len(c)>64 for c in clauses):raise InvalidCNF('clause shape')
    if sum(map(len,clauses))>1024:raise InvalidCNF('literal budget')
    if any(type(x) is not int or x==0 or abs(x)>n for c in clauses for x in c):raise InvalidCNF('signed literal')
    return tuple(tuple(c) for c in clauses)

def from_prompt(query):
    # A dedicated line, never substring-execute a document or arbitrary Python.
    if type(query) is not str or len(query)>12000:return None
    marks=re.findall(r'(?im)^[ \t]*(?:simular +|pinar +)?cnf[ \t]+(?:n[ \t]*=[ \t]*)?(\d{1,3})[ \t]*:[ \t]*(.*?)[ \t]*$',query)
    if not marks:return None
    if len(marks)!=1:raise InvalidCNF('one CNF per message')
    n,raw=marks[0]
    if not re.fullmatch(r'[\[\]\d,\- \t]{2,7000}',raw) or raw.count('[')>129:raise InvalidCNF('format')
    try:clauses=json.loads(raw)
    except (ValueError,RecursionError):raise InvalidCNF('syntax') from None
    normalize(int(n),clauses)
    return int(n),clauses

def _tree(n,clauses,cutoff):
    # Count models by restriction. Branches whose residual is zero or one end
    # immediately. A skipped variable contributes both readings, including free bits.
    nodes=0; witness=None; book=Counter()
    def go(row,mask,value):
        nonlocal nodes,witness
        nodes+=1
        if nodes>50000 or (nodes%256==0 and time.perf_counter()>cutoff):raise BudgetExceeded('tree')
        if not row:
            if witness is None:witness=value
            book['free']+=1
            return 1<<(n-mask.bit_count())
        clause=min(row,key=len)
        if not clause:
            book['zero']+=1
            return 0
        tag=abs(clause[0])
        bit=1<<(tag-1)
        options=(clause[0],) if len(clause)==1 else (-tag,tag)
        book['forced' if len(options)==1 else 'split']+=1
        total=0
        for lit in options:
            sub=tuple(tuple(x for x in c if x!=-lit) for c in row if lit not in c)
            total+=go(sub,mask|bit,value|(bit if lit>0 else 0))
        return total
    answer=go(clauses,0,0)
    return answer,witness,nodes,dict(book)

def _masks(n):
    # Little-endian enumeration. One bit per assignment, variable zero flips fastest.
    width=1<<n
    allbits=(1<<width)-1
    return allbits,[(allbits//((1<<(1<<j))+1))<<(1<<j) for j in range(n)]

def _spectrum(n,clauses,cutoff):
    allbits,axes=_masks(n)
    bins={0:allbits}
    for c in clauses:
        hit=0
        for lit in c:
            x=axes[abs(lit)-1]
            hit|=x if lit>0 else allbits^x
        nxt={}
        for energy,states in bins.items():
            a=states&hit;b=states^a
            if a:nxt[energy]=nxt.get(energy,0)|a
            if b:nxt[energy+1]=nxt.get(energy+1,0)|b
        bins=nxt
        if time.perf_counter()>cutoff:raise BudgetExceeded('spectrum')
    zero=bins.get(0,0)
    # Möbius transformation over F2, as a second representation of the truth table.
    anf=zero
    for j,mask in enumerate(axes):anf^=(anf<<(1<<j))&mask
    check=anf
    for j,mask in enumerate(axes):check^=(check<<(1<<j))&mask
    if check!=zero:raise ArithmeticError('Möbius')
    hist={k:v.bit_count() for k,v in sorted(bins.items())}
    if sum(hist.values())!=1<<n:raise ArithmeticError('mass')
    return hist,zero,anf

def run(n,clauses):
    rows=normalize(n,clauses);t=time.perf_counter()
    count,w,nodes,book=_tree(n,rows,t+1.75)
    hist,zero,anf=_spectrum(n,rows,t+2.5)
    if count!=hist.get(0,0) or (w is None)!=(count==0):raise ArithmeticError('two readers disagree')
    if w is not None and (not (zero>>w)&1 or any(not any(bool(w&(1<<(abs(x)-1)))==(x>0) for x in c) for c in rows)):
        raise ArithmeticError('witness rejected')
    size=((1<<n)+7)//8
    # With s=(n+1) ln2 and integer cost >=1 for every false reading,
    # the tail is bounded by (#false)/2^(n+1), strictly less than one.
    false=(1<<n)-count
    return dict(schema='iald-cnf-sim-1',scope='CLASSICAL_FINITE_SIMULATION',input_sha256=_digest(_json([n,rows])),
         n=n,clauses=len(rows),basis_size=1<<n,models=count,sat=bool(count),
         witness=None if w is None else [int(bool(w&(1<<j))) for j in range(n)],
         cost_histogram=hist,projector_rank=count,projector_sha256=_digest(zero.to_bytes(size,'little')),
         uniform_state_weight=[count,1<<n],tail_at_s0=false,tail_upper_s_n_plus_1_ln2=[false,1<<(n+1)],
         anf_terms=anf.bit_count(),anf_sha256=_digest(anf.to_bytes(size,'little')),anf_involution=True,
         tree_nodes=nodes,decisions=book,verified='ZERO_COST_PROJECTOR_AND_INDEPENDENT_BRANCH_COUNT',
         elapsed_ms=round((time.perf_counter()-t)*1000,3),asymptotic_claim=False,physical_quantum_execution=False)

def assignment(keys,preferred):
    # Names correspond only to host-admitted executors. A model cannot insert a new bit.
    if type(keys) not in (list,tuple) or not keys or len(keys)>8 or len(set(keys))!=len(keys) or preferred not in keys:
        raise InvalidCNF('candidate projection')
    n=len(keys);vars=list(range(1,n+1))
    clauses=[vars]+[[-x,-y] for x in vars for y in vars if x<y]
    clauses.append([keys.index(preferred)+1])
    r=run(n,clauses)
    if r['models']!=1 or keys[r['witness'].index(1)]!=preferred:raise ArithmeticError('invalid one-hot proof')
    return {'scope':'ROUTE_ONE_HOT_CONSISTENCY_ONLY','variables':list(keys),'witness':r['witness'],
            'input_sha256':r['input_sha256'],'projector_sha256':r['projector_sha256'],'models':r['models']}
