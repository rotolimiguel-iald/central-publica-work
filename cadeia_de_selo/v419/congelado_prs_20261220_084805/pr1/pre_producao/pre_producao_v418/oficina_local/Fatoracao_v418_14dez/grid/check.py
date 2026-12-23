"""Independent local projection and cut controls. Print a JSON receipt."""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
from random import Random
import json
import sys

from parity import charges, contract, grid, input_blocks, orders


def require(test, reason):
    if not test:
        raise AssertionError(reason)


def digest(x):
    return sha256(json.dumps(x, separators=(",", ":")).encode()).hexdigest()


class LocalProjection:
    """Count assignments to the original clauses touching each component.

    Enumerate only incident variables, both internal and boundary. The
    resulting histogram gives the true multiplicity of every boundary word.
    This path does not merge masks or infer counts by rank.
    """
    def __init__(self, r, rhs, tally):
        self.edges = grid(r)
        self.blocks = input_blocks(r, rhs)
        self.rhs = rhs
        self.tally = tally
        self.seen = {}
        require(len(self.edges) <= 12, "reference domain too large")
        for i, block in enumerate(self.blocks):
            incident = [e for e, pair in enumerate(self.edges, 1) if i in pair]
            for bits in product((0, 1), repeat=len(incident)):
                signs = {x if b else -x for x, b in zip(incident, bits)}
                ok = all(any(x in signs for x in clause) for clause in block)
                require(ok == (sum(bits) % 2 == rhs[i]), "wrong CNF block")
                tally["vertex_words"] += 1

    def __call__(self, factor):
        self.tally["factors_checked"] += 1
        cells = factor.vertices
        if cells in self.seen:
            require(factor == self.seen[cells], "order-dependent factor")
            return
        self.seen[cells] = factor
        subset = {i for i in range(len(self.rhs)) if cells >> i & 1}
        rows = [set(c) for i in subset for c in self.blocks[i]]
        incident = [i for i, (a, b) in enumerate(self.edges, 1) if a in subset or b in subset]
        boundary = [i for i, (a, b) in enumerate(self.edges, 1) if (a in subset) != (b in subset)]
        require(factor.boundary == sum(1 << (e-1) for e in boundary), "wrong support")
        histogram = Counter()
        for bits in product((0, 1), repeat=len(incident)):
            signs = {e if b else -e for e, b in zip(incident, bits)}
            if all(c & signs for c in rows):
                histogram[tuple(int(e in signs) for e in boundary)] += 1
        for b in product((0, 1), repeat=len(boundary)):
            expected = (1 << factor.free) if sum(b) % 2 == factor.bit else 0
            require(histogram[b] == expected, "wrong local projection or multiplicity")
        self.tally["distinct_projections"] += 1
        self.tally["boundary_words"] += 1 << len(boundary)
        self.tally["incident_assignments"] += 1 << len(incident)


def check_small():
    tally = Counter()
    rng = Random(418)
    for r in (1, 2, 3):
        if r <= 2:
            vectors = list(product((0, 1), repeat=r*r))
            cases = list(permutations(range(len(grid(r)))))
        else:
            vectors = [charges(3, bit) for bit in (0, 1)]
            vectors += [tuple(rng.randrange(2) for _ in range(9)) for _ in range(4)]
            cases = [order for _, order in orders(3)]
        for rhs in vectors:
            reference = LocalProjection(r, rhs, tally)
            for order in cases:
                result = contract(r, rhs, order, reference)
                tally[result["status"]] += 1
                count = 0 if sum(rhs) % 2 else 1 << ((r-1)**2)
                require(result["models"] == count, "wrong count")
    return dict(tally)


def all_balanced(r):
    """All balanced vertex subsets, even disconnected ones."""
    edges = grid(r)
    n = r*r
    total, least = 0, len(edges)
    for cells in range(1 << n):
        if n <= 3*cells.bit_count() <= 2*n:
            cut = sum(((cells >> i) ^ (cells >> j)) & 1 for i, j in edges)
            require(cut >= r, "mixed-line bound")
            total += 1
            least = min(least, cut)
    return dict(side=r, subsets=total, min_width=least)


def run():
    runs = []
    for r in (2, 3, 4, 8, 16, 32, 64):
        for tag, order in orders(r):
            even, odd = (contract(r, charges(r, b), order) for b in (0, 1))
            for row in (even, odd):
                require(row["balanced"]["width"] >= r, "balanced width")
                require(row["peak_local_clauses"] == 1 << (row["peak_width"] - 1),
                        "expanded local factor size")
                require(row["input_clauses"] <= 8*r*r, "input bound")
            require(even["models"] == 1 << ((r-1)**2) and odd["models"] == 0,
                    "count parity")
            # Only the final false constant contributes one extra empty clause.
            for key in even:
                if key not in {"status", "models", "root_bit", "witness", "total_local_clauses"}:
                    require(even[key] == odd[key], "charge-dependent contraction schedule")
            require(odd["total_local_clauses"] == even["total_local_clauses"]+1,
                    "wrong terminal constant")
            if tag == "snake":
                require(even["peak_width"] == (2 if r == 2 else r+1), "snake width")
            if tag == "comb":
                require(even["peak_width"] == (r-1)**2 + r//2, "comb width")
            runs.append(dict(side=r, order=tag, order_sha256=digest(order),
                             even=even, odd=odd))
    return dict(test_result="PASS", python=sys.version.split()[0],
                sources={p: sha256(Path(__file__).with_name(p).read_bytes()).hexdigest()
                         for p in ("parity.py", "check.py")},
                scope="Local XOR factors only. Exact implicit volumes, no expanded grid factors.",
                small=check_small(), balanced=[all_balanced(r) for r in (2, 3, 4)],
                runs=runs)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
