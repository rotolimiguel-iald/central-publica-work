"""Read and pin source scope; no scientific execution or production mutations."""
import json, hashlib, ast
from pathlib import Path
from session_ops import W,save
def pin(p):
    b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
source=Path(r'C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json')
estado=Path(r'C:\IALD\Artigo\the_boundary\ESTADO_ATUAL.md')
core=json.loads(source.read_bytes())['core'];record=core['h0dn_bg1_v411']
text=estado.read_text(encoding='utf-8');lines=text.splitlines()
start=next(i for i,l in enumerate(lines) if l.startswith('## The H0DN × BG1 test: the seven reservations'))
end=next(i for i in range(start+1,len(lines)) if lines[i].startswith('## '))
assert len(record['ressalvas_secao8'])==7
assert all(s in text for s in record['ressalvas_secao8'])
assert all(s in text for s in record['o_que_o_teste_nao_decide'])
pair=[{'line':i+1,'verbatim':l} for i,l in enumerate(lines) if '6.11' in l]
assert pair and all('4.38' in x['verbatim'] for x in pair)
assert format(record['values']['primario']['z_null'],'.2f')=='6.11'
assert format(record['values']['cefeidas_livres']['z_null'],'.2f')=='4.38'
save('H0DN_SCOPE.json',{'status':'SOURCE_PRESERVATION_VERIFIED_NOT_NEW_SCIENCE','core_source':pin(source),'json_pointer':'/core/h0dn_bg1_v411','public_source':pin(estado),'paired_source_items':pair,'reservations_section':{'first_line':start+1,'last_line':end,'verbatim':'\n'.join(lines[start:end])},'ressalvas_secao8':record['ressalvas_secao8'],'o_que_o_teste_nao_decide':record['o_que_o_teste_nao_decide'],'scope_verbatim':record['scope'],'pair_values_from_source':{k:record['values'][k] for k in ('primario','cefeidas_livres')},'consumer_requirement':'Toda apresentação do primário deve conservar no mesmo item as Cefeidas livres, modelo publicado, retrodição não cega e caminho às sete ressalvas. Indexação e recuperação parcial não garantem sozinhas a composição de toda resposta futura. Este arquivo é evidência lateral, não um 14º documento do catálogo.'})
paths=[W/'stage_v411.py',W.parent/'scientific_memory_sync_20261013'/'scientific_memory_sync.py',Path(r'C:\IALD\Central de Patentes\Chatgpt\IALD_ORQUESTRACAO_20260923\iald_orchestrator\canonical_memory.py')]
comparisons=[]
for p in paths:
    t=p.read_text(encoding='utf-8');tree=ast.parse(t)
    comparisons.extend({'path':str(p),'line':n.lineno,'code':ast.get_source_segment(t,n)} for n in ast.walk(tree) if isinstance(n,(ast.Compare,ast.Assert)))
save('NO_NEW_LEAN_AUDIT.json',{'status':'NO_POSITIVE_NEW_LEAN_ASSUMPTION_FOUND','method':'Leitura estática do helper, staging e canonical_memory build/load/prepare; inventário AST das comparações/asserts para revisão. Nenhuma guarda alterada.','files':[pin(p) for p in paths],'comparisons':comparisons,'source_order':pin(W.parent/'custodia_v411_13nov'/'ORDEM_013_release_v411_do_app.md'),'scope':'v411 sem módulo novo conforme fonte; empacotamento não exige delta positivo; não houve compilação Lean.'})
print('H0DN scope: seven reservations and paired values verified; static pipeline audit saved')
