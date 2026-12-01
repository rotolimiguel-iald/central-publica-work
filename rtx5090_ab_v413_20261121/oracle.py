"""Sequential CPU reference for the v413 dyadic reader. Run with --build or --verify.

Runner API: beta() -> float, clock(n) -> int, check(case_id, j) -> bool.
check accepts integer-index numerators, rejects bool, raises KeyError for unknown IDs,
and raises on missing or inconsistent reference files. Import performs no I/O.
"""

import argparse
from decimal import Context, Decimal as D, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN
from functools import cache
import hashlib
from itertools import product
import json
import math
from operator import index
from pathlib import Path
import random
import re
import subprocess
from tempfile import NamedTemporaryFile


ROOT = Path(__file__).resolve().parent
CORPUS = ROOT / "corpus.json"
REFERENCE = ROOT / "CPU_REFERENCE.json"
SEED = 41320261121
ALPHA_TEXT = "7.2973525693e-3"
ALPHA_FINE_CODATA_2018 = float(ALPHA_TEXT)


def beta():
    return ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)


BETA_TGL = beta()


def clock(n):
    if type(n) is not int or n < 0:
        raise ValueError("n must be a natural number")
    return (math.floor(math.log(2) / beta()) + 1) * (n + 2)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def all_signs(variables):
    return [[v * sign for v, sign in zip(variables, signs)]
            for signs in product((1, -1), repeat=len(variables))]


