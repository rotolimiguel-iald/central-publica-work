"""Exact mixed CNF solver. Bits use dense positions; variable names may have gaps.
Search only in pivot columns of the affine forms visible to the nonlinear rows.
Counters are mathematical event counts, not CPU time or Turing machine steps.
"""
from collections import Counter, defaultdict


def extract(raw, pos, counters):
    """Each clause forbids one word. Count distinct forbidden words by parity."""
    grouped = defaultdict(set)
    equations = []
    for row in raw:
        counters['input_literals'] += len(row)
        support = forbidden = 0
        seen = set(row)
        if any(-lit in seen for lit in seen):
            counters['tautologies'] += 1
            continue
        if not seen:
            equations.append((0, 1))
            counters['empty_rows'] += 1
            continue
        for lit in sorted(seen, key=abs):
            bit = 1 << pos[abs(lit)]
            support |= bit
            if lit < 0:
                forbidden |= bit
        grouped[support, forbidden.bit_count() & 1].add(forbidden)
        counters['canonical_before_dedup'] += 1
    counters['support_parity_groups'] = len(grouped)
    remaining = []
    for (support, parity), words in grouped.items():
        k, count = support.bit_count(), len(words)
        counters['distinct_nonempty'] += count
        # A complete parity class has exactly 2**(k-1) words. Never build it.
        if count.bit_length() == k and count & (count - 1) == 0:
            equations.append((support, 1 ^ parity))
            counters['consumed_clauses'] += count
        else:
            remaining.extend((support, word) for word in sorted(words))
    return equations, remaining


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def gauss(equations, counters):
    """Upper pivot p depends only on coordinates below p. Track proof combinations."""
    basis = {}
    conflict = 0
    for j,(mask,rhs) in enumerate(equations):
        proof = 1 << j
        while mask:
            pivot = mask.bit_length()-1
            counters['affine_pivot_tests'] += 1
            if pivot not in basis:
                basis[pivot] = (mask,rhs,proof)
                break
            row, charge, parents = basis[pivot]
            mask ^= row
            rhs ^= charge
            proof ^= parents
            counters['affine_xors'] += 1
        if not mask and rhs and not conflict:
            conflict = proof
    if conflict:
        mask = rhs = 0
        for j in bits(conflict):
            mask ^= equations[j][0]
            rhs ^= equations[j][1]
            counters['verified_proof_rows'] += 1
        assert (mask,rhs)==(0,1)
    return basis,conflict


def expressions(n,basis,counters):
    """Each original bit equals parity(free_bits & mask) XOR offset."""
    forms = []
    for i in range(n):
        if i not in basis:
            forms.append((1<<i,0))
            continue
        row,charge,_ = basis[i]
        m = 0
        for j in bits(row ^ (1<<i)):
            u,v = forms[j]
            m ^= u
            charge ^= v
            counters['expression_xors'] += 1
        forms.append((m,charge))
    return forms


def simplify(remaining,forms,counters):
    """Drop constant false literals, constant true rows and complementary forms."""
    reduced = {}
    for support,word in remaining:
        terms = {}
        for j in bits(support):
            counters['rewritten_literals'] += 1
            m,b = forms[j]
            b ^= (word >> j)&1
            if not m:
                if b:
                    break
                continue
            if m in terms and terms[m]!=b:
                break
            terms[m] = b
        else:
            reduced[tuple(sorted(terms.items()))] = None
            continue
        counters['rows_true_after_substitution'] += 1
    return tuple(reduced)


def directions(rows,counters):
    """Pivot columns span the image of the visible coordinate map."""
    basis = {}
    distinct = sorted({m for row in rows for m,b in row})
    counters['distinct_linear_forms'] = len(distinct)
    for m in distinct:
        while m:
            p = m.bit_length()-1
            counters['visible_pivot_tests'] += 1
            if p not in basis:
                basis[p] = m
                break
            m ^= basis[p]
            counters['visible_xors'] += 1
    return sorted(basis)


def test(rows,word,counters):
    for row in rows:
        counters['rows_tested'] += 1
        for m,b in row:
            counters['forms_tested'] += 1
            if ((word & m).bit_count() & 1) ^ b:
                break
        else:
            return False
    return True


def solve(formula):
    raw = [tuple(c) for c in formula]
    if any(type(lit) is not int or lit==0 for row in raw for lit in row):
        raise ValueError('expected signed nonzero integer literals')
    names = sorted({abs(lit) for row in raw for lit in row})
    pos = {x:i for i,x in enumerate(names)}
    n = len(names)
    prep = Counter(input_clauses=len(raw),input_literals=0,affine_xors=0,
                   expression_xors=0,rewritten_literals=0,visible_xors=0)
    search = Counter(trials=0,direction_writes=0,rows_tested=0,forms_tested=0)
    equations,remaining = extract(raw,pos,prep)
    basis,conflict = gauss(equations,prep)
    out = dict(n=n,prep=prep,search=search,affine_rows=len(equations),
               affine_rank=len(basis),kernel_dimension=n-len(basis),
               residual_before=len(remaining),residual_after=None,
               residual_rank=None,status='UNSAT',witness=None,reason='affine_conflict')
    if conflict:
        out['proof'] = [dict(support=[names[h] for h in bits(equations[j][0])],
                             rhs=equations[j][1]) for j in bits(conflict)]
        return out
    forms = expressions(n,basis,prep)
    rows = simplify(remaining,forms,prep)
    pivots = directions(rows,prep)
    out.update(residual_after=len(rows),residual_rank=len(pivots),reason='exhaustion')
    if () in rows:
        out['reason'] = 'empty_residual_clause'
        return out
    # No list of words is materialized. Nonpivot free bits are fixed at zero.
    for w in range(1<<len(pivots)):
        word = 0
        search['trials'] += 1
        for j in bits(w):
            word |= 1 << pivots[j]
            search['direction_writes'] += 1
        if test(rows,word,search):
            model = {x:bool(((word&m).bit_count()&1)^b)
                     for x,(m,b) in zip(names,forms)}
            search['lifted_bits'] = n
            assert all(any(model[abs(l)]==(l>0) for l in row) for row in raw)
            out.update(status='SAT',witness=model,reason='verified_model')
            break
    return out
