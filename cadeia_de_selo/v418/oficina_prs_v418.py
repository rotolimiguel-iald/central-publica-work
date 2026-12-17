# -*- coding: utf-8 -*-
"""oficina_prs_v418.py -- (gerencia c1) compiles everything the frozen PRs bring to the kernel against the kernel BUILT by the complete
run of the v417 (reading its .olean files; nothing is written there), in the order of the imports, with several workers.
Union of the new Lean files of the latest congelado_prs_* (precedence 1, 5, 7, 9, 6, 4 when two PRs bring the same path; PR 4 enters
only with the workshop modules whose name the sealed kernel does not have). Files a PR MODIFIES (status M) are not compiled: they are
listed for decision. A module whose import does not exist (neither sealed nor in the union) is not compiled; a module whose dependency
failed is marked blocked. At the end every declaration of the modules that compiled is audited for axioms outside the trio.
Result: RESULTADO_OFICINA_PRS_<stamp>.json in the snapshot folder. usage: python -B -X utf8 oficina_prs_v418.py [workers]"""
import concurrent.futures as cf
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
NW = int(sys.argv[1]) if len(sys.argv) > 1 else 8
V = Path(__file__).resolve().parent
KB = Path(r"C:\t\k417\rodada\tgl_kernel")
LEAN = r"C:\Users\rotol\.elan\bin\lean.exe"
STAMP = time.strftime("%Y%m%d_%H%M%S")
cong = sorted(p for p in V.glob("congelado_prs_*") if (p / "MANIFESTO_PRS.json").is_file())[-1]
man = json.loads((cong / "MANIFESTO_PRS.json").read_text(encoding="utf-8"))
lib = [KB / ".lake" / "build" / "lib" / "lean"] + sorted(p for p in (KB / ".lake" / "packages").glob("*/.lake/build/lib/lean") if p.is_dir())
selados = {str(p.relative_to(lib[0]).with_suffix("")).replace("\\", "/") for p in (lib[0] / "TGLExt").rglob("*.olean")}
ORDEM = ["1", "5", "7", "9", "6", "4"]
uniao, modificados, conflitos, copias_de_selado = {}, [], [], []
for n in ORDEM:
    for it in man["prs"].get(n, {}).get("arquivos", []):
        if it["rel"].startswith("tomita_oficina/TGLExt/"):
            rel = "TGLExt/" + it["rel"].split("/TGLExt/", 1)[1]
            if rel[:-5] in selados:
                copias_de_selado.append(rel)
                continue
        elif it["kernel"]:
            rel = it["rel"]
        else:
            continue
        if not rel.endswith(".lean"):
            continue
        if it["kernel"] and it["status"].startswith("M"):
            modificados.append({"pr": n, "rel": rel, "sha256": it["sha256"]})
            continue
        if rel in uniao:
            if uniao[rel]["sha256"] != it["sha256"]:
                conflitos.append({"rel": rel, "fica": uniao[rel]["pr"], "descartado": n})
            continue
        uniao[rel] = {"pr": n, "sha256": it["sha256"], "fonte": cong / ("pr" + n) / it["rel"]}
ja_selado = [r for r in uniao if r[:-5] in selados]
for r in ja_selado:
    del uniao[r]
print("instantaneo %s | modulos novos na uniao: %d | modificados (nao compilados): %d | conflitos: %d | copias de selado no PR 4: %d | novos cujo nome ja' e' selado: %d"
      % (cong.name, len(uniao), len(modificados), len(conflitos), len(copias_de_selado), len(ja_selado)), flush=True)

SB = Path(r"C:\t\k418") / ("of_" + STAMP)
(SB / "src").mkdir(parents=True)
(SB / "out" / "TGLExt").mkdir(parents=True)
shutil.copyfile(KB / "lean-toolchain", SB / "lean-toolchain")
for src in (lib[0] / "TGLExt").rglob("*"):
    if src.is_file():
        dst = SB / "out" / "TGLExt" / src.relative_to(lib[0] / "TGLExt")
        dst.parent.mkdir(parents=True, exist_ok=True)
        try:
            os.link(src, dst)
        except OSError:
            shutil.copyfile(src, dst)
for src in lib[0].glob("TGLExt.*"):
    if src.is_file():
        try:
            os.link(src, SB / "out" / src.name)
        except OSError:
            shutil.copyfile(src, SB / "out" / src.name)
env = dict(os.environ, LEAN_PATH=";".join([str(SB / "out")] + [str(p) for p in lib]))
mods = {}
for rel, u in uniao.items():
    b = u["fonte"].read_bytes()
    assert hashlib.sha256(b).hexdigest() == u["sha256"]
    alvo = SB / "src" / rel
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.write_bytes(b)
    imps = ["TGLExt/" + i.replace(".", "/") + ".lean" for i in re.findall(r"(?m)^(?:public\s+)?import\s+TGLExt\.(\S+)", b.decode("utf-8", "replace"))]
    deps = [i for i in imps if i in uniao]
    aus = [i for i in imps if i not in uniao and i[:-5] not in selados]
    mods[rel] = {"pr": u["pr"], "sha256": u["sha256"], "deps": deps, "ausentes": aus, "estado": "IMPORT_AUSENTE" if aus else "ESPERA"}
