"""Mechanical contraction of the square-grid XOR system over GF(2).

An edge ID is zero-based internally. External CNF literals are signed one-based
IDs. A local factor records only its boundary, parity and multiplicity exponent.
The component's vertex mask is instrumentation for checking the cut theorem.
Only original vertex CNFs are ever materialized.
"""
from dataclasses import dataclass
from itertools import product
from random import Random


def grid(r):
    if type(r) is not int or r <= 0:
        raise ValueError("positive side length required")
    edges = []
    for i in range(r*r):
        row, col = divmod(i, r)
        if col+1 < r:
            edges.append((i, i+1))
        if row+1 < r:
            edges.append((i, i+r))
    return tuple(edges)


def charges(r, odd):
    bits = [int(i % 3 == 1) for i in range(r*r)]
    bits[-1] ^= (sum(bits) % 2) ^ int(odd)
    return tuple(bits)


def orders(r):
    edges = grid(r)
    loc = {edge: i for i, edge in enumerate(edges)}
    ids = tuple(range(len(edges)))
    yield "scan", ids
    yield "rows", tuple(sorted(ids, key=lambda i: edges[i][1]-edges[i][0]))
    snake = [i*r + (j if i % 2 == 0 else r-1-j) for i in range(r) for j in range(r)]
    path = [loc[min(u, v), max(u, v)] for u, v in zip(snake, snake[1:])]
    comb = [loc[j, j+1] for j in range(r-1)]
    comb += [loc[i*r+j, (i+1)*r+j] for j in range(0, r, 2) for i in range(r-1)]
    for name, selected in (("snake", path), ("comb", comb)):
        chosen = set(selected)
        yield name, tuple(selected + [i for i in ids if i not in chosen])
    for seed in (418, 1412, 2026):
        shuffled = list(ids)
        Random(seed).shuffle(shuffled)
        yield "random_" + str(seed), tuple(shuffled)


def input_blocks(r, rhs):
    """Actual input CNF grouped by vertex. At most eight clauses per block."""
    involved = [[] for _ in rhs]
    for i, (a, b) in enumerate(grid(r), 1):
        involved[a].append(i)
        involved[b].append(i)
    blocks = []
    for ids, bit in zip(involved, rhs):
        forbidden = [tuple(-i if x else i for i, x in zip(ids, word))
                     for word in product((0, 1), repeat=len(ids)) if sum(word) % 2 != bit]
        blocks.append(tuple(forbidden))
    return tuple(blocks)


@dataclass(frozen=True)
class Factor:
    vertices: int
    boundary: int
    bit: int
    free: int


def clause_count(w, bit):
    return (1 << (w-1)) if w else bit


def cut_certificate(r, block, edges):
    """Independently verify the first balanced component and its cut."""
    cell = [(block.vertices >> i) & 1 for i in range(r*r)]
    side = sum(cell)
    h = sum(0 < sum(cell[i*r:i*r+r]) < r for i in range(r))
    c = sum(0 < sum(cell[j::r]) < r for j in range(r))
    mask = sum(1 << e for e, (i, j) in enumerate(edges) if cell[i] != cell[j])
    w = mask.bit_count()
    if not (mask == block.boundary and r*r <= 3*side <= 2*r*r
            and w >= h+c >= r and (max(h, c) == r or 3*h*c >= r*r)):
        raise ArithmeticError("balanced cut certificate failed")
    return dict(size=side, width=w, mixed_rows=h, mixed_columns=c,
                vertex_bitmap=hex(block.vertices))


def tree_model(edges, rhs, accepted):
    """Set all non-tree edges to zero and solve the spanning tree from leaves."""
    adj = [[] for _ in rhs]
    for e in accepted:
        a, b = edges[e]
        adj[a].append((b, e))
        adj[b].append((a, e))
    todo = [(0, -1, -1)]
    for node, parent, _ in todo:
        todo.extend((v, node, e) for v, e in adj[node] if v != parent)
    residual = list(rhs)
    bits = 0
    for v, parent, e in reversed(todo[1:]):
        bits |= residual[v] << e
        residual[parent] ^= residual[v]
    if len(todo) != len(rhs) or residual[0]:
        raise ArithmeticError("spanning-tree reconstruction failed")
    return bits


