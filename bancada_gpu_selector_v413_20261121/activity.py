from pathlib import Path
import sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W.parent/'iald_v413_20261121'))
import mission as m
m.W,m.REF,m.ACTOR,m.UNIT=W,W/'SESSION_REFERENCE.json','codex-bancada-gpu-v413','F9.BANCADA_GPU_SELECTOR_V413'
TASK='integrar'
def check(): return m.check(TASK)
if __name__=='__main__':
 if sys.argv[1]=='init':
  print(m.call(dict(operation='configure',reference=str(m.REF),actor=dict(id=m.ACTOR,kind='agent'),expected_revision=0,event_id='gpu-selector-config',requirements=[dict(id=TASK,criterion='Integrar leitor exato à Bancada e ferramentas do app/JEV, seleção automática por estrutura/lote, política persistente, preservação de serviços e validação real após revisão independente.',depends_on=[])],sources=[m.evidence(W/'ORIGINAL.txt')]))['receipt'])
  print(m.act('claim',task_id=TASK,lease_seconds=43200,event_id='gpu-selector-claim')['receipt'])
 print(check())
