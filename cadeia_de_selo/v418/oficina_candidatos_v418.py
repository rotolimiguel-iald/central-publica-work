# -*- coding: utf-8 -*-
"""oficina_candidatos_v418.py -- (gerencia c1) compiles the Lean candidates of the latest frozen snapshot of the author's branch against
the kernel BUILT by the complete run of the v417 (C:\\t\\k417\\rodada\\tgl_kernel), reading its .olean files and writing NOTHING there:
the sources are copied to a new sandbox (C:\\t\\k418\\oficina_<stamp>), each one is compiled by `lean -o` with LEAN_PATH pointing to the
built kernel, its packages and the sandbox's own output, in the order of their imports; then a small audit file prints, for every
declaration of the candidate modules, the axioms outside {propext, Classical.choice, Quot.sound}. Result: RESULTADO_OFICINA.json in the
snapshot folder. usage: python -B -X utf8 oficina_candidatos_v418.py"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
KB = Path(r"C:\t\k417\rodada\tgl_kernel")
LEAN = r"C:\Users\rotol\.elan\bin\lean.exe"
STAMP = time.strftime("%Y%m%d_%H%M%S")
cong = sorted(p for p in V.glob("congelado_*") if (p / "MANIFESTO_CONGELADO.json").is_file())[-1]
man = json.loads((cong / "MANIFESTO_CONGELADO.json").read_text(encoding="utf-8"))
SB = Path(r"C:\t\k418") / ("oficina_" + STAMP)
(SB / "TGLExt").mkdir(parents=True)
(SB / "out" / "TGLExt").mkdir(parents=True)
shutil.copyfile(KB / "lean-toolchain", SB / "lean-toolchain")
lib = [KB / ".lake" / "build" / "lib" / "lean"] + sorted(p for p in (KB / ".lake" / "packages").glob("*/.lake/build/lib/lean") if p.is_dir())
assert (lib[0] / "TGLExt" / "AOracaoDeTomita.olean").is_file()
assert any((p / "Mathlib.olean").is_file() for p in lib), "Mathlib construido nao achado"
env = dict(os.environ, LEAN_PATH=";".join([str(SB / "out")] + [str(p) for p in lib]))
# Lean resolves a whole root (TGLExt) in the FIRST path entry that has it: the sandbox output must hold the sealed modules too.
# They enter as hard links (same volume; nothing is copied and nothing is written through them); the first run of 14/12 failed without this.
n_links = 0
for src in (lib[0] / "TGLExt").rglob("*"):
    if src.is_file():
        dst = SB / "out" / "TGLExt" / src.relative_to(lib[0] / "TGLExt")
        dst.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.link(src, dst)
        except OSError:
            shutil.copyfile(src, dst)
        n_links += 1
for src in lib[0].glob("TGLExt.*"):
    if src.is_file():
        try:
            os.link(src, SB / "out" / src.name)
        except OSError:
            shutil.copyfile(src, SB / "out" / src.name)
print("modulos selados ligados na saida da oficina: %d arquivos" % n_links, flush=True)
cands = {}
for it in man["arquivos"]:
    if it.get("no_head") and it["path"].endswith(".lean") and "/TGLExt/" in it["path"]:
        nome = it["path"].rsplit("/", 1)[-1][:-5]
        b = (cong / "ramo_do_autor" / it["guardado_como"]).read_bytes()
        assert hashlib.sha256(b).hexdigest() == it["sha256"]
        (SB / "TGLExt" / (nome + ".lean")).write_bytes(b)
        imps = re.findall(r"(?m)^import\s+TGLExt\.(\S+)", b.decode("utf-8"))
        cands[nome] = {"sha256": it["sha256"], "imports": imps}
ordem, falta = [], dict(cands)
while falta:
    prontos = [n for n, c in falta.items() if all(i not in falta for i in c["imports"])]
    assert prontos, "ciclo de imports"
    for n in sorted(prontos):
        ordem.append(n)
        del falta[n]
print("oficina:", SB, "| ordem:", ordem, flush=True)
res = {"quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "por": "claude-c1", "instantaneo": cong.name, "head": man["head"],
       "kernel_construido": str(KB), "oficina": str(SB), "toolchain": (KB / "lean-toolchain").read_text(encoding="utf-8").strip(), "modulos": []}
todos_ok = True
for n in ordem:
    t0 = time.time()
    r = subprocess.run([LEAN, "-o", str(SB / "out" / "TGLExt" / (n + ".olean")), str(SB / "TGLExt" / (n + ".lean"))],
                       cwd=str(SB), env=env, capture_output=True, timeout=3000)
    saida = (r.stdout + r.stderr).decode("utf-8", "replace")
    ok = r.returncode == 0 and (SB / "out" / "TGLExt" / (n + ".olean")).is_file()
    todos_ok &= ok
    res["modulos"].append({"modulo": n, "sha256": cands[n]["sha256"], "rc": r.returncode, "segundos": round(time.time() - t0, 1), "ok": ok,
                           "erros": len(re.findall(r"(?m): error", saida)), "avisos": len(re.findall(r"(?m): warning", saida)),
                           "sorry_no_log": "sorry" in saida, "cauda": saida[-600:]})
    print("  %-34s rc %s | %.0f s | %s" % (n, r.returncode, time.time() - t0, "ok" if ok else "FALHOU: " + saida[-300:].replace("\n", " ")), flush=True)
if todos_ok:
    aud = SB / "AuditCandidatos.lean"
    aud.write_text("import Lean\n" + "".join("import TGLExt.%s\n" % n for n in ordem) + """open Lean Elab Command

