"""Controlled batching experiment using source-linked v413 formula instances."""
import ctypes as c
import hashlib
import json
import math
from pathlib import Path
import random
import sys
import threading
import time
import urllib.request

W=Path(__file__).resolve().parent
OLD=W.parent/"rtx5090_ab_v413_20261121"
sys.path.insert(0,str(OLD))
from telemetry import Monitor
from benchmark import hardware,save,digest
from benchmark import Reader as PreviousReader
SEED=4135091
CORPUS=W/"corpus"
def read(p):return json.loads(p.read_bytes())

class Batch:
    def __init__(self,beta):
        self.beta=beta
        self.dll=c.CDLL(str(W/"batch_reader.dll"))
        self.dll.bench_init.argtypes=[c.c_char_p]
        self.dll.bench_error.restype=c.c_char_p
        self.dll.bench_bytes.restype=c.c_uint64
        self.dll.bench_batch.argtypes=[c.c_int,c.c_int,c.c_int,c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.c_double,c.c_int,c.POINTER(c.c_uint64),c.POINTER(c.c_float)]
        self.checked(self.dll.bench_init(b"0000:81:00.0"))
    def checked(self,r):
        if r:raise RuntimeError(self.dll.bench_error().decode(errors="replace"))
    def prep(self,rows):
        offsets=[0];pos=[];neg=[]
        n=rows[0]["n"]
        for row in rows:
            assert row["n"]==n
            for clause in row["clauses"]:
                p=q=0
                for v in clause:
                    if v>0:p|=1<<(v-1)
                    else:q|=1<<(-v-1)
                pos.append(p);neg.append(q)
            offsets.append(len(pos))
        def arr(vals):return (c.c_uint32*max(1,len(vals)))(*vals)
        return n,len(rows),arr(offsets),arr(pos),arr(neg),(c.c_uint64*len(rows))(),(c.c_float*5)()
    def eval(self,arm,prepared,repeats):
        n,f,o,p,q,j,t=prepared
        start=time.perf_counter_ns()
        ret=self.dll.bench_batch(int(arm=="B"),n,f,o,p,q,self.beta,repeats,j,t)
        nums=list(j)
        ms=(time.perf_counter_ns()-start)/1e6
        self.checked(ret)
        times=list(t)
        if any(not math.isfinite(v) or v<0 for v in times):raise RuntimeError("bad timing")
        return nums,dict(wall_ms=ms,h2d_ms=times[0],compute_ms=times[1],d2h_ms=times[2],
                           prep_ms=times[3],sync_ms=times[4],host_other_ms=ms-times[3]-times[4])

class Legacy:
    def __init__(self,rows,beta):
        self.reader=PreviousReader(list(rows.values()),beta)
        self.dll=self.reader.dll
    def prep(self,rows):
        if len(rows)!=1:raise ValueError("legacy scalar only")
        row=rows[0];clauses=row["clauses"]
        pos=(c.c_uint32*max(1,len(clauses)))()
        neg=(c.c_uint32*max(1,len(clauses)))()
        for i,clause in enumerate(clauses):
            for v in clause:(pos if v>0 else neg)[i]|=1<<(abs(v)-1)
        beta=self.reader.cases[row["id"]][-1]
        self.reader.cases[row["id"]]=(row["n"],len(clauses),pos,neg,beta)
        return row["id"]
    def eval(self,arm,key,repeats):
        if repeats!=1:raise ValueError("legacy repeat must be one")
        start=time.perf_counter_ns()
        j,wall,kernel=self.reader.eval(arm,key)
        ms=(time.perf_counter_ns()-start)/1e6
        return [j],dict(wall_ms=ms,compute_ms=kernel,h2d_ms=None,d2h_ms=None,
                       prep_ms=None,sync_ms=None,host_other_ms=None)
    def checked(self,r):return self.reader.checked(r)
