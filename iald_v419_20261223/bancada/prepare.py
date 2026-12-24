from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from benchlib import *

# Only copies pinned inputs and checks the previous and current runs offline.
current=project()
live=context()
ev=board()
receipts=bn()
check(not ev['sync'] and not any(item['found'] for item in receipts.values()),'new event or receipt')
progs=tools()
rec=read(V/'RECIBO_HANDOFF_v419.json')
mp=read(M)
check(rec['instalacao']['arquivo']==M.name and rec['instalacao']['sha16']==sha(M)[:16] and mp['estado']=='APLICADO' and mp['ensaio'] is False,'installation identity')
check(sha(N/'HANDOFF_v419_CUSTODIA.md')==rec['handoff_sha256'],'handoff')
check(mp['base']=='v418' and mp['versao']=='v419' and Path(mp['rodada']['pasta'])==Q and mp['rodada']['rc_final']==0,'run')
check(sha(mp['rodada']['registro_lancador'])==mp['rodada']['registro_lancador_sha256'],'launch record')
snap=Y.parent/'snap_producao_v415.py'
verify(read(P/'PINOS_BN_v418.json')['inventario'])
check(sha(snap)==read(P/'PINOS_BN_v418.json')['inventario']['sha256'],'snapshot')
for p in read(P/'T17_INPUT.json')['pins'][:4]:verify(p)
check(not (F/'PRECHECK.json').exists(),'already started')
write('PRECHECK.json',dict(mission=current,board=ev,bn=receipts,production=pin(L/'canonical_contracts.json'),installation=pin(M),pre=mp['pino_recibo_pre_selo'],mode='offline only',post_seal_started=False))
run('antes',PY+[snap,'antes',F])
base.mkdir()
for name in ('um.py','um_absoluto_selo.json','um_absoluto.json','tgl_kernel_proof_manifest.json'):
    row=mp['backups'][name]
    src=Path(row['backup'])
    check(src.parent==N and src.name.startswith(name+'.bak_') and sha(src)==row['sha256'],name)
    write(base/name,src.read_bytes())
    check(sha(base/name)==row['sha256'],name)
old=read(base/'tgl_kernel_proof_manifest.json')['formal_files_sha256']
audit=P/'kernel/arvore_so_fontes_bn/TGL/Audit.lean'
check(sha(audit)==old['TGL/Audit.lean'],'previous Audit')
write(base/'Audit.lean',audit.read_bytes())
for root,version in [(base,'v418'),(N,'v419'),(Q,'v419')]:
    seal=read(root/'um_absoluto_selo.json')
    check(seal['um_version']==version,version)
    for file in ['um.py','um_absoluto.json','tgl_kernel_proof_manifest.json']:
        check(sha(root/file)==seal['sha256'][file],file)
check(sha(N/'um_absoluto_selo.json')==mp['rodada']['selo_sha256']==sha(Q/'um_absoluto_selo.json'),'seal')
cand=V/'CANDIDATO_v419.json'
check(read(cand)['base_sha256']==sha(base/'um.py') and read(cand)['sha256']==sha(N/'um.py')==mp['candidato']['um_py_sha256'],'candidate')
man=read(N/'tgl_kernel_proof_manifest.json')['formal_files_sha256']
paths=[F/'kernel/arvore_so_fontes_bn'/name for name in man]
check(all(p.is_relative_to(F/'kernel/arvore_so_fontes_bn') and '..' not in p.parts for p in paths),'output paths')
max_length=max(len(str(p)) for p in paths)
check(max_length<260,'long output path')
cmd=PY+[str(Y),'--versao','v419','--rodada',str(Q),'--anterior-dir',str(base),'--audit-anterior',str(base/'Audit.lean'),'--candidato-json',str(cand),'--saida-dir',str(F)]
inputs=[Y,Y.parent/'delta_bn_v415.py',Y.parent/'util_bn_v415.py',Path(progs['esboco_R3_7']['path']),M,cand,V/'PEDRAS_PRS_v419.json',Q/'tgl_kernel_build_capture.txt',Q/'tgl_kernel_audit_capture.txt',*sorted(base.iterdir()),N/'um.py',N/'um_absoluto_selo.json',N/'um_absoluto.json',N/'tgl_kernel_proof_manifest.json',Path(mp['rodada']['registro_lancador'])]
write('T17_INPUT.json',dict(command=cmd,pins=[pin(f) for f in inputs],short_path_max=max_length,scope='Offline consistency check only. The generator compares with the previous sealed manifest in memory. No historical pre-seal receipt.'))
check(all(not (F/k).exists() for k in ('kernel','vinculo','T17.log')),'T17 output already exists')
run('T17',cmd)

