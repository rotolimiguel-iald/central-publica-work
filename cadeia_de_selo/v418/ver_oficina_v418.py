# -*- coding: utf-8 -*-
"""ver_oficina_v418.py -- (READ-ONLY) the newest RESULTADO_OFICINA_PRS_*.json: the counts, the modules that did not compile with the end
of their output, the audit (count per module, anything outside the trio, the end of its output when it failed) and, for the closure
of the named modules (LEVANTAMENTO_UNIAO.json), whether every one compiled.
usage: python -I -B -X utf8 ver_oficina_v418.py [chars of output tail]"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
N = int(sys.argv[1]) if len(sys.argv) > 1 else 700
V = Path(__file__).resolve().parent
cong = sorted(p for p in V.glob("congelado_prs_*") if list(p.glob("RESULTADO_OFICINA_PRS_*.json")))[-1]
rp = sorted(cong.glob("RESULTADO_OFICINA_PRS_*.json"))[-1]
R = json.loads(rp.read_text(encoding="utf-8"))
L = json.loads((cong / "LEVANTAMENTO_UNIAO.json").read_text(encoding="utf-8"))
print("%s | %s | por PR: %s" % (rp.name, R["contagem"], R["por_pr"]))
for rel, m in R["modulos"].items():
    if m["estado"] != "OK":
        print("\n-- %s [%s] rc %s | no fecho: %s\n   %s" % (rel, m["estado"], m.get("rc"), rel in L["fecho"], " ".join((m.get("cauda") or "").split())[-N:]))
fecho_ok = [r for r in L["fecho"] if R["modulos"].get(r, {}).get("estado") == "OK"]
print("\nfecho: %d modulos | compilaram: %d | nao compilaram: %s" % (len(L["fecho"]), len(fecho_ok), [r for r in L["fecho"] if r not in fecho_ok]))
A = R["auditoria"]
print("auditoria: rc %s | modulos %s | declaracoes %s | fora do trio %s | fora: %s" % (A.get("rc"), A.get("modulos_auditados"), A.get("declaracoes"), A.get("fora_do_trio"), (A.get("fora") or [])[:5]))
if A.get("cauda"):
    print("   cauda: " + " ".join(A["cauda"].split())[-N:])
lentos = sorted(((m.get("segundos") or 0, r) for r, m in R["modulos"].items()), reverse=True)[:6]
print("mais lentos:", [(int(s), r[7:-5]) for s, r in lentos])
