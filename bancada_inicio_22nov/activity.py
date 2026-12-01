from pathlib import Path
import json, sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W.parent/'iald_v413_20261121'))
import mission as m
m.W,m.REF,m.ACTOR,m.UNIT=W,W/'SESSION_REFERENCE.json','codex-bancada-inicio-22nov','F9.BANCADA_INICIO_20261122'
TASK='startup'
def act(operation,**kw): return m.act(operation,actor=m.ACTOR,**kw)
def check():
    p=m.project(); t=next(x for x in p['projection']['active'] if x['id']==TASK)
    return act('check',task_id=TASK,lease_id=t['lease']['id'])
if __name__=='__main__':
    if sys.argv[-1]=='init':
        payload=m.read(W/'INIT_REQUEST.json')
        payload['write_reference']=str(m.REF)
        r=m.call(payload,mission=False)
        print(json.dumps({'source_verified':r['source_verified'],'reference':str(m.REF)}))
        p=m.call({'operation':'project','reference':str(m.REF)},mission=False)
        print(json.dumps({'session_receipt':p.get('receipt')}))
        r=m.call({'operation':'configure','reference':str(m.REF),'actor':{'id':m.ACTOR,'kind':'agent'},'expected_revision':p['receipt']['revision'],'event_id':'startup-22nov-configure','requirements':[{'id':TASK,'criterion':'Diagnóstico no Agendador Limited/pythonw; partida a frio e idempotência isoladas com sobrevivência do filho; patch mínimo instalado com backup/pinos sem parar servidor; limpeza exata da tarefa temporária; logon físico explicitamente pendente.','depends_on':[]}],'sources':[m.evidence(W/'ORDEM_001_GERENCIA.md')]})
        print(json.dumps(act('claim',task_id=TASK,lease_seconds=43200,event_id='startup-22nov-claim')))
        unit=[{'id':m.UNIT,'frente':'F9','titulo':'Reparo de início da Bancada no Agendador Windows','status':'PRONTA','criterio':'Partida a frio e idempotência em fixture Limited/pythonw; patch mínimo sem reinício da Bancada viva; evidência e limite de logon explícitos.','dependencias':[],'gates':[],'fonte':str(W/'ORDEM_001_GERENCIA.md')}]
        m.write_new(W/'UNIT.json',unit)
    else: print(json.dumps(check()))
