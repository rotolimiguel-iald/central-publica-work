from pathlib import Path
import json
import sys

W = Path(__file__).resolve().parent
sys.path.insert(0, str(W.parent / "iald_v413_20261121"))
import mission as m

m.W, m.REF, m.ACTOR, m.UNIT = W, W / "SESSION_REFERENCE.json", "codex-rtx-lotes-v413", "F9.RTX5090_LOTES_V413"
TASK = "medir"
def action(op, **kw):
    if op == "configure":
        return m.call(dict(operation=op, reference=str(m.REF), actor=dict(id=m.ACTOR,kind="agent"), expected_revision=0, **kw))
    p = m.project()
    return m.call(dict(operation=op, reference=str(m.REF), actor=dict(id=m.ACTOR,kind="agent"),
                       expected_revision=p["receipt"]["revision"], projection_sha256=p["projection_sha256"], **kw))
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "init":
        r = action("configure",event_id="rtxlotes413-config", requirements=[dict(id=TASK,criterion="Diagnosticar a Bancada e medir desempenho e precisão do leitor v413 na RTX 5090, com escopo e evidências.",depends_on=[])], sources=[m.evidence(W/"ORIGINAL.txt")])
        print("configure", r["receipt"]["revision"])
        r = action("claim",task_id=TASK,lease_seconds=21600,event_id="rtxlotes413-claim")
        print("claim",r["receipt"]["revision"])
    if cmd in ("check","init"):
        row=next(r for r in m.project()["projection"]["active"] if r["id"]==TASK)
        r=action("check",task_id=TASK,lease_id=row["lease"]["id"])
        print("preflight",r.get("ok",r.get("lease_id")))
    if cmd == "submit":
        row=next(r for r in m.project()["projection"]["active"] if r["id"]==TASK)
        print(action("submit", task_id=TASK, lease_id=row["lease"]["id"],event_id="rtxlotes413-submit",evidence=[m.evidence(W/name) for name in sys.argv[2:]])["receipt"]["revision"])



