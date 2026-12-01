# -*- coding: utf-8 -*-
# [AUTORAL v415, 24/11/2026, gerencia c1] PLANO_BN_v415.md 2 and 3.2.1: the byte copies of the v413 seal, kernel manifest, core and um.py into v415\base_v413\.
"""copiar_base_v413_v415.py -- copies, BYTE FOR BYTE, the files of the sealed v413 that the B(n) of v415 cites as «previous» (--selo-anterior,
--kernel-manifesto-anterior) from Nos into DBN.BASE_UM_PY_ANTERIOR (v415\\base_v413\\), BEFORE the v415 installation, and writes the manifest
MANIFESTO_BASE_v413.json beside them. Checks: Nos is v413 and its seal pins the um.py on disk; the seal is the one the production Bancada pins
(seal_sha_pinado) and the um.py too (um_py_pinado); the kernel manifest and the core are the ones the seal pins. Never overwrites a different file
(an identical one is accepted). Writes nothing in Nos nor in the Bancada. usage: python -I -B -X utf8 copiar_base_v413_v415.py"""
import hashlib
import json
import os
import sys
import time

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import delta_bn_v415 as DBN  # noqa: E402

rb = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
DEST = DBN.BASE_UM_PY_ANTERIOR
selo_b = rb(os.path.join(DBN.NOS, "um_absoluto_selo.json"))
selo = json.loads(selo_b)
assert selo.get("um_version") == DBN.UM_PY_ANTERIOR, ("Nos is not at v413", selo.get("um_version"))
um_b = rb(os.path.join(DBN.NOS, "um.py"))
assert selo["sha256"]["um.py"] == sha(um_b), "the Nos seal does not pin the um.py on disk"
ARQ =["um_absoluto_selo.json", "tgl_kernel_proof_manifest.json", "um_absoluto.json", "um.py"]
os.makedirs(DEST, exist_ok=True)
linhas = []
for n in ARQ:
    b = rb(os.path.join(DBN.NOS, n))
    if n != "um_absoluto_selo.json":
        assert selo["sha256"].get(n) == sha(b), ("the v413 seal does not pin this file on disk", n)
    p = os.path.join(DEST, n)
    if os.path.exists(p):
        assert rb(p) == b, ("a different file already exists in the base folder: not overwritten", p)
    else:
        open(p + ".tmp", "wb").write(b)
        assert rb(p + ".tmp") == b
        os.replace(p + ".tmp", p)
    linhas.append({"arquivo": n, "origem": os.path.join(DBN.NOS, n), "copia": p, "bytes": len(b), "sha256": sha(b)})
rec = {"contrato": "MANIFESTO_BASE_v413_PARA_O_BN_v415", "quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "arquivos": linhas,
       "selo_pinado_pela_bancada": {"deployment_id": DBN.BANCADA_PINA_HOJE["deployment_id"], "manifesto_sha256": DBN.BANCADA_PINA_HOJE["manifesto_sha256"],
                                    "seal_sha_pinado_e_o_da_copia": None, "um_py_pinado_e_o_da_copia": None},
       "escopo": "copias de bytes do Nos na v413, antes da instalacao da v415; nada gravado no Nos nem na Bancada"}
# the pins the Bancada keeps (read by the same function the sketch uses, so the field names are the sketch's)
import importlib.util  # noqa: E402
P13 = json.load(open(DBN.PINOS_BN_V413_ARQ, encoding="utf-8"))
ESB = P13["esboco_R3_6"]["path"]
assert sha(rb(ESB)) == P13["esboco_R3_6"]["sha256"], "the R3.6 sketch on disk is not the pinned one"
spec = importlib.util.spec_from_file_location("sincronizar_bancada_r36_base", ESB)
MOD = importlib.util.module_from_spec(spec)
sys.modules["sincronizar_bancada_r36_base"] = MOD
spec.loader.exec_module(MOD)
canon, _ = MOD.carregar_canonical(MOD.PRODUCAO)
ant = MOD.estado_anterior(MOD.PRODUCAO, canon)
rec["selo_pinado_pela_bancada"]["seal_sha_pinado_e_o_da_copia"] = (str(ant["seal_sha_pinado"]).lower() == sha(selo_b))
rec["selo_pinado_pela_bancada"]["um_py_pinado_e_o_da_copia"] = (str(ant["um_py_pinado"]).lower() == sha(um_b))
assert rec["selo_pinado_pela_bancada"]["seal_sha_pinado_e_o_da_copia"] and rec["selo_pinado_pela_bancada"]["um_py_pinado_e_o_da_copia"], \
    ("the Bancada does not pin the v413 seal/um.py of Nos", str(ant["seal_sha_pinado"])[:16], str(ant["um_py_pinado"])[:16])
mp = os.path.join(DEST, "MANIFESTO_BASE_v413.json")
dados = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if os.path.exists(mp):
    old = json.loads(rb(mp))
    assert [x["sha256"] for x in old["arquivos"]] == [x["sha256"] for x in linhas], "a manifest with other files already exists"
    print("a base ja estava copiada e confere:", mp)
else:
    open(mp + ".tmp", "wb").write(dados)
    os.replace(mp + ".tmp", mp)
    print("base v413 copiada:", DEST, "|", ", ".join("%s %s" % (x["arquivo"], x["sha256"][:16]) for x in linhas))
