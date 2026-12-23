"""Independent signed-literal replay. The 10 Lean outputs serve as external checkpoints."""
from collections import Counter
from itertools import product
from math import isqrt
from pathlib import Path
import json, re, sys
sys.dont_write_bytecode = True
from moments_lib import instances


def replay(cs):
    signed = {x for c in cs for x in c}
    lengths = sum(abs(x) for c in cs for x in c)
    size = lengths + len(cs) + 2
    mixed = sorted(x for x in signed if x > 0 and -x in signed)
    b = len(mixed)
    assert b * (b+1) <= size and b <= isqrt(size)
    a = [False] + [x in signed and -x not in signed for x in range(1,size+1)]
    # Start, survey and final cleanup. Count outer TM2 transitions.
    steps = size+1 + 2*lengths+len(cs)+3 + 2*size+5
    one_pass = 2*lengths+sum(map(len,cs))+len(cs)+1
    visits = 0
    while True:
        visits += 1
        steps += one_pass+1
        yes = all(any(a[abs(x)] == (x > 0) for x in c) for c in cs)
        if yes:
            break
        for j in mixed:
            if a[j]:
                a[j] = False
            else:
                a[j] = True
                steps += 2*j + size
                break
        else:
            steps += size+1
            break
    assert visits <= 2**b and (yes or visits == 2**b)
    assert steps <= visits*(6*size+4)+8*size+10
    return size, steps, visits, yes, b


def truth(n,cs):
    for word in product((-1,1),repeat=n):
        chosen = {j*s for j,s in enumerate(word,1)}
        if all(not chosen.isdisjoint(c) for c in cs):
            return True
    return False


def pairs(n):
    return [[s*i] for i in range(n,0,-1) for s in (1,-1)]


def main():
    log = (Path(__file__).parent/'Bench_1.log').read_text(encoding='utf8')
    results = re.findall(r'\((\d+), some \((\d+), (\d+), \[(true|false)\]\)\)',log)
    sample = [[],[[]],[[1,2],[-1,2]],[[21],[-21]],[[21],[-4]]]+[pairs(n) for n in range(1,6)]
    assert len(results)==len(sample)
    for f, result in zip(sample,results):
        assert replay(f)[:4] == (*map(int,result[:3]),result[3]=='true')
    twins_log = (Path(__file__).parent/'Twins_2.log').read_text(encoding='utf8')
    twins = re.findall(r'(\d+), some \((\d+), (\d+), \[(true|false)\]\)',twins_log)
    assert len(twins)==12
    records = []
    for n in range(6):
        row = []
        for offset, sign in enumerate((-1,1)):
            cs = [[sign]]
            for j in range(2,n+2):
                cs = [[sign*j],[-sign*j,sign]]+cs
            r = replay(cs)
            result = twins[2*n+offset]
            assert r[:4] == (*map(int,result[:3]),result[3]=='true')
            assert r[3] and r[4]==n and r[0]==n*n+6*n+4 and r[2]==(1 if sign<0 else 2**n)
            row.append(r)
        records.append(dict(b=n,L=row[0][0],negative_visits=row[0][2],negative_steps=row[0][1],
                            positive_visits=row[1][2],positive_steps=row[1][1]))
    total = Counter()
    by_width = Counter()
    for n, cs in instances():
        size,steps,visits,yes,b = replay(cs)
        assert yes == truth(n,cs)
        total['formulas'] += 1
        total['sat' if yes else 'unsat'] += 1
        total['first_success'] += int(yes and visits==1)
        total['first_success_mixed'] += int(yes and visits==1 and b>0)
        total['max_length'] = max(total['max_length'],size)
        total['max_steps'] = max(total['max_steps'],steps)
        by_width[b] += 1
    print(json.dumps(dict(total, widths=dict(sorted(by_width.items())), lean_samples=len(results)+len(twins),twins=records,
        contradictions=[replay(pairs(i)) for i in range(1,11)]),indent=2))


if __name__=='__main__':
    main()
