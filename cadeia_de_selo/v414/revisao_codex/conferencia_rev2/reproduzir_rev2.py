# -*- coding: utf-8 -*-
"""c1: reproduce REV2 findings on the frozen candidate with doubles (no network, no run, writes only in a fresh scratch folder)."""
import ast
import contextlib
import hashlib
import io
import json
import math
import os
import re
import sys
import tempfile
import types

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REV = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414\revisao_codex\REV2"
CAND = r"C:\t\k414c\candidato_r2\um.py"
T = tempfile.mkdtemp(prefix="rev2_", dir=HERE)


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def put(p, o):
    with open(p, "wb") as f:
        f.write(o if isinstance(o, bytes) else json.dumps(o).encode())


raw = rd(CAND)
R = {"candidato_sha256": hashlib.sha256(raw).hexdigest()}
src = raw.decode("utf-8")
pick = []
for n in ast.parse(src).body:
    nm = getattr(n, "name", None) or getattr((getattr(n, "targets", None) or [None])[0], "id", "")
    if nm == "_unified_main" or (nm.lower().startswith("_v414") and nm not in ("_V414_SPECS", "_V414_SECAO")):
        pick.append(n)
me = os.path.join(T, "um.py")
put(me, b"prog")
G = {"__name__": "rev2", "__file__": me}
exec("import os, sys, json, time, math, shutil, hashlib, subprocess, urllib.request, copy", G)
exec(compile(ast.Module(body=pick, type_ignores=[]), "candidato", "exec"), G)
G.update(OUT=T, UM_VERSION="v414", _EMBEDDED_KERNEL_FILES={"A.lean": "x"}, verificar=lambda *a: {"ok": True},
         _RITE_CKPT_LOG=[], _RITE_CKPT_ON=False)

# R04: executed with failed records
R["R04_executado_com_registro_que_falhou"] = all(v == "executed" for k, v in G["_v414_stage_evidence"]({
    "beta": 1.0, "h0dn_bg1_v411": {"verdict": "RUNTIME_ERROR"}, "neutrino_mass": {"verdict": "AWAITING_DATA"},
    "external_ladder": {"n_theorems_clean": 0}}).items() if k not in ("kernel", "pilar"))

# N06: nested and numeric changes
R["N06_mudanca_aninhada_nao_aparece"] = G["_v414_core_differs"]({"a": {"verdict": "V", "v": {"x": 2}}}, {"a": {"verdict": "V", "v": {"x": 1}}}) == []

# N04: a pin that says the artifact is absent
formal, rh = G["_v414_embedded_formal_hash"](G["_EMBEDDED_KERNEL_FILES"]), "a" * 64
core = json.dumps({"core": {"qg_closure": {"gate": {"verdict": "G"}}, "kernel_formalization": {"formal_source_hash": formal}},
                   "result_hash_before_external_comparison": rh, "verdict": {"result_hash": rh}}).encode()
sha = lambda b: hashlib.sha256(b).hexdigest()
seal = json.dumps({"um_version": "v414", "formal_source_hash": formal, "result_hash": rh, "qg_closure_verdict": "G",
                   "fail_closed_selftest": "FAIL_CLOSED_SELFTEST_PASSED",
                   "sha256": {"um.py": sha(b"prog"), "um_absoluto.json": sha(core), "um_absoluto_pt.pdf": "MISSING_THIS_RUN"}}).encode()
put(os.path.join(T, "um_absoluto.json"), core)
put(G["_v414_seal_tmp"](), seal)
put(G["_v414_sidecar_tmp"](), {"objetos": [{"nome": n, "sha256": sha(b)} for n, b in
                                          (("um.py", b"prog"), ("um_absoluto.json", core), ("um_absoluto_selo.json", seal))]})
with contextlib.redirect_stdout(io.StringIO()):
    R["N04_expoe_com_pino_ausente"] = G["_v414_expose_seal"]("FAIL_CLOSED_SELFTEST_PASSED") is True

# N05: main returns without a provisional seal
d = tempfile.mkdtemp(prefix="n05_", dir=T)
G.update(OUT=d, main=lambda: None, selftest_fail_closed=lambda: "FAIL_CLOSED_SELFTEST_PASSED", selo_acom_sidecar_v399=lambda: None)
try:
    with contextlib.redirect_stdout(io.StringIO()):
        G["_unified_main"]()
    R["N05_termina_zero_sem_selo"] = not os.path.exists(os.path.join(d, "um_absoluto_selo.json"))
except SystemExit as e:
    R["N05_termina_zero_sem_selo"] = not e.code

# N08: the checker's two predicates, exactly as frozen
chk = rd(os.path.join(REV, "conferir_pos_rodada_v414.py")).decode("utf-8").replace("\r\n", "\n")
a = chk.index("    def norm(k, v):")
b = chk.index('    check("all_verified igual ao da base')
head = "\n".join(ln for ln in chk.split("\n") if re.match(r"(FREE|PREFIX_ONLY|LADDER_KEYS|SCAN_KEYS) = ", ln))
ns = {"re": re, "core0": {"velha": 1.0}, "core": {"velha": {"all_verified": False}, "inedita": {"verdict": "X", "all_verified": False}}}
body = "\n".join(ln[4:] for ln in chk[a:b].split("\n"))
exec(head + "\n" + body, ns)
body_ok = ns["lost"] == [] and ns["moved_v"] == []
R["N08_chave_inedita_e_escalar_passam"] = body_ok

# R12: the Normal sentence of R3, read with the amplitude free
beta = (1 / 137.035999084) * math.sqrt(math.e)
lam = 0.0
R["R12_normal_com_lambda_livre_e_falsa"] = abs(math.sin(3 * lam * 1.0) ** 2 - beta) > 1e-6
R["sandbox"] = T
put(os.path.join(HERE, "REPRODUCAO_REV2.json"), R)
print(json.dumps(R, indent=1))

print("== N01: caminhos absolutos dos leitores que o parecer cita")
lines = src.replace("\r\n", "\n").split("\n")
for lo, hi in ((181871, 181901), (182170, 182190), (182320, 182342), (322354, 322365), (322524, 322526)):
    for i in range(lo, hi + 1):
        if re.search(r"[A-Za-z]:\\\\|\.json|_PATH|open\(", lines[i - 1]):
            print(i, lines[i - 1].strip()[:200])