def paired_cases(family, n, family_index, size_index):
    rng = random.Random(f"{SEED}/{family}/{n}")
    variables = list(range(1, n + 1))
    rng.shuffle(variables)
    if family == "horn":
        x, y, z = variables[:3]
        core = [[x], [-x, y], [-y]]
        changed = 1
        replacement = [-z, y]
    else:
        width = int(family[0])
        core = all_signs(variables[:width])
        changed = rng.randrange(len(core))
        replacement = core[changed].copy()
        replacement[0] = variables[width] * (1 if replacement[0] > 0 else -1)

    # One core clause per equal-length stratum. Cycle the changed stratum through
    # the front, middle and end over the three sizes, independently of any timing.
    count = 3 * n
    size = len(core)
    group = (family_index + size_index) % 3
    special_slot = (size - 1) * group // 2
    order = [i for i in range(size) if i != changed]
    rng.shuffle(order)
    order.insert(special_slot, changed)
    positions = [rng.randrange(i * count // size, (i + 1) * count // size)
                 for i in range(size)]
    unsat = [None] * count
    for position, clause_index in zip(positions, order):
        unsat[position] = core[clause_index]
    sat = unsat.copy()
    difference = positions[special_slot]
    sat[difference] = replacement

    witness = {v: rng.choice((True, False)) for v in variables}
    # Choose the values that falsify the original distinguished clause. The fresh
    # variable satisfies its replacement. For Horn the source must be true.
    for lit in core[changed]:
        witness[abs(lit)] = lit < 0
    witness[abs(replacement[0])] = replacement[0] > 0

    def satisfied(clause):
        return any(witness[abs(lit)] == (lit > 0) for lit in clause)

    require(all(satisfied(c) for c in sat if c is not None), "bad SAT core")
    used = {tuple(sorted(c)) for c in core + [replacement]}
    unseen = set(variables) - {abs(lit) for clause in core for lit in clause}
    for i, clause in enumerate(unsat):
        if clause is not None:
            continue
        width = 3 if family == "horn" else int(family[0])
        while True:
            vs = rng.sample(variables, width)
            if unseen and unseen.isdisjoint(vs):
                continue
            if family == "horn":
                candidate = [vs[0], -vs[1], -vs[2]]
            else:
                candidate = [v * rng.choice((-1, 1)) for v in vs]
            key = tuple(sorted(candidate))
            if key not in used and satisfied(candidate):
                break
        rng.shuffle(candidate)
        used.add(key)
        unseen.difference_update(vs)
        sat[i] = unsat[i] = candidate
    require(not unseen, "variable coverage")
    pair = [dict(id=f"{family}_{n}_{label}", family=family, n=n, timed=True,
                 clauses=clauses) for label, clauses in (("sat", sat), ("unsat", unsat))]
    design = dict(family=family, n=n, core_positions_1based=[p + 1 for p in positions],
                  changed_position_1based=difference + 1, rotated_group=group)
    return pair, design


def make_corpus():
    cases, pairs = [], []
    for fi, family in enumerate(("horn", "2cnf", "3cnf")):
        for si, n in enumerate((12, 16, 20)):
            pair, design = paired_cases(family, n, fi, si)
            cases.extend(pair)
            pairs.append(design)
    random.Random(SEED).shuffle(cases)
    for name, n, clauses in (("empty_formula", 3, []), ("empty_clause", 3, [[]]),
                             ("fixed_units", 4, [[1], [-2], [3], [-4]]),
                             ("oito", 3, all_signs([1, 2, 3]))):
        cases.append(dict(id=name, family="control", n=n, timed=False, clauses=clauses))
    return cases, pairs


def bitmap_histogram(n, clauses):
    """One integer bit per assignment. Binary addition counts false clauses in parallel lanes."""
    total = 1 << n
    full = (1 << total) - 1
    true_masks = []
    for v in range(n):
        run = 1 << v
        true_masks.append((full // ((1 << run) + 1)) << run)
    planes = []
    first_false = []
    alive = full
    for clause in clauses:
        false = full
        for lit in clause:
            mask = true_masks[abs(lit) - 1]
            false &= full ^ mask if lit > 0 else mask
        first_false.append((alive & false).bit_count())
        alive &= full ^ false
        carry = false
        for i, bits in enumerate(planes):
            planes[i] = bits ^ carry
            carry &= bits
        if carry:
            planes.append(carry)
    hist = []
    for cost in range(len(clauses) + 1):
        matches = full if cost < (1 << len(planes)) else 0
        for i, plane in enumerate(planes):
            matches &= plane if cost & (1 << i) else full ^ plane
        hist.append(matches.bit_count())
    require(hist[0] == alive.bit_count(), "prefix survival mismatch")
    return hist, first_false


def gray_histogram(n, clauses):
    """Scalar enumeration in reflected Gray order. Update only occurrences of the flipped bit."""
    incidence = [[] for _ in range(n)]
    counts = []
    for i, clause in enumerate(clauses):
        counts.append(sum(lit < 0 for lit in clause))
        for lit in clause:
            incidence[abs(lit) - 1].append((i, 1 if lit > 0 else -1))
    cost = counts.count(0)
    hist = [0] * (len(clauses) + 1)
    hist[cost] = 1
    direction = [1] * n
    for step in range(1, 1 << n):
        bit = (step & -step).bit_length() - 1
        change = direction[bit]
        direction[bit] = -change
        for i, sign in incidence[bit]:
            old = counts[i]
            new = old + change * sign
            counts[i] = new
            cost += (new == 0) - (old == 0)
        hist[cost] += 1
    return hist


def int_power(base, exponent, ctx):
    result = D(1)
    while exponent:
        if exponent & 1:
            result = ctx.multiply(result, base)
        exponent >>= 1
        if exponent:
            base = ctx.multiply(base, base)
    return result


def clock_bounds(precision):
    near = Context(prec=precision, rounding=ROUND_HALF_EVEN)
    down = Context(prec=precision, rounding=ROUND_FLOOR)
    up = Context(prec=precision, rounding=ROUND_CEILING)
    # Decimal.exp and .ln are correctly rounded to nearest. Open outward by one ulp.
    root_e = near.exp(D("0.5"))
    ln2 = near.ln(D(2))
    alpha = D(ALPHA_TEXT)
    blo = down.multiply(alpha, near.next_minus(root_e))
    bhi = up.multiply(alpha, near.next_plus(root_e))
    blo = min(blo, D.from_float(beta()))
    bhi = max(bhi, D.from_float(beta()))
    rlo = down.divide(near.next_minus(ln2), bhi)
    rhi = up.divide(near.next_plus(ln2), blo)
    m = int(rlo) + 1
    require(m - 1 <= rlo <= rhi < m and clock(0) == 2 * m, "uncertified clock")
    fp_base = D.from_float(1.0 - beta())
    base_lo = min(fp_base, down.subtract(D(1), bhi))
    base_hi = max(fp_base, up.subtract(D(1), blo))
    require(0 < base_lo <= base_hi < 1, "invalid beta")
    return down, up, base_lo, base_hi, dict(
        beta_bounds=list(map(str, (blo, bhi))), log2_over_beta_bounds=list(map(str, (rlo, rhi))),
        base_bounds=list(map(str, (base_lo, base_hi))), m=m)


def weighted_certificate(n, hist, precision):
    down, up, base_lo, base_hi, info = clock_bounds(precision)
    k = clock(n)
    require(k == info["m"] * (n + 2), "clock disagreement")
    def bound(base, ctx):
        # Horner with nonnegative coefficients and directed elementary operations.
        weight = int_power(base, k, ctx)
        value = D(0)
        for count in reversed(hist):
            value = ctx.add(D(count), ctx.multiply(weight, value))
        return value
    lo, hi = bound(base_lo, down), bound(base_hi, up)
    K = hist[0]
    a, b = down.multiply(lo, D(4)), up.multiply(hi, D(4))
    require(4*K <= a <= b < 4*K+1, "counter theorem bound unresolved")
    rounded = [int(x.to_integral_value(rounding=ROUND_HALF_EVEN)) for x in (a, b)]
    if rounded[0] != rounded[1]:
        raise ArithmeticError("nearest integer unresolved")
    scale = D(1 << n)
    ylo, yhi = down.divide(lo, scale), up.divide(hi, scale)
    row = dict(n=n, K=K, k=k, histogram=hist, precision=precision,
               W_bounds=[str(lo), str(hi)], four_W_bounds=[str(a), str(b)],
               Y_bounds=[str(ylo), str(yhi)], Y_interval_width_upper=str(up.subtract(yhi, ylo)),
               tolerance=str(up.divide(D(1), D(4 << n))), j_A=rounded[0], j_B=4*K)
    # Includes every possible candidate that passes the integer count decoder.
    for j in range(max(0, 4*K-1), 4*K+3):
        evaluate(row, j)
    return row


def evaluate(row, j):
    if isinstance(j, bool):
        return False
    try:
        j = index(j)
    except TypeError:
        return False
    n, K = row["n"], row["K"]
    if not (0 <= j < 1 << (n + 3) and (j + 1) // 4 == K and (j >= 2) == (K > 0)):
        return False
    lo, hi = map(D, row["four_W_bounds"])
    if j - 1 <= lo and hi <= j + 1:
        return True
    if j + 1 < lo or hi < j - 1:
        return False
    # A positive-cost assignment gives strictly positive weight for 0 < beta < 1.
    if j + 1 == 4*K and K < 1 << n:
        return False
    raise ArithmeticError("interval straddles dyadic acceptance boundary")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def provenance():
    sibling = ROOT.parent / "iald_v413_20261121"
    identity = json.loads((sibling / "FINAL_DELIVERY.json").read_bytes())["identity"]
    require(identity["release"] == "v413", "unexpected public release")
    repo = Path("C:/IALD/Artigo/the_boundary")
    cmd = ["git", "-c", f"safe.directory={repo.as_posix()}", "-C", str(repo)]
    commit = identity["commit"]
    paths = subprocess.check_output(cmd + ["ls-tree", "-rz", "--name-only", commit]).decode().split("\0")
    prefix = "Um (absoluto) — Grande Atrator/"
    lean = ("SondaContagem", "EntregaBeta", "RelogioBeta", "LeituraBeta", "Trinity",
            "AIdentidadePreservada", "PonteCookLevin")
    pins = {}
    for name in ["um.py"] + [f"Lean/tgl_kernel/TGLExt/{s}.lean" for s in lean]:
        path = prefix + name
        require(path in paths, path)
        blob = subprocess.check_output(cmd + ["cat-file", "blob", f"{commit}:{path}"])
        pins[path] = digest(blob)
        if name == "um.py":
            # Published bytes (Git LF and exported CRLF can have different hashes).
            source = blob.decode("utf-8-sig").splitlines()
            require(f"ALPHA_FINE_CODATA_2018 = {ALPHA_TEXT}" in source and
                    "ONE = 1.0" in source and
                    "BETA_TGL = ALPHA_FINE_CODATA_2018 * ONE * math.sqrt(math.e)" in source,
                    "public operational beta mismatch")
        if name.endswith("RelogioBeta.lean"):
            require("def clock (m n : ℕ) : ℕ := m * (n + 2)" in blob.decode(), "Lean clock")
        if name.endswith("Trinity.lean"):
            eight = blob.decode().split("def oito : CNF 3 :=", 1)[1].split("/--", 1)[0]
            lits = [int(i) + 1 if b == "true" else -(int(i) + 1)
                    for i, b in re.findall(r"⟨(\d+), (true|false)⟩", eight)]
            require(lits == sum(all_signs([1, 2, 3]), []), "Trinity.oito sign/order")
    return dict(commit=commit, git_blob_content_sha256=pins,
                roteiro_sha256=digest((sibling / "ROTEIRO_GPU.md").read_bytes()),
                codata_table="https://physics.nist.gov/cuu/Constants/ArchiveASCII/allascii_2018.txt",
                alpha_central=ALPHA_TEXT, alpha_standard_uncertainty="1.1e-12")


def build():
    cases, pairs = make_corpus()
    controls = {"empty_formula": [8], "empty_clause": [0, 8],
                "fixed_units": [1, 4, 6, 4, 1], "oito": [0, 8] + [0]*7}
    rows = {}
    for case in cases:
        name, n, clauses = case["id"], case["n"], case["clauses"]
        for clause in clauses:
            require(all(type(x) is int and 1 <= abs(x) <= n for x in clause)
                    and len({abs(x) for x in clause}) == len(clause), name)
        hist, first = bitmap_histogram(n, clauses)
        independent = gray_histogram(n, clauses)
        require(hist == independent and sum(hist) == 1 << n, f"{name}: histogram")
        require(sum(i * h for i, h in enumerate(hist)) ==
                sum(1 << (n - len(c)) for c in clauses), f"{name}: first moment")
        if case["timed"]:
            require((hist[0] > 0) == name.endswith("_sat"), f"{name}: label")
        else:
            require(hist == controls[name], f"{name}: control")
        for precision in (80, 160, 320):
            try:
                row = weighted_certificate(n, hist, precision)
                break
            except ArithmeticError:
                if precision == 320:
                    raise
        row["first_false_by_position"] = first
        require(sum(first) + hist[0] == 1 << n, f"{name}: first false")
        row["gray_histogram_sha256"] = digest(encoded(independent))
        row["accepted_near_count"] = [j for j in range(max(0, 4*hist[0]-1), 4*hist[0]+3)
                                      if evaluate(row, j)]
        for key in ("j_A", "j_B"):
            j = row[key]
            require(evaluate(row, j) and not evaluate(row, j+4), f"{name}: {key} mutation")
        rows[name] = row
    corpus_bytes = encoded(cases)
    ref = dict(schema="iald-cpu-oracle/v1", seed=SEED, sources=provenance(),
               oracle_sha256=digest(Path(__file__).read_bytes()), corpus_sha256=digest(corpus_bytes),
               beta_fp64=beta(), beta_fp64_hex=beta().hex(), clock_certificate=clock_bounds(80)[-1],
               interval_method="80+ significant decimal digits; outward exp(1/2), ln(2), directed integer powers and Horner. Base hull includes exact central CODATA and operational FP64 subtraction. Tests returned j directly.",
               pair_design=pairs, timed=18, controls=4, histograms_agree=len(rows),
               mutation_plus4_rejected=len(rows), cases=rows)
    require(len(rows) == len(cases) == 22 and sum(c["timed"] for c in cases) == 18, "case coverage")
    return corpus_bytes, encoded(ref)


@cache
def _rows():
    reference = json.loads(REFERENCE.read_bytes())
    require(reference["schema"] == "iald-cpu-oracle/v1" and
            reference["corpus_sha256"] == digest(CORPUS.read_bytes()) and
            reference["oracle_sha256"] == digest(Path(__file__).read_bytes()), "reference pin mismatch")
    return reference["cases"]


def check(case_id, j):
    return evaluate(_rows()[case_id], j)


def publish(path, data):
    if path.exists():
        require(path.read_bytes() == data, f"existing artifact differs: {path.name}")
        return
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        stream.write(data)
    try:
        temp.rename(path)  # Windows rename refuses to replace an existing frozen path.
    finally:
        temp.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--build", action="store_true")
    mode.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    corpus_bytes, ref_bytes = build()
    for path, data in ((CORPUS, corpus_bytes), (REFERENCE, ref_bytes)):
        if args.build:
            publish(path, data)
        require(path.read_bytes() == data, f"reproduction mismatch: {path.name}")
        print(path.name, digest(data))
    for name, row in _rows().items():
        require(check(name, row["j_B"]) and not check(name, row["j_B"]+4), name)
    print("22 cases verified, including all four controls and 22 rejected +4 mutations")