def freeze(run):
    run.mkdir(exist_ok=False)
    files=[W/n for n in ("batch_run.py","batch_stats.py","batch_reader.cu","batch_reader.h","batch_reader.dll","BATCH_ABI.json","BATCH_BUILD.json","KERNEL_REVIEW.json","METHOD_REVIEW.json","HEALTH_BEFORE.json","METODO.md")]
    files+=[OLD/name for name in ("telemetry.py","benchmark.py","reader.dll","reader.cu","reader.h","BUILD_RECEIPT.json","oracle.py","CPU_REFERENCE.json")]
    files+=sorted(CORPUS.glob("*.py"))+sorted(CORPUS.glob("*.json"))
    files+=[Path(r"C:\IALD\Artigo\the_boundary\Um (absoluto) — Grande Atrator\um.py")]
    corpus=read(CORPUS/"corpus.json")
    rows={r["id"]:r for r in corpus}
    rng=random.Random(SEED)
    configs=[]
    for n in [20,22,24]:
        ids=[r["id"] for r in corpus if r["n"]==n and r["timed"]]
        if not ids:raise ValueError(f"missing n{n}")
        # All supplied formulas are included. Repeat the entire corpus only to fit batch boundaries.
        total=math.lcm(len(ids),8)
        if total>64:raise ValueError("unbalanced corpus requires too many repetitions")
        ids=(ids*(total//len(ids)))
        for batch_size,repeats,kind in [(1,1,"legacy"),(1,1,"batch"),(4,1,"batch"),(8,1,"batch"),(8,8,"batch")]:
            order=["AB"]*10+["BA"]*10;rng.shuffle(order)
            pairs=[]
            for arms in order:
                seq=ids[:];rng.shuffle(seq)
                pairs.append(dict(arms=arms,ids=seq))
            configs.append(dict(key=f"n{n}_{kind}{batch_size}_repeat{repeats}",n=n,batch=batch_size,repeats=repeats,pairs=pairs,formulas=len(ids),kind=kind))
    rng.shuffle(configs)
    plan=dict(seed=SEED,hardware=hardware(),pins={str(p):digest(p) for p in files},configs=configs,
              bootstrap="20000 percentile bootstrap whole pairs seed4135091; per configuration, exploratory, no familywise guarantee",
              target="exact decoding all cases; per-configuration CI lower>=10% saving and B p95<=1.05 A",
              warmup="3 paired sweeps of largest batch with same formulas, every config",
              semantics="batch1/4/8 repeat1 returns all formula codes; repeat8 reports last repetition and diagnoses reuse only",
              guards=dict(temperature_c=80,free_mib=2048,allocation_mib=512),
              phase_definition="wall: DLL transport and result conversion. request: mask packing plus wall for both implementations. sync overlaps CUDA stages. repeat8 is prepacked reuse, not eight unique answers.",
              legacy_comparison="Previous DLL measured again on same formula corpus. Its H2D and D2H are unavailable.")
    save(run/"FROZEN.json",plan)
    print("Frozen",len(files),"files",len(configs),"configs",flush=True)
def execute(run):
    sys.path.insert(0,str(CORPUS))
    import oracle
    plan=read(run/"FROZEN.json")
    for name,pin in plan["pins"].items():
        if digest(Path(name))!=pin:raise ValueError("changed pin "+name)
    assert hardware()==plan["hardware"]
    with urllib.request.urlopen("http://127.0.0.1:18777/api/contratos",timeout=5) as r:live=json.load(r)
    if live["canonical_version"]!="v413":raise ValueError("unexpected live version")
    program=next(p for p in plan["pins"] if p.endswith("\\um.py"))
    if live["um_py_sha256"]!=plan["pins"][program]:raise ValueError("live source mismatch")
    beta=live["alpha"]*math.sqrt(math.e)
    assert beta==live["beta_tgl"]
    rows={r["id"]:r for r in read(CORPUS/"corpus.json")}
    ref=read(CORPUS/"CPU_REFERENCE.json")["cases"]
    mon=Monitor(plan["hardware"]["uuid"])
    points=[];errors=[];stop=threading.Event();b=None;legacy=None
    def check_gpu():
        p=mon.sample()
        if p["temp_c"]>=80 or p["free_mib"]<=2048:raise RuntimeError(f"GPU guard {p}")
        points.append(p)
        return p
    def loop():
        while not stop.wait(1):
            try:check_gpu()
            except Exception as e:errors.append(str(e));return
    if check_gpu()["gpu_pct"]>35:raise ValueError("Busy GPU")
    th=threading.Thread(target=loop,daemon=True);th.start()
    with (run/"TIMINGS.jsonl").open("x",encoding="utf8",buffering=1) as log:
        def record(kind,**kw):log.write(json.dumps(dict(kind=kind,**kw),allow_nan=False)+"\n")
        def validate(ids,nums):
            for key,j in zip(ids,nums):
                if not oracle.check(key,j):raise ValueError(f"oracle disagrees {key} {j}")
        try:
            b=Batch(beta)
            legacy=Legacy(rows,beta)
            for n in sorted({r["n"] for r in rows.values()}):
                cases=[r for r in rows.values() if r["n"]==n];ids=[r["id"] for r in cases]
                for arm in "AB":
                    nums,t=b.eval(arm,b.prep(cases),1)
                    validate(ids,nums)
                    assert all(not oracle.check(k,j+4) for k,j in zip(ids,nums))
                    if arm=="B":assert all(j==4*ref[k]["K"] for k,j in zip(ids,nums))
                    record("validation",n=n,arm=arm,ids=ids,j=nums,mutation_rejected=True)
            for config in plan["configs"]:
                size,repeats=config["batch"],config["repeats"]
                executor=legacy if config["kind"]=="legacy" else b
                sweeps=[]
                for pair in config["pairs"]:
                    chunks=[pair["ids"][i:i+size] for i in range(0,len(pair["ids"]),size)]
                    sweeps.append([(ids,executor.prep([rows[k] for k in ids])) for ids in chunks])
                def sweep(arm,prepared):
                    total=None;outputs=[]
                    for ids,cached in prepared:
                        if errors:raise RuntimeError(errors[0])
                        start=time.perf_counter_ns()
                        args=executor.prep([rows[k] for k in ids]) if repeats==1 else cached
                        nums,t=executor.eval(arm,args,repeats)
                        t["request_ms"]=(time.perf_counter_ns()-start)/1e6
                        validate(ids,nums)
                        if arm=="B" and any(j!=4*ref[k]["K"] for k,j in zip(ids,nums)):raise ValueError("B exact")
                        outputs.extend(nums)
                        if total is None:total=t
                        else:
                            for k,v in t.items():
                                if v is not None:total[k]+=v
                    return dict(**total,j=outputs)
                for warm in range(3):
                    for arm in ("AB" if warm%2==0 else "BA"):sweep(arm,sweeps[0])
                check_gpu()
                for index,pair in enumerate(config["pairs"]):
                    arms={}
                    for arm in pair["arms"]:arms[arm]=sweep(arm,sweeps[index])
                    record("paired",config=config["key"],pair=index,order=pair["arms"],ids=pair["ids"],
                           repeats=repeats,arms=arms,device_bytes=b.dll.bench_bytes())
                check_gpu()
                print("Finished",config["key"],flush=True)
            record("finished",beta=beta,bytes=b.dll.bench_bytes(),gpu=check_gpu())
        except Exception as e:
            record("failure",error=str(e));raise
        finally:
            try:
                if b is not None:b.checked(b.dll.bench_close())
            finally:
                if legacy is not None:legacy.checked(legacy.dll.bench_close())
            stop.set();th.join()
            save(run/"TELEMETRY.json",points)
            mon.close()
if __name__=="__main__":
    (freeze if sys.argv[1]=="freeze" else execute)(Path(sys.argv[2]))

