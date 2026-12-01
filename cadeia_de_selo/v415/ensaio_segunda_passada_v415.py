# -*- coding: utf-8 -*-
"""c1, v415: rehearsal of the second pass of the kernel build (segunda_passada_build_v415.py), without touching the candidate:
1. the two insertions, together with the three of the gate, on an in-memory copy of the current candidate; the copy compiles;
2. the reader of failed targets on the real capture of the validation run (C:\\t\\k415\\rodada\\tgl_kernel_build_capture.txt);
3. the second pass with a stub runner: no second pass on success, on timeout or without the list of failed targets; one second pass
   when targets failed, read from its own output; a changed source on disk keeps the build failed.
Writes ensaio_gate\\RESULTADO_ENSAIO_SEGUNDA_PASSADA_<stamp>.json."""
import ast
import datetime
import hashlib
import importlib.util
import json
import os
import re
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CAND = r"C:\t\k415\candidato\um.py"
CAP = r"C:\t\k415\rodada\tgl_kernel_build_capture.txt"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
OUTD = os.path.join(HERE, "ensaio_gate")
os.makedirs(OUTD, exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()


def load(name):
    s = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


SP2, G = load("segunda_passada_build_v415"), load("gate_prova_final_v415")
raw = open(CAND, "rb").read()
T0 = raw.decode("utf-8").replace("\r\n", "\n")
TREE0 = ast.parse(T0)
LS = [0] + [m.end() for m in re.finditer("\n", T0)]
EDITS = []


def pos(lineno, col):
    a = LS[lineno - 1]
    b = LS[lineno] if lineno < len(LS) else len(T0)
    return a + len(T0[a:b].encode("utf-8")[:col].decode("utf-8"))


def span(n):
    return pos(n.lineno, n.col_offset), pos(n.end_lineno, n.end_col_offset)


def top(name):
    c = [n for n in TREE0.body if isinstance(n, ast.FunctionDef) and n.name == name]
    assert len(c) == 1, (name, len(c))
    return c[0]


def anchor(rx, pid):
    m = list(re.finditer(rx, T0, re.M))
    assert len(m) == 1, ("anchor is not unique", pid, len(m))
    return m[0]


def edit(a, b, new, pid):
    EDITS.append((a, b, new, pid))


SP2.apply(T0, span, top, anchor, edit)
G.apply(T0, span, top, anchor, edit)
EDITS.sort(key=lambda e: (e[0], e[1]))
for x, y in zip(EDITS, EDITS[1:]):
    assert x[1] <= y[0], ("overlapping edits", x[3], y[3])
parts, cur = [], 0
for a, b, new, _ in EDITS:
    parts += [T0[cur:a], new]
    cur = b
T = "".join(parts + [T0[cur:]])
compile(T, "um.py", "exec")
R = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "candidato_sha256": sha(raw), "compila_com_gate_e_segunda_passada": True,
     "insercoes": [p for _, _, _, p in EDITS]}
i_call = T.index('    res["build_passes"], build = _v415_build_second_pass(lake, build)')
R["chamada_entre_o_build_e_a_auditoria"] = bool(T.index('    build = run_process_checked([lake, "build"], FORMAL_DIR, 21600)') < i_call
                                                 < T.index('    audit = run_process_checked([lake, "env", "lean", "TGL/Audit.lean"], FORMAL_DIR, 7200)'))

cap = open(CAP, encoding="utf-8").read()
out_real = cap.split("--- STDOUT ---\n", 1)[1].rsplit("\n--- STDERR ---", 1)[0]
calls = []
TMP = tempfile.mkdtemp(prefix="ensaio_segunda_passada_")


def mk(same, second):
    ns = {"re": re, "os": os, "OUT": TMP, "FORMAL_DIR": TMP, "_CAPTURE_STAGE": "", "print": lambda *a, **k: None,
          "_v414_embedded_on_disk": lambda: {"all_same": same, "differs": [] if same else ["x.lean"]},
          "run_process_checked": lambda cmd, cwd, t: (calls.append(cmd), second)[1]}
    exec(compile(SP2.FUNCS, "segunda_passada", "exec"), ns)
    return ns


ok2 = {"cmd": "lake build", "returncode": 0, "stdout": "Build completed successfully (10520 jobs).\n", "stderr": "", "capture_sha256": "b"}
fail2 = {"cmd": "lake build", "returncode": 1, "stdout": "Some required targets logged failures:\n- TGLExt.F1Fecho394.ConcreteLightRayNet\n", "stderr": "error: build failed", "capture_sha256": "c"}
first_real = {"cmd": "lake build", "returncode": 1, "stdout": out_real, "stderr": "error: build failed", "capture_sha256": "a", "timeout": False}
ns = mk(True, ok2)
R["alvos_falhos_lidos_da_captura_real"] = ns["_v415_failed_targets"](out_real)
casos = {}
calls.clear(); p, b = ns["_v415_build_second_pass"]("lake", dict(ok2)); casos["sucesso_sem_segunda"] = (len(p) == 1 and not calls and b["returncode"] == 0)
calls.clear(); p, b = ns["_v415_build_second_pass"]("lake", {"returncode": -1, "timeout": True, "stdout": "", "stderr": "TIMEOUT"}); casos["timeout_sem_segunda"] = (len(p) == 1 and not calls and b["returncode"] == -1)
calls.clear(); p, b = ns["_v415_build_second_pass"]("lake", {"returncode": 1, "stdout": "error: unknown package", "stderr": ""}); casos["sem_lista_sem_segunda"] = (len(p) == 1 and not calls and b["returncode"] == 1)
calls.clear(); p, b = ns["_v415_build_second_pass"]("lake", dict(first_real))
casos["falha_real_segunda_passa"] = (len(p) == 2 and len(calls) == 1 and b["returncode"] == 0 and p[0]["failed_targets"] == ["TGLExt.F1Fecho394.ConcreteLightRayNet"]
                                     and p[1]["sources_on_disk_are_the_embedded_ones"] is True and os.path.exists(os.path.join(TMP, "tgl_kernel_build_capture_pass1.txt")))
ns = mk(True, fail2)
calls.clear(); p, b = ns["_v415_build_second_pass"]("lake", dict(first_real)); casos["falha_que_se_repete_fica_falha"] = (len(p) == 2 and b["returncode"] == 1 and p[1]["failed_targets"] == ["TGLExt.F1Fecho394.ConcreteLightRayNet"])
ns = mk(False, ok2)
calls.clear(); p, b = ns["_v415_build_second_pass"]("lake", dict(first_real)); casos["fonte_mudada_fica_falha"] = (len(p) == 2 and b["returncode"] == 1 and p[1]["sources_on_disk_are_the_embedded_ones"] is False)
R["casos"] = casos
R["esperado"] = dict(casos, compila=True, chamada_no_lugar=R["chamada_entre_o_build_e_a_auditoria"],
                     leitor_na_captura_real=R["alvos_falhos_lidos_da_captura_real"] == ["TGLExt.F1Fecho394.ConcreteLightRayNet"],
                     prefixo=all(re.match(r"_v415_", n) for n in ("_v415_failed_targets", "_v415_build_second_pass")))
R["tudo_ok"] = all(R["esperado"].values())
p = os.path.join(OUTD, "RESULTADO_ENSAIO_SEGUNDA_PASSADA_%s.json" % STAMP)
open(p, "w", encoding="utf-8").write(json.dumps(R, ensure_ascii=False, indent=1))
for k, v in R["esperado"].items():
    print("%-36s %s" % (k, v))
print("TUDO_OK", R["tudo_ok"], "|", p)
