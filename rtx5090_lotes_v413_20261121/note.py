import sys
from activity import W,m

def note(key,msg,phase,step,paths):
    ref=str(m.REF)
    old=m.call(dict(operation="project",reference=ref),mission=False)
    rec=dict(id=key,kind="fact",statute="REAL",text=msg,
             sources=[dict(kind="measurement",ref=str(W/p),sha256=m.sha(W/p)) for p in paths])
    req=dict(operation="transition",reference=ref,actor=dict(id=m.ACTOR,kind="agent"),
             expected_revision=old["receipt"]["revision"],event_id=key,changes=dict(records=[rec],flow=dict(phase=phase,next_action=step)))
    res=m.call(req,mission=False)
    print(res["revision"],res["event_id"])
if __name__=="__main__": note(*sys.argv[1:5],sys.argv[5:])

