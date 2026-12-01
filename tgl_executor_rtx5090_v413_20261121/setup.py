from pathlib import Path
import json,uuid,subprocess
from activity import W,m,act,TASK
PY=r'C:\Python314\python.exe'
def run(args):
 p=subprocess.run([PY,'-B','-X','utf8',*args],capture_output=True,text=True,encoding='utf8')
 if p.returncode:raise RuntimeError(p.stdout+p.stderr)
 return p.stdout
if __name__=='__main__':
 p=W/'ORIGINAL.txt'
 result=m.call(dict(operation='init',objective_file=str(p),objective_sha256=m.sha(p),request_id=str(uuid.uuid4()),scope=dict(house='IALD',principal='luiz'),actor=dict(id=m.ACTOR,kind='agent'),write_reference=str(m.REF)),mission=False)
 m.write_new(W/'INIT.json',result)
 criterion='Correspondência explícita e pinada v413/CUDA, ensaio pareado de tempo e energia com oráculo exato, executor permanente ativado somente com melhorias qualificadas e ciência/serviços preservados. Limites de medição explícitos.'
 units=[dict(id=m.UNIT,frente='F9',titulo='Executor TGL permanente RTX5090: vínculo v413 e eficiência medida',status='PRONTA',criterio=criterion,dependencias=[],gates=[],fonte=str(p))]
 m.write_new(W/'UNIT.json',units)
 print(run([r'C:\IALD\PROGRAMA_IALD\iald.py','nova','--json',str(W/'UNIT.json'),'--quem',m.ACTOR]))
 print(run([r'C:\IALD\PROGRAMA_IALD\iald.py','reivindicar',m.UNIT,'--quem',m.ACTOR,'--nota','Plano de três etapas aprovado; reutilizar GPU2, sem modificar originais científicos nem BIOS/firmware.']))
 print(m.call(dict(operation='configure',reference=str(m.REF),actor=dict(id=m.ACTOR,kind='agent'),expected_revision=0,event_id='executor-config',requirements=[dict(id=TASK,criterion=criterion,depends_on=[])],sources=[m.evidence(p)]))['receipt'])
 print(act('claim',task_id=TASK,lease_seconds=43200,event_id='executor-claim')['receipt'])
 from activity import check
 print(check())