def contract(r, rhs, order, observe=None):
    """Fuse along all edges. No global parity shortcut, even on odd instances.

    If A,B share k edges, one equality fixes one of those k variables after
    choosing the other k-1 freely. Their boundary is the symmetric difference.
    Later internal edge visits are skipped because they were already counted.
    """
    edges = grid(r)
    V, E = r*r, len(edges)
    rhs, order = tuple(rhs), tuple(order)
    if len(rhs) != V or any(x not in (0, 1) for x in rhs):
        raise ValueError("expected one parity bit per vertex")
    if len(order) != E or set(order) != set(range(E)):
        raise ValueError("expected a permutation of all grid edge indices")
    masks = [0]*V
    for e, (i, j) in enumerate(edges):
        masks[i] |= 1 << e
        masks[j] |= 1 << e
    parent = list(range(V))
    factors = [Factor(1 << i, masks[i], rhs[i], 0) for i in range(V)]
    accepted = []
    stats = dict(vertices=V, edges=E, visited=0, merges=0, skipped=0, forgotten=0,
                 factors_created=0, peak_width=0, width_sum=0, peak_local_clauses=0,
                 total_local_clauses=0, total_local_literals=0, truth_table_cells=0,
                 peak_live_clauses=0, balanced=None, mask_payload_bits=E+1)
    live = 0

    def record(f):
        nonlocal live
        w = f.boundary.bit_count()
        count = clause_count(w, f.bit)
        stats["factors_created"] += 1
        stats["peak_width"] = max(stats["peak_width"], w)
        stats["width_sum"] += w
        stats["peak_local_clauses"] = max(stats["peak_local_clauses"], count)
        stats["total_local_clauses"] += count
        stats["total_local_literals"] += w*count
        stats["truth_table_cells"] += 1 << w
        live += count
        stats["peak_live_clauses"] = max(stats["peak_live_clauses"], live)
        if r >= 2 and stats["balanced"] is None and 3*f.vertices.bit_count() >= V:
            stats["balanced"] = cut_certificate(r, f, edges)
        if observe is not None:
            observe(f)

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for factor in factors:
        record(factor)
    stats["input_clauses"] = live
    for e in order:
        stats["visited"] += 1
        a, b = edges[e]
        i, j = find(a), find(b)
        if i == j:
            stats["skipped"] += 1
            continue
        if factors[i].vertices.bit_count() < factors[j].vertices.bit_count():
            i, j = j, i
        A, B = factors[i], factors[j]
        shared = A.boundary & B.boundary
        if not (shared >> e) & 1:
            raise ArithmeticError("contraction edge absent")
        k = shared.bit_count()
        merged = Factor(A.vertices | B.vertices, A.boundary ^ B.boundary,
                        A.bit ^ B.bit, A.free + B.free + k-1)
        live -= (clause_count(A.boundary.bit_count(), A.bit)
                 + clause_count(B.boundary.bit_count(), B.bit))
        parent[j], factors[i], factors[j] = i, merged, None
        accepted.append(e)
        stats["merges"] += 1
        stats["forgotten"] += k-1
        record(merged)
    root = factors[find(0)]
    if not (root.boundary == 0 and root.vertices.bit_count() == V and
            stats["merges"] == V-1 and stats["visited"] == E and
            root.free == stats["skipped"] == stats["forgotten"] == E-V+1 and
            stats["factors_created"] == 2*V-1 and (r == 1 or stats["balanced"])):
        raise ArithmeticError("contraction accounting failed")
    stats.update(root_bit=root.bit, free_exponent=root.free,
                 status="UNSAT" if root.bit else "SAT",
                 models=0 if root.bit else 1 << root.free, witness=None)
    if not root.bit:
        word = tree_model(edges, rhs, accepted)
        if not all(any(((word >> (abs(x)-1)) & 1) == (x > 0) for x in clause)
                   for block in input_blocks(r, rhs) for clause in block):
            raise ArithmeticError("witness failed raw CNF validation")
        stats["witness"] = hex(word)
    return stats
