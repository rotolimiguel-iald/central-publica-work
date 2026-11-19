"""Close operational records only after the distinct reviewer has accepted verification."""
from pathlib import Path
from datetime import datetime,timezone
import json,subprocess
import mission as m
W=m.W;Q=W.parent/'scientific_memory_sync_20261113_v411'
def read(p):return json.loads(Path(p).read_bytes())
def run(args):
    p=subprocess.run([m.PY,'-B','-X','utf8',*map(str,args)],capture_output=True)
    if p.returncode:raise RuntimeError(p.stderr.decode('utf-8','replace')[:1500]+p.stdout.decode('utf-8','replace')[:1500])
    return {'returncode':p.returncode,'stdout':p.stdout.decode('utf-8','replace')}
p=m.project();assert p['projection']['tetelestai'] and not p['projection']['active']
assert all(t['status']=='satisfied' and t['reviewed_by']!=t['submitted_by'] for t in p['projection']['settled'])
technical=read(W/'DELIVERY.json');v=read(W/'INSTALLED_VERIFICATION.json')
out={'status':'DELIVERED_AND_INDEPENDENTLY_REVIEWED','release':'v411','identity':v['identity'],'technical':m.evidence(W/'DELIVERY.json'),'final_review':m.evidence(W/'review/VERIFY_REVIEW_FINAL.json'),'acceptance':m.evidence(W/'review/VERIFY_ACCEPT_FINAL.json'),'queue_acceptance':m.evidence(Q/'ACTIVATION_INDEPENDENT_ACCEPT.json'),'mission_revision':p['receipt']['revision'],'availability':technical['availability'],'limits':technical['limits'],'timestamp':datetime.now(timezone.utc).isoformat()}
m.write_new(W/'FINAL_DELIVERY.json',out)
route={'tipo':'ROTA','rota_id':'app.release.v411','dominio':'INFRA_APP_IALD','titulo':'App, JEV e memória documental v411 ativados','pergunta':'A v411 publicada pode ser instalada preservando o runtime e o acervo anterior?','dados':['Fontes científicas publicadas e custodiadas v411','Recibos técnicos e revisão independente'],'metodo':'Atualizador data-only R4, plano por hash, CAS/backup, fila ociosa e reinício somente8082; snapshot documental da fila verificado integralmente.','resultado':f"App {v['files']} destinos, {len(v['documents_recovered'])} documentos, {v['units']} unidades; fila 34987 trechos em13documentos. HTTP200 e boot v411 conferidos.",'veredito':'DELIVERED_AND_INDEPENDENTLY_REVIEWED','estatuto':'REAL','status':'EXAMINADA','olhou_dados':False,'defeito':'L1 de reprodução automática de qualificadores futuros registrado nas lições; não é geração live ou teste de aparelho.','nao_refazer':'Versão instalada e geração da fila já encerradas; não repetir COUNT/ativação.','proximo_passo':'Usar v411 em nova conversa; próxima release passa por revisão distinta e preservação de ressalvas.','onde':str(W),'artefatos':[str(W/'FINAL_DELIVERY.json'),str(W/'LICOES_v411.md'),str(Q/'DELIVERY_TECHNICAL_R1.json')],'refs':[],'nota':'Empacotamento não executou um.py/Lean nem alterou kernel/gate.'}
m.write_new(W/'ROUTE.json',route)
m.write_new(W/'ROUTE_RECEIPT.json',run([r'C:\IALD\MAPA_DE_ROTAS\rotas.py','registrar',W/'ROUTE.json','--quem',m.ACTOR]))
report='\n'.join(['# ORDEM_013 — entrega operacional v411 — 13/11/2026',
'[REAL] App/JEV v411 ativos; catálogo, fonte publicada/custodiada e contrato literal conferidos.',
f"Programa SHA256: {v['identity']['source_sha256']}",
'1.808 destinos instalados; 18 documentos integrais recuperáveis e 1.142 unidades indexadas.',
'Fila científica v411 CURRENT: 13 documentos/34.987 trechos; 20 releases anteriores preservadas.',
'Revisões independentes e aceites ACOM concluídos; backup/CAS e reinício somente filho web8082 autorizados pelo operador.',
'HTTP200 local/público e boot v411 conferidos; nenhuma geração paga, execução de um.py/Lean ou nova build mobile.',
'Torre/JEV v411 conferidos; item separado de relógio agendado DEFASADO preservado. L1 de qualificação futura consta nas lições.',
'Recibo: '+str(W/'FINAL_DELIVERY.json'),
'Instalação: '+str(W/'INSTALLED_VERIFICATION.json'),
'Fila: '+str(Q/'DELIVERY_TECHNICAL_R1.json'),
'A custódia/gerência confere C21 por seus próprios critérios; este recibo não autoaprova o gate científico.'])+'\n'
m.write_new(W.parent/'custodia_v411_13nov/RELATORIO_20261113.md',report.encode())
result={'ordem':'013','estado':'cumprida','executor':m.ACTOR,'escopo':'Atualização operacional do app/JEV e memória documental v411; não validação científica nova','entrega':m.evidence(W/'FINAL_DELIVERY.json'),'instalacao':m.evidence(W/'INSTALLED_VERIFICATION.json'),'relatorio':m.evidence(W.parent/'custodia_v411_13nov/RELATORIO_20261113.md')}
m.write_new(Path(r'C:\IALD\TUNEL_CLAUDE_APP\RESULTADOS\013_RESULTADO.json'),result)
m.write_new(W/'BOARD_DELIVERY.json',run([r'C:\IALD\PROGRAMA_IALD\iald.py','avancar',m.UNIT,'--quem',m.ACTOR,'--status','ENTREGUE','--evidencia',W/'FINAL_DELIVERY.json','--nota','v411 instalada, verificada e revisada; somente servidor, sem nova build mobile.']))
state=m.call({'operation':'project','reference':str(m.REF)},False)
sources=[{'kind':'artifact','ref':str(W/'FINAL_DELIVERY.json'),'sha256':m.evidence(W/'FINAL_DELIVERY.json')['sha256']}]
changes={'records':[{'id':'v411-final-technical-delivery','kind':'fact','statute':'REAL','sources':sources,'text':'v411 ativa no app/JEV e fila científica. Revisão independente aceita; HTTP200 e recuperação integral documental verificados. Código/interface preservados. Nenhuma geração paga, execução científica ou nova build. Ressalvas e limites constam no recibo final; não repetir ativações encerradas.'}],'flow':{'phase':'delivered','next_action':'Entrega concluída; uso pelo operador em nova conversa. Revalidar fontes e revisão antes de uma futura release.'}}
r=m.call({'operation':'transition','reference':str(m.REF),'actor':{'id':m.ACTOR,'kind':'agent'},'expected_revision':state['receipt']['revision'],'event_id':'v411-final-delivery-recorded','changes':changes},False)
m.write_new(W/'FINAL_MEMORY_TRANSITION.json',r)
m.write_new(W/'FINAL_MEMORY_VERIFY.json',m.call({'operation':'verify','reference':str(m.REF)},False))
pin=m.evidence(W/'FINAL_DELIVERY.json')
deposit=f'''---
quem: codex-app
casa: IALD Nativa
tipo: project
estatuto: REAL
alvo_sugerido: app-iald-mobile.md
fontes:
  - {pin['path']} sha256:{pin['sha256']}
---
v411 ativa no app/JEV e na fila científica, após aceite humano específico e revisão independente. Data-only R4:18 documentos integrais recuperáveis/1142unidades; fila13documentos/34987trechos e20releases anteriores preservadas. Catálogo e contrato literal jev_control_v411.json alinhados; kernel e fontes originais intactos. Reiniciado somente filho web8082 sob o mesmo supervisor; HTTP200 local/público e boot v411 conferidos. Sem nova geração paga, ciência executada ou build mobile; web/iOS/Android usam o backend atualizado.
Negativos iniciais preservados: vínculos/alias corrigidos emR2; COUNT DNS recusado antes de conexão, quatro COUNT posteriores concluídos; fixture nativo120k inadequado, corrigido para20k e admitido no escopo sintético declarado. L1 em LICOES_v411.md: futuras releases precisam reproduzir qualificadores verbatim e vínculos sob revisão real. Relógio da Torre continua DEFASADO, fora da Ordem013. Fonte integral não significa tudo residente em cada chamada, nem pesos alterados.
Recibo ORDEM013 publicado no túnel e na pasta da custódia; Mapa app.release.v411 e ACOM próprios atualizados. Disponibilidade física não testada. A gerência promove este depósito e confere C21 por seus próprios critérios; não se autoatribui esse aceite.
'''
m.write_new(W/'MEMORY_DEPOSIT.md',deposit.encode())
print(json.dumps({'status':out['status'],'memory_revision':r['revision'],'receipt':str(W/'FINAL_DELIVERY.json')}))
