"""Exact list test, normalized comparison and independent truth tables."""
import json
from itertools import combinations,product
from collections import Counter
from math import comb
def xor_graph(k,odd):
 edges=list(combinations(range(k+1),2))
 f=[]
 for vertex in range(k+1):
  vs=[i for i,e in enumerate(edges,1) if vertex in e]
  for bits in product((0,1),repeat=k):
   if sum(bits)%2!=int(odd and vertex==0):
    f.append(tuple(-i if b else i for i,b in zip(vs,bits)))
 return len(edges),f
def truth(f,n):
 return sum(all(any((x>0)==a[abs(x)-1] for x in c) for c in f) for a in product([False,True],repeat=n))
def raw(f,n,k):
 r=[tuple(x for x in a if x!=i)+tuple(x for x in b if x!=-i)
       for i in range(1,n+1) for a in f for b in f]
 return f+[c for c in r if len(c)<=k],min(map(len,r))
def finite(f,n,k):
 rows={frozenset(c) for c in f}
 rounds=[]
 while True:
  before=len(rows)
  for i in range(1,n+1):
   left=[c-{i} for c in rows if i in c]
   right=[c-{-i} for c in rows if -i in c]
   for a in left:
    for b in right:
     c=a|b
     if len(c)<=k and not any(-x in c for x in c):
      rows.add(c)
  rounds.append(len(rows))
  if frozenset() in rows or len(rows)==before:return (len(rows),frozenset() in rows,len(rounds))
def run():
 evidence=[]
 for k in (3,4,5):
  for odd in (0,1):
   n,f=xor_graph(k,odd)
   g,w=raw(f,n,k)
   t=truth(f,n)
   assert t==(0 if odd else 2**(n-k))
   assert g==f and w==2*k-2
   h=finite(f,n,k)
   assert h[:2]==(len(f),False)
   info=dict(width=k,charge=odd,variables=n,rows=len(f),models=t,
             raw_min=w,raw_fixed=g==f,normalized_fixed=h[:2]==(len(f),False))
   if k==3:
    info['formula_signed_from_1']=f
    info['normalized_width4_refuted']=finite(f,n,4)[1]
    assert info['normalized_width4_refuted']==bool(odd)
   evidence.append(info)
 x=[(1,)]
 growth=[1]
 for j in range(6):
  m=growth[-1]
  growth.append(m+m*m)
  if j<4:
   x,d=raw(x,1,1)
   assert len(x)==growth[-1] and set(x)=={(1,)}
 return dict(xor=evidence,unit_sizes=growth,unit_materialized_through=4)
if __name__=='__main__':
 print(json.dumps(run(),indent=2))
