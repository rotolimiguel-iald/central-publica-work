"""Derive the next experiment without changing frozen earlier experiments."""
import hashlib,json
from pathlib import Path
W=Path(__file__).resolve().parent
src=W/"frontier_run.py"
pinned=json.loads((W/"frontier01/FROZEN.json").read_bytes())["pins"][str(src)]
assert hashlib.sha256(src.read_bytes()).hexdigest()==pinned
s=src.read_text(encoding="utf8")
changes=[]
def replace(old,new):
    global s
    if s.count(old)!=1:raise ValueError((old[:100],s.count(old)))
    s=s.replace(old,new);changes.append(dict(old=old,new=new))
replace('SEED=4135092','SEED=4135093')
replace('cpacket=cscratch=cshared=bhost=bdevice=0','cpacket=cscratch=cshared=bhost=bdevice=csorting=0')
replace('packet=((72*f+44*m+7)//8)*8+8*f;cpacket=max(cpacket,packet)','packet=((72*f+44*m+7)//8)*8+8*f;cpacket=max(cpacket,packet)\n        csorting=max(csorting,12*m+196)')
replace('total=2*cpacket+cscratch+max(cshared,bshared)+bhost+bdevice','total=2*cpacket+cscratch+max(cshared,bshared)+bhost+bdevice+csorting')
replace('batch_host=bhost,batch_device=bdevice,batch_shared=bshared,device=limits','batch_host=bhost,batch_device=bdevice,batch_shared=bshared,sorting=csorting,device=limits')
replace('W/"frontier_reader.dll"','W/"frontier_fast.dll"')
replace('d.frontier_memory.argtypes=[c.POINTER(c.c_uint64)]','d.frontier_components_batch.argtypes=[c.c_int,c.c_int,c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.POINTER(c.c_uint32),c.c_int,c.POINTER(c.c_uint64),c.POINTER(Stats),c.POINTER(c.c_uint32),c.c_uint32,c.POINTER(c.c_uint64),c.POINTER(c.c_float)]\n        d.frontier_memory.argtypes=[c.POINTER(c.c_uint64)]')
replace('def eval(self,args):','def eval(self,args,ordered=False):')
replace('stats=(Stats*f)()\n        start=', 'stats=(Stats*f)();m=int(o[f]);t=(c.c_float*6)();permutation=(c.c_uint32*max(1,m))();sorting=c.c_uint64()\n        start=')
replace('rc=self.dll.frontier_batch(n,f,o,p,q,1,j,stats,t)','rc=self.dll.frontier_components_batch(n,f,o,p,q,1,j,stats,permutation,m,c.byref(sorting),t) if ordered else self.dll.frontier_batch(n,f,o,p,q,1,j,stats,t)')
replace('self.checked(rc)\n        rows=', 'self.checked(rc)\n        self.last_permutations=[list(permutation)[o[i]:o[i+1]] if ordered else list(range(o[i+1]-o[i])) for i in range(f)]\n        self.last_sorting_bytes=sorting.value\n        rows=')
replace('prep_ms=times[3],sync_ms=times[4]),rows','prep_ms=times[3],sync_ms=times[4],ordering_ms=times[5]),rows')
replace('"frontier_run.py","frontier_stats.py","frontier_reader.cu","frontier_reader.h","frontier_reader.dll"','"fast_run.py","fast_stats.py","frontier_fast.cu","frontier_fast.h","frontier_fast.dll"')
replace('"FRONTIER_ABI.json","FRONTIER_BUILD.json","FRONTIER_REVIEW.json"','"FRONTIER_FAST_ABI.json","FRONTIER_FAST_BUILD.json","FAST_REVIEW.json","FAST_METHOD_REVIEW.json","frontier_run.py","frontier_stats.py","prepare_fast_harness.py","FRONTIER_REVIEW.json"')
replace('math.lcm(len(ids),8)//len(ids)','math.lcm(len(ids),64)//len(ids)')
replace('for batch in [1,4,8]:','for batch in [8,32,64]:')
replace('through stable component permutation (C)','through compiled stable component permutation (C)')
replace('try:values,t,stats=f.eval(b.prep([transformed]))','try:values,t,stats=f.eval(b.prep([row]),ordered=(mode=="components"))')
replace('if expected["expected"]!="count" or stats!=[expected["shape"]]:','if f.last_permutations!=[order]:raise ValueError("native permutation mismatch")\n                    if expected["expected"]!="count" or stats!=[expected["shape"]]:')
replace('arranged=[by_component(r) for r in current]\n                        payload=[r[0] for r in arranged];perm=[r[1] for r in arranged]\n                        values,t,stats=f.eval(b.prep(payload))','values,t,stats=f.eval(b.prep(current),ordered=True)\n                        perm=f.last_permutations')
# Decode one flat array once instead of repeatedly copying it for each row.
replace('self.last_permutations=[list(permutation)[o[i]:o[i+1]] if ordered else list(range(o[i+1]-o[i])) for i in range(f)]','flat=list(permutation)\n        self.last_permutations=[flat[o[i]:o[i+1]] if ordered else list(range(o[i+1]-o[i])) for i in range(f)]')
dst=W/"fast_run.py"
with dst.open("x",encoding="utf8") as out:out.write(s)
with (W/"fast_stats.py").open("x",encoding="utf8") as out:out.write('from pathlib import Path\nfrom frontier_stats import analyze\nif __name__=="__main__":\n import sys\n analyze(Path(sys.argv[1]))\n')
with (W/"FAST_HARNESS_DERIVATION.json").open("x",encoding="utf8") as out:json.dump(dict(source=str(src),source_sha256=pinned,target=str(dst),target_sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),replacements=changes),out,indent=2)
print("Derived",len(changes),"explicit substitutions")

