"""Paired v413 experiment. Only the encoded formula and output are host-resident between calls."""
import argparse
import ctypes as c
import hashlib
import json
import math
import os
from pathlib import Path
import random
import statistics as st
import subprocess
import threading
import time
import urllib.request

from telemetry import Monitor

W = Path(__file__).resolve().parent
N = W.parent.parent.parent / "Artigo" / "the_boundary" / "Um (absoluto) — Grande Atrator"
SEED = 4135090
BUS = "0000:81:00.0"

def load(path):
    return json.loads(path.read_bytes())

def save(path, obj):
    with path.open("x", encoding="utf-8") as out:
        json.dump(obj,out,indent=2,ensure_ascii=False,allow_nan=False)

def digest(path):
    with path.open("rb") as inp:
        return hashlib.file_digest(inp,"sha256").hexdigest()

def hardware():
    fields="name,pci.bus_id,uuid,driver_version,compute_cap"
    devices=subprocess.check_output(["nvidia-smi","--query-gpu="+fields,"--format=csv,noheader"],text=True)
    for line in devices.splitlines():
        name,bus,uid,driver,cap=[s.strip() for s in line.split(",")]
        if name.endswith("GeForce RTX 5090") and bus.endswith(BUS.split(":",1)[1]) and cap=="12.0":
            return dict(name=name,pci=bus,uuid=uid,driver=driver,compute_capability=cap)
    raise RuntimeError("RTX 5090 not identified on expected PCI bus")

def freeze(run):
    run.mkdir(exist_ok=False)
    sources=[W/name for name in ("benchmark.py","telemetry.py","reader.dll","reader.h","BUILD_RECEIPT.json","REVIEW_METHOD.json","corpus.json","CPU_REFERENCE.json","oracle.py","analyze.py")]
    sources.extend(sorted(W.glob("*.cu")))
    assert any(p.suffix==".cu" for p in sources)
    ll=N/"Lean/tgl_kernel/TGLExt"
    sources.extend([N/"um.py",*(ll/(stem+".lean") for stem in ("SondaContagem","EntregaBeta","LeituraBeta","RelogioBeta","PonteCookLevin")),W.parent/"iald_v413_20261121/ROTEIRO_GPU.md"])
    pins={str(p):digest(p) for p in sources}
    build=load(W/"BUILD_RECEIPT.json")
    for artifact in [build["binario"],*build["fontes"]]:
        if pins[str(W/artifact["arquivo"])]!=artifact["sha256"]:
            raise RuntimeError("Compiler receipt mismatch")
    bench=load(W/"BANCADA.json")["live"]
    if pins[str(N/"um.py")]!=bench["um_py_sha256"] or bench["canonical_version"]!="v413":
        raise ValueError("scientific version mismatch")
    cases=load(W/"corpus.json")
    seq=random.Random(SEED)
    cases_timed=[case["id"] for case in cases if case["timed"]]
    assert len(cases_timed)==18 and len(set(cases_timed))==18
    orders=["AB"]*10+["BA"]*10
    seq.shuffle(orders)
    pairs=[]
    for order in orders:
        ids=cases_timed[:]
        seq.shuffle(ids)
        pairs.append(dict(arms=order,ids=ids))
    save(run/"FROZEN.json",dict(pins=pins,gpu=hardware(),deployment=bench,seed=SEED,pairs=pairs,
        warmup_sweeps=3,memory_floor_mib=2048,allocation_cap_mib=512,stop_celsius=80,
        wall_metric="encoded masks in host RAM to host numerator including CUDA transfers, FP64 weight table and final sync; persistent buffers",
        endpoints="median paired 1-B/A, percentile 95% bootstrap with 50000 resamples of corpus pairs; pooled per-formula p95 type 7",
        target="zero validity failures; lower bound >=0.10; B p95 <= 1.05*A p95",
        energy="two equal-work sequential blocks, randomized order, calibrated for >=10s each, 1s board power; shared device limits attribution"))
    print("Frozen",len(sources),"files",flush=True)

class Reader:
    def __init__(self, cases, beta):
        self.dll=c.CDLL(str(W/"reader.dll"))
        self.dll.bench_error.restype=c.c_char_p
        self.dll.bench_init.argtypes=[c.c_char_p]
        self.dll.bench_eval.argtypes=[c.c_int,c.c_int,c.c_int,c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.c_double,c.POINTER(c.c_uint64),c.POINTER(c.c_float)]
        self.dll.bench_bytes.restype=c.c_uint64
        self.cases={}
        for case in cases:
            clauses=case["clauses"]
            pos=(c.c_uint32*max(1,len(clauses)))()
            neg=(c.c_uint32*max(1,len(clauses)))()
            for i,clause in enumerate(clauses):
                for lit in clause:
                    (pos if lit>0 else neg)[i] |= 1 << (abs(lit)-1)
            self.cases[case["id"]]=(case["n"],len(clauses),pos,neg,beta)
        self.checked(self.dll.bench_init(BUS.encode()))
        self.j, self.ms=c.c_uint64(),c.c_float()
        self.jptr,self.msptr=c.pointer(self.j),c.pointer(self.ms)
    def checked(self,code):
        if code: raise RuntimeError(self.dll.bench_error().decode(errors="replace"))
    def eval(self,arm,key):
        args=self.cases[key]
        t=time.perf_counter_ns()
        rc=self.dll.bench_eval(int(arm=="B"),*args,self.jptr,self.msptr)
        elapsed=(time.perf_counter_ns()-t)/1e6
        self.checked(rc)
        return self.j.value, elapsed, self.ms.value

