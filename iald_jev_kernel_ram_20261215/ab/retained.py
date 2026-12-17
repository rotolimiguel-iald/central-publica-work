import gc, hashlib, json, os, sys, time, ctypes, platform, weakref, inspect
from pathlib import Path
from ctypes import wintypes
from types import MappingProxyType

L=Path(__file__).resolve().parent
G=L.parent
P=G.parent/"iald_carteira_jev_20261215"/"latency_c"
A=Path(r"C:\IALD\projetos_pyhton\IALD")
PTR=A/"iald_nucleo_fixo.json"
assert L.name=="ab" and G.name=="iald_jev_kernel_ram_20261215" and sys.flags.isolated and sys.dont_write_bytecode
def check(ok,tag):
    if not ok:raise AssertionError(tag)
def digest(b):return hashlib.sha256(b).hexdigest()
def pin(p):return digest(p.read_bytes())
def json_bytes(v):return json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def stamp(v):return digest(json_bytes(v))
def read(p):return json.loads(p.read_bytes())
def put(p,raw):
    check(p.resolve()==p and p.is_relative_to(L) and not p.exists(),"destination")
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(p.suffix+".tmp")
    with tmp.open("xb") as stream:stream.write(raw)
    check(tmp.read_bytes()==raw and not p.exists(),"byte mismatch")
    tmp.rename(p)
def report(p,v):put(p,(json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False)+"\n").encode())
def deny_external(event,args):
    if event in ("socket.connect","socket.getaddrinfo","socket.bind","subprocess.Popen","os.system"):raise AssertionError("no external operations")
    if event=="import" and args[0]=="um":raise AssertionError("no program import")
sys.addaudithook(deny_external)

class Counters(ctypes.Structure):
    _fields_=[("cb",wintypes.DWORD),("page_faults",wintypes.DWORD)]+[(n,ctypes.c_size_t) for n in
        ("peak","working","peak_paged","paged","peak_nonpaged","nonpaged","pagefile","peak_pagefile","private")]
current=ctypes.windll.kernel32.GetCurrentProcess
current.restype=wintypes.HANDLE
getinfo=ctypes.windll.psapi.GetProcessMemoryInfo
getinfo.argtypes=[wintypes.HANDLE,ctypes.POINTER(Counters),wintypes.DWORD]
getinfo.restype=wintypes.BOOL
def rss():
    v=Counters()
    v.cb=ctypes.sizeof(v)
    check(getinfo(current(),ctypes.byref(v),v.cb) and v.working>0,"RSS")
    return {"rss_bytes":v.working,"peak_rss_bytes":v.peak,"private_bytes":v.private}

arm=sys.argv[1]
assert arm in ("A","B")
folder=L/"retained"/arm
mod=("iald_kernel.py","iald_science_snapshot.py","iald_retrieval.py","iald_jev_control.py")
if not (folder/"VERSIONS.json").exists():
    refs=read(P/"PINS.json")
    source={}
    for n in mod:
        live=pin(A/n)
        prior=P/"stage"/n
        if prior.is_file():check(pin(prior)==live,"control differs from latency_c")
        path=G/"stage"/n if arm=="B" and (G/"stage"/n).exists() else A/n
        check(path.resolve(strict=True)==path,"source link")
        if arm=="B" and n=="iald_science_snapshot.py":check(path.parent==G/"stage","new API missing")
        raw=path.read_bytes()
        put(folder/n,raw)
        source[n]={"path":str(path),"sha256":digest(raw),"installed":live}
    report(folder/"VERSIONS.json",{"modules":source,"python":sys.version,"flags":"-I -B -X utf8","pointer":pin(PTR),
           "identity":refs["identity"],"reference":pin(P/"C3.json"),"schema":"public-v417"})
versions=read(folder/"VERSIONS.json")
def verify():
    check(pin(PTR)==versions["pointer"] and pin(P/"C3.json")==versions["reference"],"pointer/receipt changed")
    for n,r in versions["modules"].items():
        check(pin(A/n)==r["installed"] and pin(folder/n)==r["sha256"]==pin(Path(r["path"])),"module drift "+n)
