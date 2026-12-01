from pathlib import Path
import sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W.parent/'iald_v413_20261121'))
import mission as m
m.W,m.REF,m.ACTOR,m.UNIT=W,W/'SESSION_REFERENCE.json','codex-tgl-executor-v413','F9.TGL_EXECUTOR_RTX5090_V413'
TASK='executor'
def act(operation,**kw):return m.act(operation,actor=m.ACTOR,**kw)
def check():
 p=m.project();t=next(x for x in p['projection']['active'] if x['id']==TASK)
 return act('check',task_id=TASK,lease_id=t['lease']['id'])
if __name__=='__main__':print(check())
