"""Two rational projections for CNF. No assignment enumeration in the tests.
The reference checker in checks.py is separate. Python >= 3.10.
"""
from fractions import Fraction as Q
from itertools import combinations, chain
from math import comb

from anf.compress import compress, valid


def affine_image(cnf, use_anf):
    """Project the affine envelope to the original variables, once.
    A coordinate is a nonnegative integer with bit 0 for its constant.
    No auxiliary coordinate is counted as an original variable.
    """
    if use_anf:
        result = compress(cnf)
        if result['status'] == 'UNSAT':
            return None
        labels = result['labels']
        form = {i: 2 << j for j, i in enumerate(result['free_indices'])}
        for step in reversed(result['rules']):
            for i, poly in step:
                v = 0
                for mon in poly:
                    assert mon.bit_count() <= 1
                    v ^= 1 if not mon else form[mon.bit_length()-1]
                form[i] = v
        # Independent columns of the projection to original coordinates.
        offset = sum((form[i]&1) << i for i in range(len(labels)))
        pivots = {}
        for j in range(len(result['free_indices'])):
            v = sum(((form[i]>>(j+1))&1) << i for i in range(len(labels)))
            while v:
                k = v.bit_length()
                if k not in pivots:
                    pivots[k] = v
                    break
                v ^= pivots[k]
        cols = list(pivots.values())
        return {x: ((offset>>i)&1) | sum(((v>>i)&1) << (j+1)
                for j,v in enumerate(cols)) for i,x in enumerate(labels)}, len(cols)
    labels = sorted({abs(l) for c in cnf for l in c})
    return {x: 2 << i for i,x in enumerate(labels)}, len(labels)


def flat_size(rows, q):
    """Count solutions of affine equations by rank. Low bit is RHS."""
    pivots = {}
    for row in rows:
        while row > 1:
            b = row.bit_length()
            if b not in pivots:
                pivots[b] = row
                break
            row ^= pivots[b]
        if row == 1:
            return 0
    return 1 << (q - len(pivots))


def normal_equations(matrix, sign, stats):
    """Solve a possibly singular symmetric Gram system by exact elimination.
    Minimize sign*c^T matrix*c subject to c[0]=1. No pivot tolerance.
    """
    n = len(matrix) - 1
    rows = [[Q(sign*x) for x in m[1:]] + [Q(-sign*m[0])] for m in matrix[1:]]
    pivots = []
    for j in range(n):
        k = len(pivots)
        p = next((i for i in range(k,n) if rows[i][j]),None)
        if p is None:
            continue
        rows[k],rows[p] = rows[p],rows[k]
        pivots.append(j)
        divisor = rows[k][j]
        for l in range(j,n+1):
            rows[k][l] /= divisor
        for i in range(n):
            if i == k or not rows[i][j]:
                continue
            factor = rows[i][j]
            for l in range(j,n+1):
                rows[i][l] -= factor * rows[k][l]
                stats['updates'] += 1
    assert all(not any(row) for row in rows[len(pivots):])
    c = [Q(1)] + [Q(0)]*n
    for i,j in enumerate(pivots):
        c[j+1] = rows[i][-1]
    assert all(sum(a*b for a,b in zip(row,c)) == 0 for row in matrix[1:])
    return c,len(pivots)


def score(matrix, coeff):
    return sum(coeff[i]*coeff[j]*v for i,row in enumerate(matrix) for j,v in enumerate(row))


def certify(cnf, degree=1, use_anf=True, extract=True):
    """Return a proof interval, counting assignments to distinct occurring IDs."""
    assert isinstance(degree, int) and degree >= 0
    cnf = tuple(tuple(c) for c in cnf)
    if any(type(l) is not int or not l for c in cnf for l in c):
        raise ValueError('nonzero signed variable IDs required')
    aff = affine_image(cnf,use_anf)
    if aff is None:
        return dict(status='UNSAT', source='ANF', lower='0', upper='0', jobs=0)
    form, q = aff
    # Clause violation requires each literal to be false.
    bad = [tuple(form[abs(l)] ^ int(l<0) for l in c) for c in cnf]
    m = len(bad)
    keys = list(chain.from_iterable(combinations(range(m),i) for i in range(min(m,degree)+1)))
    k = len(keys)
    assert k == sum(comb(m,i) for i in range(min(m,degree)+1))
    flats = [tuple(chain.from_iterable(bad[i] for i in key)) for key in keys]
    stats = dict(q=q, m=m, degree=degree, features=k, jobs=0, updates=0, source='GRAM')
    def entries(prefix=()):
        high = [[0]*k for _ in keys]
        low = [[0]*k for _ in keys]
        for i in range(k):
            for j in range(i+1):
                rows = prefix + flats[i] + flats[j]
                u = flat_size(rows,q)
                l = u - sum(flat_size(rows+c,q) for c in bad)
                stats['jobs'] += 1+m
                high[i][j] = high[j][i] = u
                low[i][j] = low[j][i] = l
        return high,low
    high,low = entries()
    a,rank_u = normal_equations(high,1,stats)
    b,rank_l = normal_equations(low,-1,stats)
    upper, lower = score(high,a), score(low,b)
    assert lower <= upper and upper >= 0
    stats.update(lower=str(lower),upper=str(upper),rank_u=rank_u,rank_l=rank_l,
                 status='UNSAT' if upper<1 else 'SAT' if lower>0 else 'OPEN',
                 root_jobs=stats['jobs'])
    if extract and lower > 0:
        # The two signed sums add to the parent's positive value.
        prefix = ()
        value = lower
        word = 0
        for i in range(q):
            row = 2 << i
            zero = score(entries(prefix+(row,))[1],b)
            bit = int(zero <= 0)
            value = value - zero if bit else zero
            assert value > 0
            word |= bit << i
            prefix += (row|bit,)
        witness = {i:bool((v&1)^(((v>>1)&word).bit_count()&1)) for i,v in form.items()}
        assert valid(cnf,witness) and value==1
        stats['witness'] = witness
    assert stats['jobs'] <= (1+q)*(m+1)*k*(k+1)//2
    return stats