trava = threading.Lock()
t_ini = time.time()


def compila(rel):
    saida_p = SB / "out" / (rel[:-5] + ".olean")
    saida_p.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    try:
        r = subprocess.run([LEAN, "-o", str(saida_p), str(SB / "src" / rel)], cwd=str(SB), env=env, capture_output=True, timeout=2400)
        txt = (r.stdout + r.stderr).decode("utf-8", "replace")
        rc = r.returncode
    except subprocess.TimeoutExpired:
        txt, rc = "TIMEOUT", -9
    ok = rc == 0 and saida_p.is_file()
    return rel, ok, rc, round(time.time() - t0, 1), txt


feitos = 0
with cf.ThreadPoolExecutor(max_workers=NW) as ex:
    correndo = {}
    while True:
        with trava:
            for rel, m in mods.items():
                if m["estado"] == "ESPERA":
                    est = [mods[d]["estado"] for d in m["deps"]]
                    if any(e in ("FALHOU", "BLOQUEADO", "IMPORT_AUSENTE") for e in est):
                        m["estado"] = "BLOQUEADO"
                    elif all(e == "OK" for e in est) and len(correndo) < NW * 2:
                        m["estado"] = "CORRENDO"
                        correndo[ex.submit(compila, rel)] = rel
        if not correndo:
            if not any(m["estado"] == "ESPERA" for m in mods.values()):
                break
            time.sleep(0.2)
            continue
        prontos, _ = cf.wait(list(correndo), timeout=5, return_when=cf.FIRST_COMPLETED)
        for f in prontos:
            rel, ok, rc, seg, txt = f.result()
            del correndo[f]
            m = mods[rel]
            m.update(estado="OK" if ok else "FALHOU", rc=rc, segundos=seg, erros=len(re.findall(r": error", txt)),
                     usa_sorry="declaration uses 'sorry'" in txt or "sorry" in txt.lower() and "warning" in txt.lower(), cauda="" if ok else txt[-500:])
            feitos += 1
            if not ok or feitos % 25 == 0:
                print("  [%4d/%d | %5.0f s] %s %s%s" % (feitos, len(mods), time.time() - t_ini, "ok    " if ok else "FALHOU", rel[7:],
                                                      "" if ok else " | " + " ".join(txt[-260:].split())), flush=True)
cont = {}
for m in mods.values():
    cont[m["estado"]] = cont.get(m["estado"], 0) + 1
print("compilacao: %s | %.0f s" % (cont, time.time() - t_ini), flush=True)
oks = sorted(r for r, m in mods.items() if m["estado"] == "OK")
aud = {"rc": None}
if oks:
    nomes = ["TGLExt." + r[7:-5].replace("/", ".") for r in oks]
    ap = SB / "AuditPRs.lean"
    ap.write_text("import Lean\n" + "".join("import %s\n" % n for n in nomes) + """open Lean Elab Command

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
""" % ", ".join("`" + n for n in nomes), encoding="utf-8")
    t0 = time.time()
    r = subprocess.run([LEAN, str(ap)], cwd=str(SB), env=env, capture_output=True, timeout=7200)
    txt = (r.stdout + r.stderr).decode("utf-8", "replace")
    linhas = re.findall(r"CAND_MODULO (\S+) decl=(\d+) fora_do_trio=(\d+)", txt)
    aud = {"rc": r.returncode, "segundos": round(time.time() - t0, 1), "modulos_auditados": len(linhas), "declaracoes": sum(int(b) for _a, b, _c in linhas),
           "fora_do_trio": sum(int(c) for _a, _b, c in linhas), "por_modulo": {a: [int(b), int(c)] for a, b, c in linhas},
           "fora": re.findall(r"CAND_AXIOMA_FORA (.*)", txt)[:60], "cauda": "" if (r.returncode == 0 and len(linhas) == len(nomes)) else txt[-900:]}
    print("auditoria: rc %s | %s modulos | %s declaracoes | fora do trio %s | %.0f s" % (aud["rc"], aud["modulos_auditados"], aud["declaracoes"], aud["fora_do_trio"], aud["segundos"]), flush=True)
por_pr = {}
for rel, m in mods.items():
    d = por_pr.setdefault(m["pr"], {})
    d[m["estado"]] = d.get(m["estado"], 0) + 1
res = {"quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "por": "claude-c1", "instantaneo": cong.name, "kernel_construido": str(KB), "oficina": str(SB), "workers": NW,
       "contagem": cont, "por_pr": por_pr, "modificados_nao_compilados": modificados, "conflitos": conflitos, "copias_de_selado_no_pr4": copias_de_selado,
       "novos_com_nome_ja_selado": ja_selado, "auditoria": aud, "modulos": {r: {k: v for k, v in m.items()} for r, m in mods.items()}}
out = cong / ("RESULTADO_OFICINA_PRS_%s.json" % STAMP)
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("por PR:", por_pr)
print("resultado:", out.name, flush=True)
