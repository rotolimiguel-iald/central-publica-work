"""Build/verify the CPU corpus. Runner API: build_batch(n, size) -> list of case dicts."""
from collections import Counter, defaultdict
from functools import lru_cache
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import random
import tempfile

if __package__:
    from .oracle import brute, components, count
else:
    from oracle import brute, components, count

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parents[1] / "rtx5090_lotes_v413_20261121" / "corpus"
SIZES = (24, 25, 26, 28, 30, 31)
SEED = 413509031
SMALL_COUNT = 160


def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sub_seed(label):
    return int.from_bytes(hashlib.sha256(f"{SEED}:{label}".encode()).digest()[:8], "big")


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def shape(n, cs):
    scopes = [{abs(x) for x in c} for c in cs]
    last = {v: i for i, vs in enumerate(scopes) for v in vs}
    live = set()
    width = domain = 0
    for i, vs in enumerate(scopes):
        live.update(vs)
        domain = max(domain, len(live))
        live.difference_update(v for v in vs if last[v] == i)
        width = max(width, len(live))
    sizes = sorted((len(vs) for vs, _ in components(cs)), reverse=True)
    return dict(m=len(cs), literals=sum(map(len, cs)), support=len(last), free=n-len(last),
                component_sizes=sizes, connected=len(sizes)==1 and len(last)==n,
                max_clause_size=max(map(len, cs), default=0), frontier_width=width, domain_width=domain)


def parents():
    pins, table = {}, {}
    for filename, ref in (("corpus.json","CPU_REFERENCE.json"),
                          ("frontier_controls.json","FRONTIER_CONTROLS_REFERENCE.json")):
        raw, ref_raw = (PREVIOUS/filename).read_bytes(), (PREVIOUS/ref).read_bytes()
        receipt = json.loads(ref_raw)
        pins[filename], pins[ref] = sha(raw), sha(ref_raw)
        require(receipt["corpus_sha256"] == pins[filename], filename)
        for row in json.loads(raw):
            ident = row["id"]
            k = receipt["cases"][ident]["K"]
            require(count(row["n"], row["clauses"]) == k, "prior CPU mismatch " + ident)
            refs = [r for r in row["source"]["references"] if r.get("commit") and r.get("sha256")]
            table[ident] = (row, k, dict(case_id=ident, corpus=filename, sha256=pins[filename],
                                         kernel_references=refs))
    return pins, table


CHAIN = "frontier_chain_24"
PAIR = "disjoint_pairs_24"
EQ = "RelacaoEmFase.equalityCNF"
NE = "RelacaoEmFase.inequalityCNF"
UNIT = "ACurvaEAEstado.prefixoPos"


