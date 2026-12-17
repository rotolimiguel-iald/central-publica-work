"""Bounded independent GPU check, no listener and no model calls."""
import time,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'stage'))
import iald_pilot_resources as guard
import iald_pilot_cnf as sim
base=guard.status()
n=20
clauses=[[1,-1],[-3],[20]]
ref=sim.run(n,clauses)
assert ref['models']==262144
result={'sample':base,'cpu_ms':ref['elapsed_ms'],'counts':[ref['models']],'admitted':base['gpu_admission']=='profiling_only','promote':False}
if result['admitted']:
    t=time.perf_counter()
    import torch
    assert '5090' in torch.cuda.get_device_name(0)
    torch.cuda.set_per_process_memory_fraction(0.01,0)
    times=[]
    for i in range(4):
        t0=time.perf_counter()
        x=torch.arange(1<<n,dtype=torch.int32,device='cuda')
        tally=torch.zeros_like(x)
        for clause in clauses:
            ok=torch.zeros_like(x,dtype=torch.bool)
            for v in clause:ok|=(((x>>(abs(v)-1))&1)==(v>0))
            tally+=~ok
        value=(tally==0).sum().item()
        assert value==ref['models']
        result['counts'].append(int(value))
        times.append((time.perf_counter()-t0)*1000)
        if not i:result['cold_ms']=(time.perf_counter()-t)*1000
    result['kernel_and_transfer_ms']=times
    result['peak_allocated_bytes']=torch.cuda.max_memory_allocated()
    result['note']='GPU count only, excludes independent checks and ANF; no speedup claim'
print(json.dumps(result))
