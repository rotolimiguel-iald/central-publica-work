"""Exact replay of the previous finite controls with an independent moments test."""
from itertools import combinations, product
from random import Random

def instances():
    def simple(n):
        return [[j*s for j,s in enumerate(signs,1) if s]
                for signs in product((-1,0,1), repeat=n)]
    for size in range(5):
        for cs in product(simple(2),repeat=size):
            yield 2, cs
        for cs in combinations(simple(3),size):
            yield 3, cs
    yield from [(0,[]),(0,[[]]),(1,[[1,1]]),(1,[[1,-1]]),(1,[[1],[-1],[1,-1]]),
                (2,[[1],[-1],[2],[-2]]),(2,[[1],[1],[1]])]
    rng = Random(418)
    for _ in range(1500):
        n = rng.randint(4,7)
        m = rng.randint(8,18)
        yield n, [[v*rng.choice([-1,1]) for v in rng.sample(range(1,n+1),3)] for i in range(m)]
    p = [[(i+1)*s for i,s in enumerate(row)] for row in product((1,-1),repeat=3)]
    yield 4,p
    yield 4,p[:-1]+[[1,2,4]]