def structured(n, table, add):
    edges = [[-i,i+1] for i in range(1,n)]
    independent = [[-i,-i-1] for i in range(1,n)]
    k, a, b = n//2, n//4, 3*n//4
    def path(name, family, clauses, expected, refs, law):
        add(n, name, family, clauses, expected, refs, law, timed=True)
    path("monotone","implication",edges,n+1,[CHAIN],"n+1 thresholds along a directed path")
    path("monotone_pin","implication",edges[:k-1]+[[k]]+edges[k-1:],k,[CHAIN,UNIT],"first true index at most k")
    path("monotone_interval","implication",edges[:a-1]+[[-a]]+edges[a-1:b-1]+[[b]]+edges[b-1:],
         b-a,[CHAIN,UNIT],"first true index in (a,b]")
    path("monotone_conflict","implication",[[1]]+edges+[[-n]],0,[CHAIN,UNIT],"true propagates to forbidden last vertex")
    path("monotone_cycle","implication",edges+[[-n,1]],2,[CHAIN],"directed cycle is constant")
    path("independent_path","independent_set",independent,fib(n+2),[PAIR],"complement both literals of each overlapping OR edge; path independent sets F(n+2)")
    path("independent_cycle","independent_set",independent+[[-n,-1]],fib(n-1)+fib(n+1),[PAIR],
         "cycle independent sets F(n-1)+F(n+1)")
    path("independent_pin","independent_set",independent[:k-1]+[[k]]+independent[k-1:],
         fib(k)*fib(n-k+1),[PAIR,UNIT],"occupied internal vertex k forces both neighbors false")
    links = []
    inversions = 0
    for i in range(1,n):
        flip = i % 3 == 0
        inversions += flip
        endpoint = -i-1 if flip else i+1
        links.extend([[-i,endpoint],[i,-endpoint]])
    path("signed_equivalences","signed_chain",links,2,[EQ,NE],"one root bit determines the signed path")
    impossible = n if inversions % 2 else -n
    path("inconsistent_cycle","signed_chain",links+[[1],[impossible]],0,[EQ,NE,UNIT],
         "root fixed true and terminal bit forced opposite to propagated value")

    m = n//2
    for ors in sorted({0,1,m//3,m//2,2*m//3,m-1,m}):
        clauses = []
        for i in range(m):
            x, y = 2*i+1, 2*i+2
            clauses.extend([[x,y]] if i < ors else [[-x,y],[x,-y]])
        if n % 2:
            clauses.append([-n])
        path(f"or_eq_{ors:02}","independent_pairs",clauses,3**ors * 2**(m-ors),[PAIR,EQ,UNIT],
             f"{ors} OR pairs with three models, {m-ors} equality pairs with two; odd tail fixed")

    for ident in ("Trinity.sete","Trinity.cadeia","Trinity.oEmpurrao",
                  "FronteiraDeTresLiterais.exampleFormula","LeituraCertificada.mixedExample"):
        motif, multiplicity, _ = table[ident]
        width = motif["n"]
        q, rem = divmod(n,width)
        cs = [[(1 if x > 0 else -1)*(abs(x)+i*width) for x in clause]
              for i in range(q) for clause in motif["clauses"]]
        # Introduce units immediately after the last block so all declared bits are active.
        cs.extend([[j] for j in range(n-rem+1,n+1)])
        path("copies_"+ident,"kernel_blocks",cs,multiplicity**q,[ident,UNIT],
             f"{q} disjoint copies, {multiplicity} models per copy; {rem} fixed tail bits")


def controls(n, add):
    def control(name, cs, k, ref, law):
        add(n,name,"boundary_control",cs,k,[ref],law,timed=False,origin="DERIVED_CONTROL")
    control("empty_formula",[],1<<n,UNIT,"empty conjunction; every declared bit is free")
    control("empty_clause",[[]],0,UNIT,"empty disjunction is false")
    control("taut_high",[[n,-n]],1<<n,UNIT,"highest literal in both polarities; every assignment satisfies")
    control("contradict_high",[[n],[-n]],0,"ACurvaEAEstado.continuacaoNeg","translated contradictory units")
    for sign in (-1,1):
        control("high_unit_"+str(sign),[[sign*n]],1<<(n-1),UNIT,"one fixed high bit, n-1 free bits")
    control("high_low_equality",[[-1,n],[1,-n]],1<<(n-1),EQ,"two equal bits and n-2 free bits")
    control("duplicate_high",[[n,n],[n,n]],1<<(n-1),"ACurvaEAEstado.continuacaoPos","one fixed bit with duplicates")
    for width in (6,10,12):
        clause = list(range(n-width+1,n+1))
        control(f"wide_{width}",[clause,clause],(1<<n)-(1<<(n-width)),"frontier_wall_20",
                "repeated positive wide clause excludes one local assignment; other bits free")


def random_blocks(n, width, add):
    rng = random.Random(sub_seed(f"random-components/{n}/{width}"))
    size, cs, factors = 0, [], []
    while size < n:
        vs = list(range(size+1,min(size+width,n)+1))
        planted = {v:rng.choice((-1,1))*v for v in vs}
        local = [[planted[a],-planted[b]] for a,b in zip(vs,vs[1:])]
        for _ in range(2*len(vs)):
            sample = rng.sample(vs, min(3,len(vs)))
            clause = [rng.choice((-1,1))*v for v in sample]
            if not any(planted[abs(x)] == x for x in clause):
                clause[0] *= -1
            local.append(clause)
        rng.shuffle(local)
        factors.append(brute(vs,local))
        cs.extend(local)
        size += len(vs)
    add(n,f"random_blocks_{width}","random_components",cs,math.prod(factors),[CHAIN],
        "Product of exhaustive truth tables for generator-defined disjoint blocks",
        timed=False,origin="SYNTHETIC_SEEDED",extra={"block_width":width,"truth_table_factors":factors,
                                                     "subseed":sub_seed(f"random-components/{n}/{width}")})


def small_random(add):
    rng = random.Random(sub_seed("small"))
    seen = set()
    for i in range(SMALL_COUNT):
        n = 1+i%10
        while True:
            cs = [[rng.choice((-1,1))*v for v in rng.choices(range(1,n+1),k=rng.randint(1,4))]
                  for _ in range(rng.randint(2,2*n+5))]
            if i % 17 == 0:
                cs.insert(rng.randrange(len(cs)+1),[])
            fingerprint = sha(encoded([n,cs]))
            if fingerprint not in seen:
                seen.add(fingerprint)
                break
        add(n,f"small_{i:03}","small_random",cs,brute(range(1,n+1),cs),[],
            "Exhaustive truth table over every declared assignment",timed=False,origin="SYNTHETIC_SEEDED",
            extra={"stream_seed":sub_seed("small"),"stream_index":i})


def generate():
    parent_pins, table = parents()
    cases = []
    scripts = {name:sha((HERE/name).read_bytes()) for name in ("build.py","oracle.py")}
    def add(n,name,family,cs,expected,ref_ids,law,*,timed,origin="DERIVED_EVALUATION_INSTANCE",extra=None):
        ident = f"n{n:02}/{name}"
        result = count(n,cs)
        require(result == expected, f"{ident}: DPLL {result} vs independent {expected}")
        formula = {"n":n,"clauses":cs}
        provenance = {"recipe":name,"seed":SEED,"construction":law,"parents":[table[k][2] for k in ref_ids],
                      "generator_sha256":scripts["build.py"],**(extra or {})}
        cases.append(dict(id=ident,**formula,K=result,j=4*result,timed=timed,family=family,origin=origin,
                          source=provenance,provenance_sha256=sha(encoded(provenance)),
                          formula_sha256=sha(encoded(formula)),shape=shape(n,cs)))
    for n in SIZES:
        structured(n,table,add)
        controls(n,add)
        for width in (6,8,10):
            random_blocks(n,width,add)
    small_random(add)
    require(len({r["id"] for r in cases}) == len(cases),"duplicate id")
    coverage = {}
    for n in SIZES:
        subset = [r for r in cases if r["n"] == n]
        timed = [r for r in subset if r["timed"]]
        unique = len({r["formula_sha256"] for r in timed})
        distinct_counts = len({r["K"] for r in timed})
        maximum_domain = max(r["shape"]["domain_width"] for r in timed)
        require(unique == len(timed) and distinct_counts >= 16 and maximum_domain <= 3, f"timed diversity/width n={n}: K={distinct_counts} width={maximum_domain}")
        require(all(r["shape"]["free"] == 0 for r in timed), "free bit in timed pool")
        coverage[str(n)] = dict(cases=len(subset), timed=len(timed),distinct_timed_formulas=unique,
                                distinct_timed_counts=distinct_counts,max_timed_domain=maximum_domain,
                                timed_connected=sum(r["shape"]["connected"] for r in timed),
                                controls=len(subset)-len(timed),sat_timed=sum(r["K"]>0 for r in timed),
                                unsat_timed=sum(r["K"]==0 for r in timed))
    return {"schema":"iald.expand-v413.cpu-corpus/1","seed":SEED,"cases":cases,"coverage":coverage,
            "provenance":{"scripts":scripts,"prior_artifacts_sha256":parent_pins,"prior_case_counts_rechecked":len(table),
                          "prior_directory":"../../rtx5090_lotes_v413_20261121/corpus"},
            "validation":{"primary":"Integer DPLL with unit propagation, independent component products and free-bit factors.",
                          "references":"Analytic path/cycle and motif products; bounded random components separately enumerated on raw clauses.",
                          "small_random_exhaustive":SMALL_COUNT,"small_random_n":[1,10],
                          "random_component_max_variables":10,"j":"4*K, arbitrary precision integer"},
            "design":{"batch":"build_batch(n,size) returns full case records. Strip to n,clauses for runtime. Fixed per-n stratified permutation; repeat the entire cycle after exhaustion. A larger batch extends the same prefix.",
                      "shape":"frontier_width is maximum live bits after each clause; domain_width is maximum live-before union current clause, original order. Connected/support describe raw clause incidence.",
                      "distinctness":"Wire hash distinguishes ordered clauses. Distinct integer K values prove a lower bound on semantically different timed formulas. Repetitions count only as evaluations.",
                      "origin":"All new rows are evaluation instances or synthetic controls. Kernel references trace source motifs; no production Bancada CNFs are claimed.",
                      "comparison":"Same ordered payload for each arm. Counterbalance arm order; separate warmup, packing/transfer, device time and end-to-end time. Report distinct IDs, repeats, refusals and resource limits.",
                      "interpretation":"Performance on these selected low-width families cannot establish gain for unrestricted CNFs. n, clause count, geometry, cache reuse and batch size can all affect time. Fixed-order measurements alone do not identify an algorithm effect.",
                      "untimed":"Wide deterministic clauses, random components and trivial or free-bit controls are correctness strata. Positive high bit is literal 31 (mask bit 30). The empty n31 formula needs K=2^31 and j=2^33."}}


@lru_cache(maxsize=len(SIZES))
def _cycle(n):
    data = json.loads((HERE/"CASES.json").read_bytes())
    buckets = defaultdict(list)
    for r in data["cases"]:
        if r["n"] == n and r["timed"]:
            buckets[r["family"]].append(r)
    rng = random.Random(sub_seed(f"batch/{n}"))
    names = sorted(buckets)
    rng.shuffle(names)
    for name in names:
        rng.shuffle(buckets[name])
    result = []
    while any(buckets.values()):
        for name in names:
            if buckets[name]:
                result.append(buckets[name].pop())
    require(len(result) == data["coverage"][str(n)]["distinct_timed_formulas"], "cycle coverage")
    return result


def build_batch(n,size):
    if type(n) is not int or n not in SIZES or type(size) is not int or size < 1:
        raise ValueError("supported n and positive integer batch size required")
    cycle = _cycle(n)
    return [copy.deepcopy(cycle[i % len(cycle)]) for i in range(size)]


def main():
    data = generate()
    raw = (json.dumps(data,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n").encode()
    path = HERE/"CASES.json"
    if path.exists():
        require(path.read_bytes() == raw,"existing corpus differs; preserve the original")
    else:
        with tempfile.NamedTemporaryFile(dir=HERE,delete=False) as f:
            tmp = Path(f.name)
            f.write(raw)
        try:
            require(tmp.read_bytes()==raw,"temporary corpus mismatch")
            os.link(tmp,path)
        finally:
            tmp.unlink(missing_ok=True)
    print(json.dumps({"sha256":sha(raw),"count":len(data["cases"]),"coverage":data["coverage"]}))


if __name__ == "__main__":
    main()
