# -*- coding: utf-8 -*-
"""checar_registro_v389_no_candidato_v415.py -- before the launch: run the real register text_label_errata_v389, taken from the candidate
um.py (C:\\t\\k415\\candidato\\um.py, imported as a module, so the register reads the candidate's own source), on the core of the last
completed v415 run, and require what the conferidor requires of that register: all_verified True and the verdict of the sealed v413
in Nos, every text site with its sentence (or its declared successor) present and the old sentence absent. Read-only; writes one
receipt next to this script. Exit 0 only if everything holds.
usage: python -B -X utf8 checar_registro_v389_no_candidato_v415.py <core of a completed v415 run, e.g. C:\\t\\k415\\rodada\\um_absoluto.json>"""
import datetime
import hashlib
import importlib.util
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
CAND = r"C:\t\k415\candidato\um.py"
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
assert len(sys.argv) == 2 and os.path.isfile(sys.argv[1]), __doc__
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
man = json.loads(rd(os.path.join(HERE, "CANDIDATO_v415.json")))
cand_b = rd(CAND)
assert sha(cand_b) == man["sha256"], "the candidate on disk is not the one in CANDIDATO_v415.json"
core = json.loads(rd(sys.argv[1]))["core"]
core0 = json.loads(rd(os.path.join(NOS, "um_absoluto.json")))["core"]
spec = importlib.util.spec_from_file_location("um_cand_v389", CAND)
M = importlib.util.module_from_spec(spec)
sys.modules["um_cand_v389"] = M
spec.loader.exec_module(M)
r = M.text_label_errata_v389(core)
want = (core0.get("text_label_errata_v389") or {}).get("verdict")
sites = [{k: x.get(k) for k in ("id", "new_present", "old_absent")} for x in r.get("text_sites") or []]
checks = {"all_verified": r.get("all_verified") is True,
          "verdict_igual_ao_da_v413": r.get("verdict") == want,
          "todos_os_trechos": bool(sites) and all(x["new_present"] and x["old_absent"] for x in sites),
          "sucessores_declarados": sorted(getattr(M, "_V415_SUCESSORES_V389", {})) == ["T04_resumo_PT", "T05_resumo_EN", "T12_resumo_PT_fronteira",
                                                                                       "T13_resumo_EN_fronteira"]}
rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "candidato_sha256": man["sha256"], "core_lido": sys.argv[1],
       "core_lido_sha256": sha(rd(sys.argv[1])), "verdict": r.get("verdict"), "all_verified": r.get("all_verified"), "verdict_da_v413": want,
       "trechos": sites, "checagens": checks, "veredito": "BATE" if all(checks.values()) else "NAO_BATE"}
p = os.path.join(HERE, "CHECAGEM_REGISTRO_V389_NO_CANDIDATO_v415_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
with open(p + ".tmp", "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
os.replace(p + ".tmp", p)
for x in sites:
    print("%-26s novo/sucessor presente=%s velho ausente=%s" % (x["id"], x["new_present"], x["old_absent"]))
for k, v in checks.items():
    print("%-26s %s" % (k, v))
print(rec["veredito"], p)
sys.exit(0 if rec["veredito"] == "BATE" else 2)