def execute(run):
    from oracle import check
    plan=load(run/"FROZEN.json")
    for name,h in plan["pins"].items():
        if digest(Path(name))!=h: raise RuntimeError("File changed since freeze: "+name)
    device=hardware()
    if device!=plan["gpu"]: raise RuntimeError("Device changed")
    with urllib.request.urlopen("http://127.0.0.1:18777/api/contratos",timeout=5) as response:
        live=json.load(response)
    if live["um_py_sha256"]!=plan["deployment"]["um_py_sha256"] or live["deployment_id"]!=plan["deployment"]["deployment_id"]:
        raise RuntimeError("Bancada changed")
    beta=live["alpha"]*math.sqrt(math.e)
    assert beta==live["beta_tgl"]
    cases=load(W/"corpus.json")
    timed=[case["id"] for case in cases if case["timed"]]
    cpu=load(W/"CPU_REFERENCE.json")["cases"]
    mon=Monitor(device["uuid"])
    points, guard=[],[]
    done=threading.Event()
    def snap():
        s=mon.sample()
        if s["temp_c"]>=80 or s["free_mib"]<=2048:
            raise RuntimeError(f"GPU guard: {s}")
        return s
    def sample_loop():
        while not done.wait(1):
            try: points.append(snap())
            except Exception as e:
                guard.append(str(e))
                return
    def supervise():
        if guard: raise RuntimeError(guard[0])
    init=snap()
    if init["free_mib"]<2560 or init["gpu_pct"]>35: raise RuntimeError(f"Preflight: {init}")
    points.append(init)
    th=threading.Thread(target=sample_loop,daemon=True)
    th.start()
    expected={}
    reader=None
    alloc=0
    raw=run/"TIMINGS.jsonl"
    with raw.open("x",encoding="utf-8",buffering=1) as log:
        def record(kind,data): log.write(json.dumps(dict(kind=kind,**data),allow_nan=False)+"\n")
        try:
            reader=Reader(cases,beta)
            alloc=reader.dll.bench_bytes()
            if alloc>512*1048576: raise ValueError("Allocation exceeds cap")
            def sweep(arm,ids,strict=False):
                rows=[]
                for key in ids:
                    supervise()
                    j,ms,kernel_ms=reader.eval(arm,key)
                    if not math.isfinite(kernel_ms) or kernel_ms<=0: raise ValueError("kernel time")
                    if strict:
                        if not valid(key,j): raise ValueError(f"CPU disagrees: {arm} {key} {j}")
                        expected[arm,key]=j
                    elif expected[arm,key]!=j:
                        raise ValueError(f"unstable numerator: {arm} {key} {j}")
                    rows.append([key,j,ms,kernel_ms])
                return rows
            def valid(key,j):
                # oracle.check is a pure check against a separately prepared CPU reference.
                result=check(key,j)
                if not isinstance(result,bool): raise TypeError("oracle.check must return bool")
                return result
            for arm in "AB":
                rows=sweep(arm,[case["id"] for case in cases],strict=True)
                if any(valid(key,j+4) for key,j,ms,km in rows):
                    raise ValueError("oracle accepted deliberate +4 corruption")
                exact=sum(j==cpu[key]["j_"+arm] for key,j,_,_ in rows)
                if arm=="B" and exact!=len(rows): raise ValueError("integer reader did not produce 4K")
                record("validation",dict(arm=arm,rows=rows,all_corruptions_rejected=True,exact_reference_numerators=exact))
            for i in range(3):
                for arm in ("AB" if i%2==0 else "BA"): sweep(arm,timed)
            durations={"A":[],"B":[]}
            for pair,item in enumerate(plan["pairs"]):
                for arm in item["arms"]:
                    before=snap()
                    start=time.perf_counter()
                    rows=sweep(arm,item["ids"])
                    duration=time.perf_counter()-start
                    durations[arm].append(duration)
                    record("measurement",dict(pair=pair,arm=arm,rows=rows,elapsed_s=duration,before=before,after=snap()))
            # Equal counts, conservative duration target; concurrent desktop power is recorded.
            loops=math.ceil(14/min(st.median(values) for values in durations.values()))
            for arm in random.Random(SEED+1).choice(["AB","BA"]):
                start_sample=snap()
                start=time.perf_counter()
                for _ in range(loops): sweep(arm,timed)
                end=time.perf_counter()
                end_sample=snap()
                record("energy",dict(arm=arm,start=start,end=end,formulas=loops*len(timed),start_sample=start_sample,end_sample=end_sample))
            alloc=max(alloc,reader.dll.bench_bytes())
            if alloc>512*1048576: raise ValueError("Allocation exceeds cap")
            supervise()
            record("finished",dict(beta=beta,bytes_device_buffers=alloc,end_sample=snap()))
        except Exception as exc:
            record("failure",dict(error=str(exc)))
            raise
        finally:
            try:
                if reader is not None: reader.checked(reader.dll.bench_close())
            finally:
                done.set()
                th.join()
                save(run/"TELEMETRY.json",points)
                mon.close()
    print("Measurements complete",raw,flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("action",choices=["freeze","run"])
    ap.add_argument("run_directory",type=Path)
    a=ap.parse_args()
    (freeze if a.action=="freeze" else execute)(a.run_directory)

