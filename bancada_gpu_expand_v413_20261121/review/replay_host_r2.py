"""Independent CPU replay of the completed GPU2 paired measurement."""
import hashlib
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median, quantiles

W = Path(__file__).resolve().parents[1]
RUN = W / "host_test"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def wire(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii")


def vector(parts):
    return sha(b"[" + b",".join(parts) + b"]")


def geometry(n, clauses):
    # A variable lives across a cut iff it occurs on both sides in its component.
    scopes = [set(map(abs, c)) for c in clauses]
    neighbors = {v: {v} for v in range(1,n+1)}
    for scope in scopes:
        for v in scope:
            neighbors[v].update(scope)
    unseen = set(neighbors)
    width = domain = 0
    terms = scopes.count(set())
    while unseen:
        group = {min(unseen)}
        while True:
            expanded = set.union(*(neighbors[v] for v in group))
            if expanded == group:
                break
            group = expanded
        unseen -= group
        seq = [s for s in scopes if s & group]
        seen, live = set(), set()
        for i, s in enumerate(seq):
            seen |= s
            remaining = set().union(*seq[i+1:])
            following = seen & remaining
            width = max(width,len(following))
            domain = max(domain,len(live | s))
            terms += 1 << len(live | following)
            live = following
    return dict(width=width,domain=domain,terms=terms)


def save(path, raw):
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError(f"Existing evidence differs: {path.name}")
    else:
        with path.open("xb") as out:
            out.write(raw)


def replay():
    pins = {}
    def load(path):
        raw = path.read_bytes()
        pins[path.relative_to(W).as_posix()] = sha(raw)
        return raw
    frozen = json.loads(load(RUN/"FROZEN.json"))
    result = json.loads(load(RUN/"RESULT.json"))
    log = load(RUN/"TIMINGS.jsonl")
    cpu = json.loads(load(W/"corpus/CPU_VERIFICATION.json"))
    corpus = json.loads(load(W/"corpus/CASES.json"))["cases"]
    assert cpu["cases_sha256"] == pins["corpus/CASES.json"] and cpu["status"] == "PASS"
    assert result["status"] == "ANALYZED" and result["plan_sha256"] == pins["host_test/FROZEN.json"]
    assert result["log_sha256"] == sha(log)
    for path, expected in frozen["pins"].items():
        assert sha(Path(path).read_bytes()) == expected, path
    sys.path.insert(0, str(W/"corpus"))
    import oracle
    assert Path(oracle.__file__).resolve() == W/"corpus/oracle.py"
    formulas = frozen["formulas"]
    assert len({f["id"] for f in formulas}) == len(formulas)
    packed, ids, js, masks = [], [], [], []
    for f in formulas:
        n, clauses = f["n"], f["clauses"]
        k = oracle.count(n, clauses)
        assert k == f["K"] and 4*k == f["j"], f["id"]
        value = wire(dict(n=n,clauses=clauses))
        pairs = [[sum(1 << (x-1) for x in set(c) if x>0),sum(1 << (-x-1) for x in set(c) if x<0)] for c in clauses]
        mask_sha = sha(wire([n,pairs]))
        assert sha(value) == f["formula_sha256"] and mask_sha == f["masks_sha256"]
        assert geometry(n,clauses) == f["geometry"]
        packed.append(value); ids.append(wire(f["id"])); js.append(wire(4*k)); masks.append(mask_sha)
    lookup = {f["id"]:i for i,f in enumerate(formulas)}
    def proof(indices):
        return dict(count=len(indices), input_sha256=vector(packed[i] for i in indices),
                    ids_sha256=vector(ids[i] for i in indices), j_sha256=vector(js[i] for i in indices))
    events = iter(map(json.loads,log.splitlines()))
    start = next(events)
    assert start["kind"]=="started" and start["plan"]==result["plan_sha256"]
    for label, field in (("old","baseline_module"),("opt","candidate_module")):
        path = Path(frozen[field]["path"])
        assert frozen[field]["sha256"] == frozen["pins"][str(path)]
        dll = path.parent/"sat_cuda/frontier_fast.dll"
        assert Path(start["bindings"][label]["path"]) == dll and start["bindings"][label]["sha256"] == frozen["pins"][str(dll)]
    assert start["bindings"]["old"]["handle"] != start["bindings"]["opt"]["handle"]
    counts = Counter()
    def check(rec,p,label,chunk,stage):
        assert all(rec[k] == p[k] for k in ("count","input_sha256","j_sha256"))
        assert (rec["label"],rec["chunk"],rec["calls"]) == (label,chunk,math.ceil(p["count"]/chunk))
        assert 0 < rec["request_ms"] <= 1000*frozen["guards"]["max_call_seconds"]
        assert 0 <= rec["largest_kernel_ms"] <= frozen["guards"]["max_kernel_ms"]
        assert 0 < rec["combined_peak_bound"] <= frozen["guards"]["own_combined_bytes"]
        counts[stage] += p["count"]
    base = defaultdict(list)
    for f in [*corpus,dict(id="n0/empty",n=0,clauses=[],K=1,j=4),dict(id="n0/unsat",n=0,clauses=[[]],K=0,j=0)]:
        i = lookup[f["id"]]
        assert all(f[k] == formulas[i][k] for k in ("n","clauses","K","j"))
        base[f["n"]].append(i)
    assert set(map(int,frozen["controls"]))==set(base)
    for n, indices in sorted(base.items()):
        p=proof(indices)
        assert p == frozen["controls"][str(n)]
        for label in ("old","opt"):
            ev=next(events)
            assert (ev["kind"],ev["n"],ev["label"]) == ("control",n,label)
            check(ev["result"],p,label,64,"controls")
    criteria = dict(pairs=20,min_median_gain=.10,min_ci95_gain=.10,min_positive_pairs=19,p95_ratio_max=1.05)
    assert result["criterion"] == frozen["criterion"] == criteria and frozen["resamples"] == 10000
    cells=[]
    for c in frozen["configs"]:
        key=c["key"]; n=c["n"]; batch=c["batch"]; old=c["contrast"]=="implementation"
        assert old or c["contrast"]=="aggregation"
        assert len(c["pairs"])==20 and Counter(p["order"] for p in c["pairs"])=={"AB":10,"BA":10}
        times=[[],[]]; sample=set(); distinct=[]; kernel=[[],[]]
        for i in range(-1,20):
            pair=c["pairs"][max(i,0)]; seq=pair["case_indices"]; p=proof(seq)
            assert all(0<=j<len(formulas) and formulas[j]["n"]==n for j in seq)
            assert len(seq)==batch and all(pair[k]==v for k,v in p.items())
            unique=dict(wire=len({packed[j] for j in seq}),masks=len({masks[j] for j in seq}))
            assert pair["unique_counts"]==unique
            ev=next(events);order=pair["order"] if i>=0 else "BA"
            assert (ev["kind"],ev["key"],ev["index"],ev["order"],"".join(ev["arms"]))==(("pair" if i>=0 else "warmup"),key,i,order,order)
            for arm,label,chunk,j in (("A","old" if old else "opt",batch if old else 64,0),("B","opt",batch,1)):
                rec=ev["arms"][arm]
                check(rec,p,label,chunk,"paired" if i>=0 else "warmups")
                if i>=0:
                    times[j].append(rec["request_ms"]);kernel[j].append(rec["kernel_ms"])
            if i>=0:
                sample.update(seq);distinct.append(unique)
        published=result["configs"][key]
        for metric in ("masks","wire"):
            values=[u[metric] for u in distinct]
            d=dict(min_unique=min(values),max_unique=max(values),min_unique_ratio=min(values)/batch,max_unique_ratio=max(values)/batch)
            assert d==c["distinctness"][metric]==published["distinctness"][metric]
        a,b=times
        gains=[1-y/x for x,y in zip(a,b)]
        rng=random.Random(int(sha(wire([frozen["seed"],"bootstrap",key]))[:16],16))
        boots=[]
        for _ in range(10000):
            draw=sorted(gains[int(20*rng.random())] for _ in range(20))
            boots.append((draw[9]+draw[10])/2)
        cuts=quantiles(boots,n=1000,method="inclusive")
        ci=[cuts[24],cuts[974]]
        p95=[quantiles(t,n=20,method="inclusive")[-1] for t in times]
        pos=sum(y<x for x,y in zip(a,b))
        med=median(gains)
        fail=[k for k,ok in zip(("mediana","IC95_inferior","positivos","p95"),(med>=.1,ci[0]>=.1,pos>=19,p95[1]<=1.05*p95[0])) if not ok]
        verdict="IDENTITY_CONTROL" if not old and batch==64 else "NO_ROBUST_GAIN" if fail else "GAIN"
        assert verdict==published["status"] and pos==published["positive_pairs"] and published["timed_outputs"]==40*batch
        assert (n,batch,c["contrast"],c["stratum"])==tuple(published[k] for k in ("n","batch","contrast","stratum"))
        for x,y in zip([med,*ci,*p95,median(a),median(b)],[published["gain"],*published["ci95"],*published["p95_ms"],*published["median_ms"]],strict=True):
            assert math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-12)
        observations=[formulas[j] for j in sample]
        envelope=dict(min_clauses=min(len(x["clauses"]) for x in observations),max_clauses=max(len(x["clauses"]) for x in observations))
        for field in ("domain","width","terms"):
            envelope["max_"+field]=max(x["geometry"][field] for x in observations)
        cells.append(dict(key=key,n=n,batch=batch,contrast=c["contrast"],stratum=c["stratum"],status=verdict,gain=med,ci95=ci,
                          positive_pairs=pos,p95_ms=p95,median_ms=[median(a),median(b)],median_kernel_ms=list(map(median,kernel)),
                          distinctness=c["distinctness"],envelope=envelope,paired_positions=40*batch,failed_thresholds=fail))
    assert next(events)["kind"]=="finished" and next(events,None) is None
    assert len(cells)==len(result["configs"])==len({x["key"] for x in cells})
    return dict(status="REPRODUZIDO_EM_CPU",source_sha256=pins,reader=frozen["candidate_module"],verified_frozen_pins=len(frozen["pins"]),
                formula_ids_recounted=len(formulas),criteria=criteria,positions=dict(counts),total_positions=sum(counts.values()),
                method="DPLL por fórmula. Conferência do vetor de fórmulas e j por posição e por braço. Bootstrap pareado de 10.000 amostras com a semente congelada por célula.",
                cells=sorted(cells,key=lambda r:(r["n"],r["contrast"],r["stratum"],r["batch"])))


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Assertions required")
    out=replay()
    target=W/"review/STATISTICAL_REPLAY_R2.json"
    save(target,(json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode())
    d={(r["contrast"],r["stratum"],r["n"],r["batch"]):r for r in out["cells"]}
    def summary(c):
        return f"{100*c['gain']:.1f} [{100*c['ci95'][0]:.1f}, {100*c['ci95'][1]:.1f}] · {c['positive_pairs']}/20".replace(".",",")
    table=["# GPU2 · agregação contra C64","","Ganho mediano em %, IC95% bootstrap e pares positivos. Cada requisição usa o mesmo leitor otimizado nos dois braços. Os seis tamanhos de n tiveram controle de identidade em 64. Nenhuma agregação de 128 ou 256 passou.","","| n | Lote 512 · corpus | Lote 1024 · corpus | Lote 1024 · todas distintas |","|---:|---|---|---|"]
    for n in (24,25,26,28,30,31):
        unique=d.get(("aggregation","unique",n,1024))
        table.append("| "+str(n)+" | "+" | ".join(summary(d["aggregation","corpus",n,m]) for m in (512,1024))+" | "+(summary(unique) if unique else "Sem ensaio")+" |")
    table.extend(["","Os 12 ganhos de agregação ocorreram nos lotes repetidos. Os dois controles de 1.024 fórmulas distintas ficaram abaixo do critério. Em implementação, 31 de 32 células passaram. Essa comparação mede o efeito do leitor no mesmo lote.","",f"Posições verificadas por hashes ordenados contra o oráculo CPU: {out['positions']}. Total de {out['total_positions']} posições e {out['formula_ids_recounted']} IDs. Tempos internos do harness, com entrada decodificada e caminho aquecido."])
    save(W/"review/TABELA_R2.md",("\n".join(table)+"\n").encode())
    print(out["positions"],out["total_positions"],len(out["cells"]))

