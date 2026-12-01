"""Comparison of exact enumeration and labeled frontier DP, including host planning."""
import ctypes as c
import json
import math
from pathlib import Path
import random
import re
import sys
import threading
import time
from batch_run import W,OLD,CORPUS,Batch,hardware,save,digest,read,Monitor
SEED=4135093

def geometry(row):
    masks=[set(map(abs,clause)) for clause in row["clauses"]]
    seen=set();front=set();width=domain_width=0;states=1;transitions=expanded=0
    for i,variables in enumerate(masks):
        domain=front|variables;seen|=variables
        future=set().union(*masks[i+1:]);new=seen&future
        width=max(width,len(new));domain_width=max(domain_width,len(domain))
        states+=1<<len(new);transitions+=1<<(len(new)+len(front-new));expanded+=1<<len(domain)
        front=new
    return dict(width=width,domain_width=domain_width,active_variables=len(seen),max_cells=1<<width,
                states=states,transitions=transitions,expanded_terms=expanded,table_bytes=16<<width)

def device_limits():
    driver=c.WinDLL("nvcuda.dll")
    if driver.cuInit(0):raise RuntimeError("driver init")
    d=c.c_int()
    if driver.cuDeviceGetByPCIBusId(c.byref(d),b"0000:81:00.0"):raise RuntimeError("driver PCI")
    result=[]
    for attr in [16,106]:
        value=c.c_int()
        if driver.cuDeviceGetAttribute(c.byref(value),attr,d):raise RuntimeError("device attribute")
        result.append(value.value)
    return dict(sm_count=result[0],blocks_per_sm=result[1])

