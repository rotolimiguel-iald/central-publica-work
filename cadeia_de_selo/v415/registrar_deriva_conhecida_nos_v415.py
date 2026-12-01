# -*- coding: utf-8 -*-
"""registrar_deriva_conhecida_nos_v415.py -- writes DERIVA_CONHECIDA_NOS_v413.json: the kernel files of Nos that differ, today, from the manifest the
v413 seal pins, each measured here (current sha256, pinned sha256, the byte backup beside it that holds the pinned bytes), with the operator's decision
by bytes. The case it records: TGLExt/PonteCookLevin.lean, whose docstring was rewritten in Nos on 22/11 at the operator's request; his decision is
that the deleted limits do not come back (work\\cunhagens_13out\\OPERADOR_22nov_os_limites_apagados_nao_voltam_verbatim.txt), so the file is NOT
restored to the v413 bytes: the v415 installation replaces it by the version the v415 candidate embeds. instalar_v415.py reads this record and
accepts a drifted file only if it is listed here with the same current sha256 and the v415 replaces it. Read-only on Nos; writes only the record.
usage: python -I -B -X utf8 registrar_deriva_conhecida_nos_v415.py"""
import glob
import hashlib
import json
import os
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CEN = r"C:\IALD\Central de Patentes"
NOS = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")
FALA = os.path.join(CEN, "work", "cunhagens_13out", "OPERADOR_22nov_os_limites_apagados_nao_voltam_verbatim.txt")
ADENDO = os.path.join(CEN, "work", "handoff_custo_22nov", "PARECER_CUSTODIA_HANDOFF_CUSTO_ADENDO_01.md")
rb = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
selo = json.loads(rb(os.path.join(NOS, "um_absoluto_selo.json")))
assert selo.get("um_version") == "v413", "Nos is not at v413: the drift is recorded only against the v413 seal"
man_b = rb(os.path.join(NOS, "tgl_kernel_proof_manifest.json"))
assert sha(man_b) == selo["sha256"]["tgl_kernel_proof_manifest.json"]
fm = json.loads(man_b)["formal_files_sha256"]
ent = []
for rel, h in sorted(fm.items()):
    p = os.path.join(NOS, "tgl_kernel", *rel.split("/"))
    cur = sha(rb(p))
    if cur == h:
        continue
    boas = [b for b in sorted(glob.glob(glob.escape(p) + ".bak_*")) if sha(rb(b)) == h]
    assert boas, ("a drifted file has no byte backup with the pinned v413 sha", rel)
    ent.append({"rel": rel, "sha256_no_nos": cur, "sha256_pinado_v413": h, "backup_com_o_pinado": boas[-1],
                "mtime_no_nos": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(os.path.getmtime(p)))})
assert [e["rel"] for e in ent] == ["TGLExt/PonteCookLevin.lean"], ("the drift is not the one this record is for", [e["rel"] for e in ent])
rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "por": "registrar_deriva_conhecida_nos_v415.py (gerencia c1)", "contrato": "DERIVA_CONHECIDA_NOS_v413_R1",
       "selo_v413_sha256": sha(rb(os.path.join(NOS, "um_absoluto_selo.json"))), "manifesto_v413_sha256": sha(man_b), "derivas": ent,
       "decisao_do_operador": {"fala": FALA, "fala_sha256": sha(rb(FALA)), "adendo_da_custodia": ADENDO, "adendo_sha256": sha(rb(ADENDO))},
       "efeito": "o arquivo NAO volta aos bytes da v413 (os limites apagados nao voltam); a instalacao da v415 o substitui pela versao que o candidato embute, com backup de bytes do estado de hoje"}
out = os.path.join(HERE, "DERIVA_CONHECIDA_NOS_v413.json")
if os.path.exists(out):
    open(out + ".bak_" + time.strftime("%Y%m%d_%H%M%S"), "wb").write(rb(out))
open(out + ".tmp", "w", encoding="utf-8").write(json.dumps(rec, ensure_ascii=False, indent=1))
os.replace(out + ".tmp", out)
print("DERIVA_CONHECIDA_NOS_v413.json:", len(ent), "arquivo(s):", ", ".join("%s (%s no Nos; %s pinado)" % (e["rel"], e["sha256_no_nos"][:16], e["sha256_pinado_v413"][:16]) for e in ent))