verify()
sys.path.insert(0,str(folder))
from iald_science_snapshot import ScienceSnapshot as Snapshot
import iald_kernel as k, iald_retrieval as retrieval, iald_science_snapshot as s, iald_jev_control
for n in mod:check(Path(sys.modules[n[:-3]].__file__).resolve()==folder/n,"unexpected import")
old=read(P/"C3.json")
check(old["release"]=="v417" and old["pointer"]==pin(PTR) and len(old["fingerprints"])==13,"public release")
clock=time.perf_counter_ns
def times(a,b):return round((b-a)/1e6,4)
def exact(q,first):
    values=dict(identity=q.check(),kernel_status=q.catalog.status(),verification=q.catalog.verification(),
        kernel_read=q.catalog.read_file("TGL.lean"),listing=q.catalog.list_files(),routing=q.routing_memory(),
        first=first,extra=[q.catalog.search(x) for x in ("Tomita","kernel","modular","semcorrespondencia123999")],
        topics=q.search("identidade"),messages=q.pre_retrieve([{"role":"user","content":"identidade modular"}],pilot=True),
        jev=dict(q.jev_control),prefix=q.prefix,native=q.native_prefix)
    check(values["identity"]==versions["identity"],"release identity")
    return {name:stamp(value) for name,value in values.items()}
def run():
    check(not (folder/"START.json").exists(),"attempt already exists")
    gc.collect()
    mem={"before":rss()}
    start=clock()
    initial=Snapshot.capture(PTR,prime_public_index=True) if arm=="B" else Snapshot.capture(PTR)
    finish=clock()
    mem["captured"]=rss()
    check(initial.check()==versions["identity"] and initial.catalog._index is not None,"startup")
    initial_weak=weakref.ref(initial)
    shared=initial.catalog._index if arm=="B" else None
    startup_id=id(initial.catalog._index)
    gc.collect()
    check(initial_weak() is initial,"startup dropped")
    mem["retained"]=rss()
    init={"ms":times(start,finish),"memory":mem,"index_id":startup_id,"stage":arm,"version":pin(folder/"VERSIONS.json"),
          "script":pin(Path(__file__)),"capture":str(inspect.signature(Snapshot.capture))}
    report(folder/"START.json",init)
    print(arm,"startup",init["ms"],mem["retained"]["rss_bytes"],flush=True)
    for i in range(4):
        gc.collect()
        verify()
        stats={"before":rss()}
        t=clock()
        snap=Snapshot.capture(PTR,expected_pointer=PTR.read_bytes())
        u=clock()
        stats["captured"]=rss()
        idx=snap.catalog._index
        same=idx is shared if arm=="B" else idx is None
        check(same and snap is not initial and snap.catalog is not initial.catalog,"pilot index condition")
        v=clock()
        first=snap.catalog.search("the_angle_is_the_projection")
        w=clock()
        stats["first_result"]=rss()
        x=clock()
        again=snap.catalog.search("the_angle_is_the_projection")
        y=clock()
        check(first==again and first["results"],"repeat")
        check(snap.catalog._index is not None and (arm=="A" or snap.catalog._index is shared),"shared search")
        fp=exact(snap,first)
        diff=sorted(n for n,h in fp.items() if h!=old['fingerprints'][n])
        index_id=id(snap.catalog._index)
        if arm=="A": check(snap.catalog._index is not initial.catalog._index,"control unexpectedly shared")
        weak=weakref.ref(snap)
        del snap,first,again,idx
        gc.collect()
        check(weak() is None,"retained request")
        stats["released"]=rss()
        verify()
        out={"arm":arm,"seq":i+1,"memory":stats,"index_id":index_id,"shared_with_startup":bool(arm=="B" and same),
             "ms":{"capture":times(t,u),"first_search":times(v,w),"to_first_result":times(t,w),"warm_search":times(x,y)},
             "fingerprints":fp,"different_from_C3":diff}
        report(folder/("CALL%d.json"%(i+1)),out)
        print(arm,i+1,out["ms"],"diff",diff,flush=True)
    if arm=="B":
        from concurrent.futures import ThreadPoolExecutor
        import threading
        gate=threading.Barrier(8)
        def worker(i):
            gate.wait(timeout=15)
            return stamp(initial.catalog.search("the_angle_is_the_projection"))
        with ThreadPoolExecutor(max_workers=8) as pool: results=list(pool.map(worker,range(8)))
        check(results==[old["fingerprints"]["first"]]*8,"concurrent mismatch")
        report(folder/"THREADS.json",{"threads":len(results),"matches":len(set(results))==1,"matches_C3":True})
    report(folder/"DONE.json",{"final":rss(),"source":pin(Path(__file__)),"calls":4})
if __name__=="__main__":run()