run_cmd do
  let env ← getEnv
  let mods : List Name := [%s]
  for m in mods do
    let some idx := env.getModuleIdx? m | throwError m!"modulo ausente: {m}"
    let mut n := 0
    let mut fora := 0
    for (c, _) in env.constants.map₁.toList do
      if env.getModuleIdxFor? c == some idx && !c.isInternal then
        let ax ← Lean.collectAxioms c
        n := n + 1
        let extra := ax.filter (fun a => a != ``propext && a != ``Classical.choice && a != ``Quot.sound)
        if extra.size > 0 then
          fora := fora + 1
          logInfo m!"CAND_AXIOMA_FORA {c} {extra}"
    logInfo m!"CAND_MODULO {m} decl={n} fora_do_trio={fora}"
""" % ", ".join("`TGLExt.%s" % n for n in ordem), encoding="utf-8")
    t0 = time.time()
    r = subprocess.run([LEAN, str(aud)], cwd=str(SB), env=env, capture_output=True, timeout=3000)
    saida = (r.stdout + r.stderr).decode("utf-8", "replace")
    linhas = re.findall(r"CAND_MODULO (\S+) decl=(\d+) fora_do_trio=(\d+)", saida)
    res["auditoria"] = {"rc": r.returncode, "segundos": round(time.time() - t0, 1), "modulos": [{"modulo": a, "declaracoes": int(b), "fora_do_trio": int(c)} for a, b, c in linhas],
                        "fora": re.findall(r"CAND_AXIOMA_FORA (.*)", saida)[:40], "cauda": saida[-700:] if (r.returncode != 0 or len(linhas) != len(ordem)) else ""}
    print("  auditoria rc %s | %.0f s | %s" % (r.returncode, time.time() - t0, linhas if linhas else saida[-400:].replace("\n", " ")), flush=True)
res["veredito"] = ("CANDIDATOS_COMPILAM_CONTRA_O_KERNEL_DA_V417__AXIOMAS_NO_TRIO" if todos_ok and res.get("auditoria", {}).get("rc") == 0
                   and len(res["auditoria"]["modulos"]) == len(ordem) and all(m["fora_do_trio"] == 0 for m in res["auditoria"]["modulos"])
                   else ("CANDIDATOS_COMPILAM__AUDITORIA_DE_AXIOMAS_NAO_CONCLUIDA" if todos_ok else "HA_CANDIDATO_QUE_NAO_COMPILA"))
out = cong / ("RESULTADO_OFICINA_%s.json" % STAMP)
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("veredito:", res["veredito"], "|", out.name, flush=True)