def memory_bound(plan,rows,diagnostic):
    limits=device_limits();resident=limits["sm_count"]*limits["blocks_per_sm"]
    cpacket=cscratch=cshared=bhost=bdevice=csorting=0
    cgroups=[[r] for r in diagnostic]
    for cfg in plan["configs"]:
        size=cfg["batch"]
        for pair in cfg["pairs"]:
            for i in range(0,len(pair["ids"]),size):
                group=[rows[k] for k in pair["ids"][i:i+size]];f=len(group);m=sum(len(r["clauses"]) for r in group)
                maximum=max(len(r["clauses"]) for r in group);blocks=((1<<cfg["n"])+255)//256
                partial=(((f+1)*4+m*8+7)//8)*8+(maximum+1)*8+f*8
                bhost=max(bhost,partial);bdevice=max(bdevice,partial+f*blocks*8+f*((blocks+255)//256)*8)
                cgroups.append([by_component(r)[0] for r in group])
    for group in cgroups:
        f=len(group);m=sum(len(r["clauses"]) for r in group)
        packet=((72*f+44*m+7)//8)*8+8*f;cpacket=max(cpacket,packet)
        csorting=max(csorting,12*m+196)
        shapes=[geometry(r) for r in group]
        if any(s["width"]>20 for s in shapes):continue
        wide=[s for s in shapes if s["width"]>11];narrow=[s for s in shapes if s["width"]<=11]
        cscratch=max(cscratch,sum(s["table_bytes"] for s in wide))
        shared=max(16*max((s["max_cells"] for s in narrow),default=0)*min(f,resident),1024*resident if wide else 0)
        cshared=max(cshared,shared)
    bshared=2048*resident
    total=2*cpacket+cscratch+max(cshared,bshared)+bhost+bdevice+csorting
    if total>512*1024**2:raise ValueError("planned buffers exceed global cap")
    return dict(total_upper_bytes=total,frontier_packet=cpacket,frontier_scratch=cscratch,frontier_shared=cshared,
                batch_host=bhost,batch_device=bdevice,batch_shared=bshared,sorting=csorting,device=limits,scope="Conservative maximum retained host/device arenas plus concurrent shared memory; excludes CUDA context and other services.")

class Stats(c.Structure):
    _fields_=[(x,c.c_uint32) for x in ("width","domain_width","active_variables","max_cells")]+[(x,c.c_uint64) for x in ("states","transitions","expanded_terms","table_bytes")]

def by_component(row):
    """Stable clause permutation derived only from incidence, never the answer."""
    n=row["n"]; parent=list(range(n))
    def root(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    for clause in row["clauses"]:
        vs=[abs(v)-1 for v in clause]
        for v in vs[1:]:
            a,b=root(vs[0]),root(v)
            if a!=b:parent[max(a,b)]=min(a,b)
    # Stable order within each component; empty clauses are a separate component.
    order=sorted(range(len(row["clauses"])),key=lambda j:root(abs(row["clauses"][j][0])-1) if row["clauses"][j] else -1)
    return dict(row,clauses=[row["clauses"][j] for j in order]),order

class Frontier:
    def __init__(self):
        d=self.dll=c.CDLL(str(W/"frontier_fast.dll"))
        d.frontier_init.argtypes=[c.c_char_p]
        d.frontier_error.restype=c.c_char_p
        d.frontier_batch.argtypes=[c.c_int,c.c_int,c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.c_int,c.POINTER(c.c_uint64),c.POINTER(Stats),c.POINTER(c.c_float)]
        d.frontier_components_batch.argtypes=[c.c_int,c.c_int,c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.c_int,c.POINTER(c.c_uint64),c.POINTER(Stats),c.POINTER(c.c_uint32),c.c_uint32,c.POINTER(c.c_uint64),c.POINTER(c.c_float)]
        d.frontier_memory.argtypes=[c.POINTER(c.c_uint64)]
        self.checked(d.frontier_init(b"0000:81:00.0"))
    def checked(self,rc):
        if rc:raise RuntimeError(self.dll.frontier_error().decode(errors="replace"))
    def eval(self,args,ordered=False):
        n,f,o,p,q,j,t=args
        stats=(Stats*f)();m=int(o[f]);t=(c.c_float*6)();permutation=(c.c_uint32*max(1,m))();sorting=c.c_uint64()
        start=time.perf_counter_ns()
        rc=self.dll.frontier_components_batch(n,f,o,p,q,1,j,stats,permutation,m,c.byref(sorting),t) if ordered else self.dll.frontier_batch(n,f,o,p,q,1,j,stats,t)
        nums=list(j);times=list(t)
        wall=(time.perf_counter_ns()-start)/1e6
        self.checked(rc)
        flat=list(permutation)
        self.last_permutations=[flat[o[i]:o[i+1]] if ordered else list(range(o[i+1]-o[i])) for i in range(f)]
        self.last_sorting_bytes=sorting.value
        rows=[{name:int(getattr(row,name)) for name,_ in Stats._fields_} for row in stats]
        if any(not math.isfinite(v) or v<0 for v in times):raise ValueError("invalid times")
        return nums,dict(wall_ms=wall,h2d_ms=times[0],compute_ms=times[1],d2h_ms=times[2],prep_ms=times[3],sync_ms=times[4],ordering_ms=times[5]),rows
    def memory(self):
        v=(c.c_uint64*5)();self.checked(self.dll.frontier_memory(v));return list(v)

def freeze(run):
    run.mkdir(exist_ok=False)
    files=[W/n for n in ["fast_run.py","fast_stats.py","frontier_fast.cu","frontier_fast.h","frontier_fast.dll","FRONTIER_FAST_ABI.json","FRONTIER_FAST_BUILD.json","FAST_REVIEW.json","FAST_METHOD_REVIEW.json","frontier_run.py","frontier_stats.py","prepare_fast_harness.py","FRONTIER_REVIEW.json","FRONTIER_METHOD_REVIEW.json","FRONTIER_METHOD_REVIEW_R2.json","KERNEL_REVIEW.json","batch_run.py","batch_reader.dll","STEERING_KIMI.txt"]]
    files += [CORPUS/n for n in ["corpus.json","CPU_REFERENCE.json","oracle.py","HANDOFF_SOURCE.json","frontier_controls.json","FRONTIER_CONTROLS_REFERENCE.json"]]
    files += [W/"batch_stats.py",W/"FRONTIER_METHOD_REVIEW_R3.json"]+[OLD/n for n in ["benchmark.py","telemetry.py","oracle.py","CPU_REFERENCE.json"]]
    public=Path(r"C:\IALD\Artigo\the_boundary\Um (absoluto) — Grande Atrator")
    files += [public/"um.py"]+[public/"Lean"/"tgl_kernel"/"TGLExt"/(n+".lean") for n in ["OResumoEPsiBit","TransicaoDaFronteira","DivisaoUniforme","SondaContagem"]]
    plan=dict(pins={str(p):digest(p) for p in files},hardware=hardware(),seed=SEED,guards=dict(temperature=80,free_mib=2048,own_bytes=512*1024**2),configs=[])
    rng=random.Random(SEED);rows=read(CORPUS/"corpus.json")
    for n in [20,22,24]:
        ids=[r["id"] for r in rows if r["n"]==n and r["timed"]]
        ids=ids*(math.lcm(len(ids),64)//len(ids))
        for batch in [8,32,64]:
            orders=["BC"]*10+["CB"]*10;rng.shuffle(orders)
            pairs=[]
            for order in orders:
                seq=ids[:];rng.shuffle(seq);pairs.append(dict(order=order,ids=seq))
            plan["configs"].append(dict(key=f"n{n}_batch{batch}",n=n,batch=batch,pairs=pairs))
    rng.shuffle(plan["configs"])
    random_cases=[]
    for i in range(100):
        n=rng.randrange(11);clauses=[]
        for _ in range(rng.randrange(31)):
            clause=[rng.choice([-1,1])*rng.randint(1,n) for _ in range(rng.randrange(7))] if n else []
            clauses.append(clause)
        random_cases.append(dict(id=f"random_{i}",n=n,clauses=clauses))
    plan["random_validation"]=random_cases
    diagnostic=rows+read(CORPUS/"frontier_controls.json")+random_cases
    plan["diagnostics"]={}
    workloads=[]
    for row in diagnostic:
        plan["diagnostics"][row["id"]]={}
        for mode in ["original","components"]:
            transformed,perm=by_component(row) if mode=="components" else (row,list(range(len(row["clauses"]))))
            shape=geometry(transformed)
            plan["diagnostics"][row["id"]][mode]=dict(shape=shape,permutation=perm,expected="refusal_width" if shape["width"]>20 else "count")
            workloads.append(transformed)
    plan["buffer_admission"]=memory_bound(plan,{r["id"]:r for r in rows},workloads)
    plan.update(primary="request_ms, from original clauses through compiled stable component permutation (C), masks, host plan, GPU and host return; B receives original clause order",
        comparator="B exact enumeration vs C frontier exact count; same formula multiset, independent CPU K. Comparison changes algorithm and clause order explicitly.",
        hypothesis="Frontier count and component grouping may reduce work. Broad connected frontiers and host overhead may remove the gain. Negative means measured implementation limit.",
        statistics="20 paired sweeps, 3 warmups, 20000 percentile bootstrap; exploratory per configuration. Lower CI>=10%, p95C<=1.05p95B.",
        diagnostic="Validation records raw and component-ordered frontier including explicit resource refusals, never substitutes a count for a refusal.")
    save(run/"FROZEN.json",plan);print("Frozen frontier",len(files),"files",flush=True)

def execute(run):
    sys.path.insert(0,str(CORPUS))
    import oracle
    plan=read(run/"FROZEN.json")
    for name,pin in plan["pins"].items():
        if digest(Path(name))!=pin:raise ValueError("changed pin "+name)
    if hardware()!=plan["hardware"]:raise ValueError("device mismatch")
    if device_limits()!=plan["buffer_admission"]["device"]:raise ValueError("device capacity mismatch")
    import urllib.request
    with urllib.request.urlopen("http://127.0.0.1:18777/api/contratos",timeout=5) as r:live=json.load(r)
    if live["canonical_version"]!="v413":raise ValueError("wrong version")
    program=next(p for p in plan["pins"] if p.endswith("\\um.py"))
    if live["um_py_sha256"]!=plan["pins"][program]:raise ValueError("version source mismatch")
    beta=live["alpha"]*math.sqrt(math.e)
    rows={r["id"]:r for r in read(CORPUS/"corpus.json")}
    base=read(CORPUS/"CPU_REFERENCE.json")["cases"]
    extra=read(CORPUS/"frontier_controls.json")
    er=read(CORPUS/"FRONTIER_CONTROLS_REFERENCE.json")
    # This explicit schema is checked before any GPU execution.
    if isinstance(extra,dict):extra=extra["cases"]
    extra_ref=er["cases"]
    if isinstance(extra_ref,list):extra_ref={r["id"]:r for r in extra_ref}
    if set(base)&set(extra_ref):raise ValueError("duplicate ids")
    refs=dict(base,**extra_ref)
    for row in plan["random_validation"]:
        K=sum(all(any(bool(x&(1<<(abs(v)-1)))==(v>0) for v in clause) for clause in row["clauses"]) for x in range(1<<row["n"]))
        refs[row["id"]]=dict(K=K)
    all_rows=list(rows.values())+extra+plan["random_validation"]
    mon=Monitor(plan["hardware"]["uuid"]);points=[];errors=[];stop=threading.Event()
    b=None;f=None
    def guard():
        p=mon.sample();points.append(p)
        if p["temp_c"]>=80 or p["free_mib"]<=2048:raise RuntimeError("GPU resource guard")
        return p
    def loop():
        while not stop.wait(1):
            try:guard()
            except Exception as e:errors.append(str(e));return
    if guard()["gpu_pct"]>35:raise RuntimeError("GPU busy")
    thread=threading.Thread(target=loop,daemon=True);thread.start()
    with (run/"TIMINGS.jsonl").open("x",encoding="utf8",buffering=1) as out:
        def log(kind,**kw):out.write(json.dumps(dict(kind=kind,**kw),allow_nan=False)+"\n")
        def check(ids,values):
            if len(ids)!=len(values):raise ValueError("missing count")
            for key,j in zip(ids,values):
                if j!=4*refs[key]["K"]:raise ValueError("count mismatch "+key)
                if "four_W_bounds" in refs[key]:
                    if not oracle.previous.evaluate(refs[key],j):raise ValueError("reader precision "+key)
                    if oracle.previous.evaluate(refs[key],j+4):raise ValueError("mutation accepted "+key)
        try:
            b=Batch(beta);f=Frontier()
            for row in all_rows:
                for mode in ["original","components"]:
                    if errors:raise RuntimeError(errors[0])
                    transformed,order=by_component(row) if mode=="components" else (row,list(range(len(row["clauses"]))))
                    expected=plan["diagnostics"][row["id"]][mode]
                    start=time.perf_counter_ns()
                    try:values,t,stats=f.eval(b.prep([row]),ordered=(mode=="components"))
                    except RuntimeError as error:
                        # Refusals are kept explicit; accepted timed ordered cases must still pass below.
                        if not (str(error).startswith("FRONTIER_MEMORY_EXCEEDED") or re.fullmatch(r"formula=\d+ FRONTIER_WIDTH_EXCEEDED clause=\d+ width=\d+ cap=\d+ required_cells=\d+",str(error))):raise
                        if expected["expected"]!="refusal_width" or "FRONTIER_WIDTH_EXCEEDED" not in str(error):raise ValueError("unjustified refusal")
                        log("refusal",id=row["id"],mode=mode,error=str(error),permutation=order)
                        continue
                    t["request_ms"]=(time.perf_counter_ns()-start)/1e6
                    if f.last_permutations!=[order]:raise ValueError("native permutation mismatch")
                    if expected["expected"]!="count" or stats!=[expected["shape"]]:raise ValueError("frontier geometry mismatch")
                    check([row["id"]],values)
                    log("validation",id=row["id"],n=row["n"],mode=mode,j=values,stats=stats,t=t,permutation=order)
            def sweep(arm,ids,size):
                sums=None;nums=[];geometries=[];permutations=[]
                for i in range(0,len(ids),size):
                    if errors:raise RuntimeError(errors[0])
                    current=[rows[k] for k in ids[i:i+size]]
                    start=time.perf_counter_ns()
                    if arm=="C":
                        values,t,stats=f.eval(b.prep(current),ordered=True)
                        perm=f.last_permutations
                    else:
                        values,t=b.eval("B",b.prep(current),1);stats=[];perm=[]
                    t["request_ms"]=(time.perf_counter_ns()-start)/1e6
                    check(ids[i:i+size],values)
                    nums.extend(values);geometries.extend(stats);permutations.extend(perm)
                    if sums is None:sums=t
                    else:
                        for key in list(sums):
                            if key in t:sums[key]+=t[key]
                return dict(**sums,j=nums,stats=geometries,permutations=permutations)
            for cfg in plan["configs"]:
                first=cfg["pairs"][0]["ids"]
                for i in range(3):
                    for arm in ("BC" if i%2==0 else "CB"):sweep(arm,first,cfg["batch"])
                guard()
                for i,pair in enumerate(cfg["pairs"]):
                    result={}
                    for arm in pair["order"]:result[arm]=sweep(arm,pair["ids"],cfg["batch"])
                    memory=f.memory()
                    if memory[3]+b.dll.bench_bytes()+plan["buffer_admission"]["batch_host"]>plan["guards"]["own_bytes"]:raise RuntimeError("Combined memory cap")
                    log("paired",config=cfg["key"],pair=i,order=pair["order"],ids=pair["ids"],arms=result,memory=memory)
                guard();print("Finished",cfg["key"],flush=True)
            log("finished",memory=f.memory(),gpu=guard())
        except Exception as e:
            log("failure",error=str(e));raise
        finally:
            try:
                if f is not None:f.checked(f.dll.frontier_close())
                if b is not None:b.checked(b.dll.bench_close())
            finally:
                stop.set();thread.join();save(run/"TELEMETRY.json",points);mon.close()
if __name__=="__main__":
    (freeze if sys.argv[1]=="freeze" else execute)(Path(sys.argv[2]))

