from pathlib import Path
import os, sys, json, hashlib
W,N=map(Path,sys.argv[1:3])
work=W.parent
F=W/'bancada'
S=work/'cadeia_de_selo/v418'
A=work/'iald_v417_20261214/bancada/insumos'
D=A.parent/'R3_8'
B=D/'PRE418'
O=work/'bancada_vinculo_12out'
L=Path('C:/IALD/Bancada_Um')
E=S.parent/'v415/bancada'
Y=E/'gerar_kernel_recibo_e_criterios_v415.py'
U=work/'iald_v416_20261201/bancada/R2/insumos/PINOS_PREPARACAO_v416.json'
R=O/'R3_7/sincronizar_bancada.py'
M=S/'APLICADO_AO_CANONICO_20261217_055240.json'
P=S/'PINO_RECIBO_PRE_SELO_v418.json'
Q=Path('C:/t/k418/rodada')
events=Path('C:/IALD/PROGRAMA_IALD/eventos.jsonl')
def read(p): return json.loads(Path(p).read_bytes())
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def pin(p): return dict(path=str(p),sha256=sha(p),bytes=Path(p).stat().st_size)
def check(ok,msg):
    if not ok: raise RuntimeError(msg)
def write(p,data):
    check(F in p.parents and p.resolve()==p and not p.exists(),str(p))
    raw=data if isinstance(data,bytes) else (json.dumps(data,indent=2,ensure_ascii=False)+'\n').encode('utf8')
    with p.with_suffix(p.suffix+'.tmp').open('xb') as f: f.write(raw)
    tmp=Path(f.name)
    check(tmp.read_bytes()==raw,str(p))
    tmp.rename(p)

import collections, importlib.util, subprocess
check(Path(__file__).resolve().parent==F and F.resolve()==F,'workspace')
base=F/'base_v417'
pre=read(P)
ins=read(M)
prev=S.parent/'v417'
candidate=S/'CANDIDATO_v418.json'
catalog=S/'PEDRAS_PRS_v418.json'
ref=D/'t17/references.json'
decision=read(B/'ACEITE.json')['dados']
check(sha(decision['fala'])==decision['sha256'],'decision')
for a in read(F/'T17_INPUT.json')['pins']: check(sha(a['path'])==a['sha256'],a['path'])
for a in read(U)['tools'].values(): check(sha(a['path'])==a['sha256'],a['path'])
check(sha(ins['rodada']['registro_lancador'])==ins['rodada']['registro_lancador_sha256'],'run')
c=read(candidate)
check(c['base_sha256']==sha(base/'um.py') and c['sha256']==sha(N/'um.py') and c['n_terceiros']==c['novas_de_terceiros']==0,'delta')
check(c['pedras_v418_sha256']==sha(catalog),'catalog')
for root,version in [(base,'v417'),(N,'v418')]:
 seal=read(root/'um_absoluto_selo.json')
 check(seal['um_version']==version,version)
 for f in ['um.py','um_absoluto.json','tgl_kernel_proof_manifest.json']:
  check(sha(root/f)==seal['sha256'][f],f)
old=read(base/'tgl_kernel_proof_manifest.json')['formal_files_sha256']
man=read(N/'tgl_kernel_proof_manifest.json')
new=man['formal_files_sha256']
check(c['hash_formal_previsto']==man['formal_source_hash'],'formal source hash')
check(not old.keys()-new.keys() and {k for k in old if old[k]!=new[k]}=={'TGLExt.lean'},'unexpected removal/change')
for name,digest in new.items():
 check('..' not in Path(name).parts and not Path(name).anchor,'path')
 check(sha(N/'tgl_kernel'/name)==sha(Q/'tgl_kernel'/name)==sha(F/'kernel/arvore_so_fontes_bn'/name)==digest,name)
adds=read(catalog)['pedras']
check(len(adds)==len(new.keys()-old.keys()) and set(row['rel'] for row in adds)==new.keys()-old.keys(),'new modules')
check(set(c['pedras'])=={row['modulo'] for row in adds},'house candidate')
for row in adds:
 source=Path(row['fonte_congelada'])
 check(S in source.resolve().parents and sha(source)==row['sha256_congelada'] and new[row['rel']]==row['sha256_limpa'],row['rel'])
check(sha(read(catalog)['gerencia']['manifesto'])==read(catalog)['gerencia']['sha256'],'management')
# Strictly use offline library provenance readers, never the R3.8 installer or a waiver.
k=D/'sincronizar_bancada.py'
check(sha(k)==read(next(D.glob('DERIVACAO_*.json')))['candidata']['sha256'],'provenance reader')
spec=importlib.util.spec_from_file_location('offline_provenance',k)
v=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
for name,h in read(ref)['sources'].items():
 check(sha(prev/name)==h,name)
def index(root):
 return v._t17_literal((root/'um.py').read_text(encoding='utf8'),'_V417_THIRD_PARTY')
idx=index(N)
check(idx==index(base),'inherited library')
core=read(N/'um_absoluto.json')['core']
external,expected=v._t17_index(seal,core,idx,new)
check(all(new[x]==old[x] for x in external),'library change')
blobs=v._t17_git(idx)
for row in idx['files']:
 v._t17_bytes((N/'tgl_kernel'/row[0]).read_bytes(),blobs[row[3]],idx,row,new[row[0]])
kf=core['kernel_formalization']
for name in ('build','audit'):
 raw=(Q/('tgl_kernel_'+name+'_capture.txt')).read_bytes()
 check(raw==(F/'kernel/logs_rodada_v418'/('tgl_kernel_'+name+'_capture_v418.txt')).read_bytes(),'capture')
 text=v._t17_stdout(raw,man[name+'_stdout_sha256'],name)
sources,totals=v._t17_audit(text,kf,external,expected)
check(kf['axiom_report']==man['axiom_report'] and kf['formal_files_sha256']==new,'core')
check(not (external & (new.keys()-old.keys())),'third-party additions')
obj=dict(status='PASS', provenance=expected, audit=totals, before=len(old),after=len(new),added=len(adds),
         origins=collections.Counter(row['origem'] for row in adds),modified=['TGLExt.lean'],removed=[],third_party_delta=[],
         exception_used=False,reader_only=pin(k),sources=[pin(p) for p in [M,P,decision['fala'],candidate,catalog,ref,prev/'PEDRAS_v417.json',
         prev/'MANIFESTO_FONTES_v417.json',N/'um_absoluto_selo.json',N/'tgl_kernel_proof_manifest.json',N/'um.py',N/'um_absoluto.json']])
write(F/'DELTA.json',obj)
print('delta',obj['added'],obj['origins'],expected,totals,flush=True)
