import sys
mode=sys.argv[1]
sys.argv[1]="library"
import coord_020 as c
c.task="aprimorar022"
if mode=="start":
    c.mission("extend",**c.current(),event_id="um-022-extend",reason="Aprimorar a entrega sem outros executores.",requirements=[dict(id=c.task,criterion="Examinar a edição v411, aprimorar o produto e entregar evidências e limites.",depends_on=[])],sources=[c.pin("ADENDO_CODEX_16NOV.txt")])
    c.mission("claim",**c.current(),event_id="um-022-claim",task_id=c.task,lease_seconds=43200)
    print("preflight:",c.mission("check",**c.current(),task_id=c.task,lease_id=c.lease())["ready"])
if mode=="finish":
    ev=c.pin("REVISAO_022.json")
    c.mission("submit",**c.current(),task_id=c.task,lease_id=c.lease(),event_id="um-022-submit",evidence=[ev],note="Aprimoramentos e verificação documentados no recibo.")
    rev=c.call("session_memory.py","project",max_chars=200000)["receipt"]["revision"]
    c.call("session_memory.py","transition",expected_revision=rev,actor=c.actor,event_id="um-022-entrega",changes={"records":[dict(id="um-022-verificado",kind="fact",statute="REAL",text="Comparação da edição com as fontes, mudanças e alcance dos testes no recibo.",sources=[dict(kind="artifact",ref=ev["path"],sha256=ev["sha256"])])],"flow":{"phase":"Aprimoramentos da interface entregues por Codex","next_action":"Luiz experimenta a nova edição; questões abertas permanecem no recibo."}})
    print(c.call("session_memory.py","verify")["receipt"]["revision"])
