"""Paired, exact local GPU experiment. Freeze before run; never alters production."""
from pathlib import Path
import argparse, hashlib, importlib.util, json, math, os, random, statistics, sys, time
from datetime import datetime, timezone
import urllib.request
W=Path(__file__).resolve().parent
SEED=413102431
COMPILED_SHARED_RESERVE=1024*4080

def pin(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return json.loads(Path(p).read_bytes())
def write(p,x):
 raw=(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 t=p.with_name(p.name+'.tmp')
 with t.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
 if t.read_bytes()!=raw:raise RuntimeError('Receipt bytes differ')
 t.rename(p)
def load_module(path):
 spec=importlib.util.spec_from_file_location('expanded_sat_reader',path)
 mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
 return mod
def http(route):
 op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
 with op.open('http://127.0.0.1:18777/api/'+route,timeout=10) as r:return json.load(r)
def cases():
 out={r['id']:r for r in read(W/'corpus/CASES.json')['cases']}
 out.update({'n0/empty':dict(id='n0/empty',n=0,clauses=[],K=1,j=4,timed=False),
             'n0/unsat':dict(id='n0/unsat',n=0,clauses=[[]],K=0,j=0,timed=False)})
 return out
class SafetyStop(RuntimeError):pass
def request_bound(mod,forms):
 return mod._request_bound(len(forms),sum(len(f['clauses']) for f in forms),sum(len(c) for f in forms for c in f['clauses']))
def freeze(module):
 rs=cases();rng=random.Random(SEED);configs=[]
 for n in (24,25,26,28,30,31):
  pool=[k for k,v in rs.items() if v['n']==n and v.get('timed')]
  if len(pool)<16:raise RuntimeError('Insufficient distinct timed cases')
  for size in (64,128,256,512,1024):
   configs.append(dict(key=f'batch_n{n}_{size}',n=n,batch=size,comparison='batch',pool=pool))
  configs.append(dict(key=f'BC_n{n}',n=n,batch=1,comparison='BC',pool=pool))
 for cfg in configs:
  order=['AB','BA']*10;rng.shuffle(order);schedule=[]
  for i in range(20):
   # Paired inputs are identical; order and label variants vary deterministically.
   pool=cfg['pool'].copy();rng.shuffle(pool)
   ids=(pool*((cfg['batch']+len(pool)-1)//len(pool)))[:cfg['batch']]
   if cfg['comparison']=='BC':ids=[cfg['pool'][(i*cfg['batch']+k)%len(cfg['pool'])] for k in range(cfg['batch'])]
   rng.shuffle(ids);schedule.append(dict(index=i,order=order[i],ids=ids))
  cfg['pairs']=schedule
 rng.shuffle(configs)
 mod=load_module(module)
 sources=[Path(module),Path(__file__),W/'corpus/CASES.json',*sorted((W/'corpus').glob('*.py')),*sorted((W/'cuda').glob('*.cu')),*sorted((W/'cuda').glob('*.h'))]
 sources += [mod.ROOT/n for n in ('batch_reader.dll','frontier_fast.dll','config.json')]
 receipt=http('contratos');act=http('atividades')
 if receipt.get('canonical_version')!='v413' or not receipt.get('ok') or not act.get('idle') or act.get('quiescing'):raise RuntimeError('Scientific identity or idle gate')
 bound=[]
 for cfg in configs:
  maxima={mode:dict(device=0,host=0,shared=0) for mode in ('B','C')};max_request=0;max_visits=0
  for pair in cfg['pairs']:
   forms=[dict(n=rs[k]['n'],clauses=rs[k]['clauses']) for k in pair['ids']]
   rows,_,_=mod._normalize(dict(formulas=forms),'C')
   if sum(r.terms for r in rows)>mod.MAX_C_TERMS:raise RuntimeError('C work exceeds admission')
   max_visits=max(max_visits,sum((1<<r.n)*max(1,len(r.masks)) for r in rows))
   max_request=max(max_request,request_bound(mod,forms))
   for mode in (('B','C') if cfg['comparison']=='BC' else ('C',)):
    a=mod._allocation(mode,rows)
    for key in maxima[mode]:maxima[mode][key]=max(maxima[mode][key],getattr(a,key))
  bytes_C=sum(maxima['C'].values());bytes_B=sum(maxima['B'].values())
  cfg['admission']='SKIPPED_B_WORK_LIMIT' if cfg['comparison']=='BC' and max_visits>mod.MAX_B_VISITS else 'ADMITTED'
  cfg['request_bound']=max_request
  if bytes_C+bytes_B>mod.BUDGET:raise RuntimeError('Combined benchmark allocation exceeds512MiB')
  if bytes_C+bytes_B+max_request+COMPILED_SHARED_RESERVE>mod.BUDGET:raise RuntimeError('Request plus retained benchmark arenas exceeds512MiB')
  bound.append(dict(key=cfg['key'],C_bytes=bytes_C,B_bytes=bytes_B,request_bound=max_request,compiled_shared_reserve=COMPILED_SHARED_RESERVE,max_B_visits=max_visits))
 result=dict(seed=SEED,module=str(module),pins={str(p):pin(p) for p in sources},configs=configs,bounds=bound,canonical=receipt,
 guards=dict(max_kernel_ms=500,max_call_seconds=90,max_total_seconds=1800,min_free_bytes=2<<30,max_temp_c=80,own_combined_bytes=512<<20),
 criterion=dict(pairs=20,min_median_gain=.10,min_ci95_gain=.10,min_positive_pairs=19,p95_ratio_max=1.05),
 scope='Exact integer finite CNF counting; no change of v413 scientific source, firmware or clocks.',
 primary='Full request: input normalization, host packing, guards, CUDA, transfer and result validation; excludes HTTP and LLM.',
 batch_baseline='Identical formulas processed by C in chunks of64; candidate one contiguous batch.',
 BC_baseline='Exact B vs C on bounded microbatches; unbounded enumeration is not attempted.',
 safety='A completed warmup >500ms kernel is recorded and that configuration is skipped; no silent discarded negative.',
 hypothesis='A negative is a measured implementation boundary, not a test of the physical theory.')
 write(W/'FROZEN.json',result);print('Frozen',len(configs),'configs',pin(W/'FROZEN.json'))

def run():
 plan=read(W/'FROZEN.json')
 for p,h in plan['pins'].items():
  if pin(p)!=h:raise RuntimeError('Frozen source changed: '+p)
 rs=cases();mod=load_module(plan['module']);beta=http('contratos')['alpha']*math.sqrt(math.e)
 if not http('atividades').get('idle'):raise RuntimeError('Bancada busy')
 sink=(W/'TIMINGS.jsonl').open('x',encoding='utf8')
 def emit(x):sink.write(json.dumps(x,ensure_ascii=False,allow_nan=False)+'\n');sink.flush();os.fsync(sink.fileno())
 readers={a:mod.Reader() for a in ('B','C')}
 def shutdown():
  for r in readers.values():
   r.close()
   if r.health is not None:r.health.check(r.health.shutdown());r.health=None
 start_run=time.perf_counter()
 def call(ids,mode,chunk):
  forms=[dict(n=rs[k]['n'],clauses=rs[k]['clauses']) for k in ids]
  expected=[rs[k]['j'] for k in ids]
  if time.perf_counter()-start_run>plan['guards']['max_total_seconds']:raise RuntimeError('Total cooperative deadline reached')
  begin=time.perf_counter();rows,_,digest=mod._normalize(dict(formulas=forms),'C')
  # Direct native controls also exercise trivial CNFs, which count() normally shortcuts.
  for row in rows:
   if row.trivial is not None:
    nonempty=[pair for pair in row.masks if pair!=(0,0)]
    row.width,row.terms,row.domain=mod._geometry(row.n,nonempty)
    row.terms+=len(row.masks)-len(nonempty)
  bound=request_bound(mod,forms)
  vals=[];trace=[]
  for at in range(0,len(rows),chunk):
   group=rows[at:at+chunk];alloc=mod._allocation(mode,group,bound)
   own=readers[mode];other=readers['B' if mode=='C' else 'C']
   if max(own.retained,alloc.device)+max(own.host_bytes,alloc.host)+alloc.shared+other.retained+other.host_bytes+bound+COMPILED_SHARED_RESERVE>mod.BUDGET:raise RuntimeError('Combined arena admission exceeded')
   value,detail=readers[mode].evaluate(mode,group,beta,alloc);vals.extend(value);trace.append(detail)
   if value!=expected[at:at+chunk] or any(type(v) is not int or v&3 for v in value):
    emit(dict(kind='count_mismatch',ids=ids[at:at+chunk],actual=value,expected=expected[at:at+chunk],trace=detail));raise RuntimeError('Exact count mismatch in native dispatch')
   if detail['cuda_ms']['kernel']>plan['guards']['max_kernel_ms']:
    emit(dict(kind='safety_stop',ids=ids,mode=mode,offset=at,trace=detail));raise SafetyStop('Completed native dispatch exceeded500ms')
   if time.perf_counter()-begin>plan['guards']['max_call_seconds']:raise RuntimeError('Completed call exceeded cooperative deadline')
  if vals!=expected:raise RuntimeError('Exact count mismatch')
  elapsed=(time.perf_counter()-begin)*1000
  if any(type(v) is not int or v&3 for v in vals):raise RuntimeError('Integer encoding mismatch')
  return dict(request_ms=elapsed,input_sha256=digest,count=len(vals),j_sha256=hashlib.sha256(json.dumps(vals,separators=(',',':')).encode()).hexdigest(),
              kernel_ms=sum(t['cuda_ms']['kernel'] for t in trace),largest_kernel_ms=max(t['cuda_ms']['kernel'] for t in trace),
              max_charge=max(t['memory_bytes']['charge'] for t in trace),calls=len(trace),mode=mode)
 try:
  emit(dict(kind='started',plan_sha256=pin(W/'FROZEN.json'),utc=datetime.now(timezone.utc).isoformat()))
  # All controls and independent references, including upper-bit and zero cases.
  for n in sorted({v['n'] for v in rs.values()}):
   ids=[k for k,v in rs.items() if v['n']==n]
   got=call(ids,'C',64);emit(dict(kind='correctness',ids=ids,result=got))
  shutdown()
  high=[k for k,v in rs.items() if v['n']==25 and v['clauses']==[[25]]]
  if len(high)!=1:raise RuntimeError('Missing upper-bit B control')
  readers={a:mod.Reader() for a in ('B','C')}
  emit(dict(kind='correctness_B',ids=high,result=call(high,'B',1)));shutdown()
  for cfg in plan['configs']:
   if cfg['admission']!='ADMITTED':
    emit(dict(kind='skipped',key=cfg['key'],reason=cfg['admission']));continue
   if not http('atividades').get('idle'):raise RuntimeError('Concurrent Bancada request detected')
   readers={a:mod.Reader() for a in ('B','C')}
   arms={'A':('B',cfg['batch']) if cfg['comparison']=='BC' else ('C',64),'B':('C',cfg['batch'])}
   warms={}
   try:
    for arm in ('B','A'):
     mode,size=arms[arm];warms[arm]=call(cfg['pairs'][0]['ids'],mode,size)
   except SafetyStop:
    emit(dict(kind='skipped',key=cfg['key'],reason='Warmup safety stop'));shutdown();continue
   emit(dict(kind='warmup',key=cfg['key'],arms=warms))
   if any(v['largest_kernel_ms']>plan['guards']['max_kernel_ms'] for v in warms.values()):
    emit(dict(kind='skipped',key=cfg['key'],reason='Safety kernel time exceeded'));shutdown();continue
   try:
    for pair in cfg['pairs']:
     measured={}
     for arm in pair['order']:
      mode,size=arms[arm];measured[arm]=call(pair['ids'],mode,size)
     if measured['A']['j_sha256']!=measured['B']['j_sha256'] or measured['A']['input_sha256']!=measured['B']['input_sha256']:raise RuntimeError('Pair mismatch')
     emit(dict(kind='paired',key=cfg['key'],index=pair['index'],order=pair['order'],ids=pair['ids'],arms=measured))
   except SafetyStop:
    emit(dict(kind='skipped',key=cfg['key'],reason='Paired native safety stop'))
   shutdown();print('Completed',cfg['key'],flush=True)
  emit(dict(kind='finished',utc=datetime.now(timezone.utc).isoformat()))
 except BaseException as exc:
  emit(dict(kind='failed',error_type=type(exc).__name__,error=str(exc)));raise
 finally:shutdown();sink.close()

def percentile(values,q):
 v=sorted(values);p=(len(v)-1)*q;i=int(p);return v[i]+(v[min(i+1,len(v)-1)]-v[i])*(p-i)
def analyze():
 plan=read(W/'FROZEN.json');raw=[json.loads(l) for l in (W/'TIMINGS.jsonl').read_text(encoding='utf8').splitlines()]
 if raw[0]['kind']!='started' or raw[0]['plan_sha256']!=pin(W/'FROZEN.json') or raw[-1]['kind']!='finished' or any(r['kind']=='failed' for r in raw):raise RuntimeError('Incomplete or unbound experiment')
 for p,h in plan['pins'].items():
  if pin(p)!=h:raise RuntimeError('Frozen source changed')
 rs=cases();seen=[]
 def verify(ids,r):
  vals=[rs[k]['j'] for k in ids];forms=[dict(n=rs[k]['n'],clauses=rs[k]['clauses']) for k in ids]
  if r['count']!=len(ids) or r['j_sha256']!=hashlib.sha256(json.dumps(vals,separators=(',',':')).encode()).hexdigest():raise RuntimeError('Result/oracle identity mismatch')
  if r['input_sha256']!=hashlib.sha256(json.dumps(forms,sort_keys=True,separators=(',',':')).encode('ascii')).hexdigest():raise RuntimeError('Input identity mismatch')
 for r in raw:
  if r['kind']=='correctness':verify(r['ids'],r['result']);seen+=r['ids']
 if sorted(seen)!=sorted(rs):raise RuntimeError('Missing or duplicate exact controls')
 bc=[r for r in raw if r['kind']=='correctness_B']
 if len(bc)!=1:raise RuntimeError('Missing upper-bit B control')
 verify(bc[0]['ids'],bc[0]['result'])
 result={};rng=random.Random(SEED)
 for cfg in plan['configs']:
  rows=[r for r in raw if r.get('key')==cfg['key'] and r['kind']=='paired']
  skips=[r for r in raw if r.get('key')==cfg['key'] and r['kind']=='skipped']
  if skips:result[cfg['key']]=dict(status='SKIPPED_ADMISSION',evidence=skips);continue
  if len(rows)!=20 or [r['index'] for r in rows]!=list(range(20)):raise RuntimeError('Missing pairs')
  warm=[r for r in raw if r.get('key')==cfg['key'] and r['kind']=='warmup']
  if len(warm)!=1:raise RuntimeError('Missing warmup')
  for v in warm[0]['arms'].values():verify(cfg['pairs'][0]['ids'],v)
  for r,p in zip(rows,cfg['pairs']):
   if r['ids']!=p['ids'] or r['order']!=p['order']:raise RuntimeError('Schedule altered')
   for v in r['arms'].values():verify(p['ids'],v)
  a=[r['arms']['A']['request_ms'] for r in rows];b=[r['arms']['B']['request_ms'] for r in rows]
  gains=[1-y/x for x,y in zip(a,b)]
  boots=[statistics.median(rng.choices(gains,k=20)) for _ in range(10000)]
  ci=[percentile(boots,q) for q in (.025,.975)]
  positives=sum(g>0 for g in gains);p95a=percentile(a,.95);p95b=percentile(b,.95)
  passed=statistics.median(gains)>=.10 and ci[0]>=.10 and positives>=19 and p95b<=1.05*p95a
  result[cfg['key']]=dict(status='GAIN' if passed else 'NO_ROBUST_GAIN',n=cfg['n'],batch=cfg['batch'],comparison=cfg['comparison'],
   median_ms=dict(baseline=statistics.median(a),candidate=statistics.median(b)),gain=statistics.median(gains),ci95=ci,positive_pairs=positives,p95_ms=dict(baseline=p95a,candidate=p95b),
   measured_evaluations=40*cfg['batch'],distinct_cases=len({i for r in rows for i in r['ids']}))
 write(W/'RESULT.json',dict(status='MEASURED_EXACT',configs=result,plan_sha256=pin(W/'FROZEN.json'),log_sha256=pin(W/'TIMINGS.jsonl')))
 print(json.dumps(result,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('operation',choices=['freeze','run','analyze']);p.add_argument('--module',type=Path);args=p.parse_args()
 if args.operation=='freeze':freeze(args.module)
 elif args.operation=='run':run()
 else:analyze()
