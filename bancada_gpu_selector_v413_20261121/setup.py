from pathlib import Path
import json,hashlib,uuid,subprocess,sys
W=Path(__file__).resolve().parent
PY=r'C:\Python314\python.exe'
ACTOR='codex-bancada-gpu-v413'
UNIT='F9.BANCADA_GPU_SELECTOR_V413'
def run(script,args=(),payload=None):
 p=subprocess.run([PY,'-B','-X','utf8',script,*args],input=None if payload is None else json.dumps(payload,ensure_ascii=False),text=True,encoding='utf-8',capture_output=True)
 if p.returncode: raise RuntimeError(p.stdout+p.stderr)
 return p.stdout
if __name__=='__main__':
 origin=W/'ORIGINAL.txt'
 req=dict(operation='init',objective_file=str(origin),objective_sha256=hashlib.sha256(origin.read_bytes()).hexdigest(),request_id=str(uuid.uuid4()),scope=dict(house='IALD',principal='luiz'),actor=dict(id=ACTOR,kind='agent'),write_reference=str(W/'SESSION_REFERENCE.json'))
 result=run(r'C:\IALD\MEMORIA_IALD\session_memory.py',payload=req)
 (W/'INIT.json').write_text(result,encoding='utf-8')
 units=[dict(id=UNIT,frente='F9',titulo='Leitor SAT exato automático persistente na Bancada',status='PRONTA',criterio='Integrar os leitores auditados à Bancada e ao app/JEV com seleção estrutural, contagem exata, persistência e validação live; preservar serviços e contratos científicos.',dependencias=[],gates=[],fonte=str(origin))]
 (W/'UNIT.json').write_text(json.dumps(units,ensure_ascii=False,indent=2),encoding='utf-8')
 print(run(r'C:\IALD\PROGRAMA_IALD\iald.py',['nova','--json',str(W/'UNIT.json'),'--quem',ACTOR]))
 print(run(r'C:\IALD\PROGRAMA_IALD\iald.py',['reivindicar',UNIT,'--quem',ACTOR,'--nota','Ordem humana específica; reaproveitar experimento entregue F9.RTX5090_LOTES_V413; integrar sem mudança de ciência ou clocks.']))
 print(json.dumps(dict(reference=str(W/'SESSION_REFERENCE.json'))))
