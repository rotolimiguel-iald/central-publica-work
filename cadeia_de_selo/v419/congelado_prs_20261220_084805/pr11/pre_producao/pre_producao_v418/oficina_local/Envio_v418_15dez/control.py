"""Exact software controls of the symbolic channel, independent of SAT labels."""
from itertools import product
from fractions import Fraction as Q
from moments_lib import instances
import json
if not __debug__:
    raise RuntimeError("Assertions are required")

def formula_word(formula):
    word=[]
    # The fixture uses signed variables 1 .. n. Tape indices are zero based.
    for clause in formula:
        for literal in clause:
            word.append(1 if literal>0 else 2)
            word.extend([0]*(abs(literal)-1))
        word.append(3)
    return word+[4,5]

def pack(word):
    a=1
    for c in reversed(word):
        a=8*a+c
    return a

def unpack(a):
    word=[]
    while a>=8:
        a,d=divmod(a,8)
        word.append(d)
    assert a==1
    return word

def bit_cell(b, closed):
    return Q(3 if b else 1,4), Q(0) if closed else Q(5,12)

eps=Q(1,5)
cases=0
decoders={}
for c,closed in product(range(8),(False,True)):
    xs=[bit_cell((c>>j)&1,closed) for j in range(3)]
    for x,y in xs:
        assert x*(1-x)-y*y>0
    for signs in product((-1,1),repeat=4):
        read=sum((x+signs[i]*eps>Q(1,2))<<i for i,(x,y) in enumerate(xs))
        phase=xs[0][1]+signs[3]*eps<Q(5,24)
        assert read==c and phase==closed
        cases+=1
    decoders[c,closed]=(read,phase)
total=longest=maxwidth=symbols=0
for _,formula in instances():
    w=formula_word(formula)
    a=pack(w)
    x=Q(1,4)+Q(1,4*a)
    assert (4*a).bit_length()==3*len(w)+3
    assert 8**len(w)<=a<2*(8**len(w))
    assert 1/(4*x-1)==a
    assert unpack(a)==w
    assert abs(x-Q(3,8))<=eps
    for closed in (False,True):
        y=0 if closed else Q(1,4)
        assert x*(1-x)-y*y>0
        assert [decoders[c,closed][0] for c in w]==w
        assert decoders[w[0],closed][1]==closed
    total+=1
    symbols+=len(w)
    longest=max(longest,len(w))
    maxwidth=max(maxwidth,(4*a).bit_length())
print(json.dumps(dict(formulas=total,octal_symbols=symbols,max_length=longest,
    max_integer_bits=maxwidth,symbol_corner_cases=cases,bit_slack=str(Q(1,4)-eps),
    tag_slack=str(Q(5,24)-eps),domain="symbolic rational data, no physical samples or SAT labels"),indent=2))
