# -*- coding: utf-8 -*-
"""depois_da_caixa_v417.py -- the steps between a sandbox pass and the run, in order, each one stopping the chain if it fails: the flags
of the newest audit (membership by source module; the third-party declarations counted apart, without a flag), the pages of the P = nP
section, the page with its final counts, the candidate, the folder of the run (the pinned data), the tools of the run, the house guard
of private material (before the run), the dry rehearsal and the «nothing was lost» check. Prints one line per step.
usage: python -X utf8 depois_da_caixa_v417.py <draft_pt.md> <draft_en.md> [--sem-guarda]"""
import glob
import json
import os
import shutil
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
NOS_CORE = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json"
js = lambda p: json.load(open(p, encoding="utf-8"))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
assert len(ARGS) == 2, __doc__


def passo(nome, args, saida=None, isolado=False):
    t0 = time.time()
    r = subprocess.run([PY] + (["-I", "-B"] if isolado else []) + ["-X", "utf8"] + args, cwd=HERE, capture_output=True)
    out = (r.stdout + r.stderr).decode("utf-8", "replace")
    if saida:
        open(os.path.join(HERE, saida), "w", encoding="utf-8", newline="\n").write(out)
    print("%-24s rc %d | %4.0f s | %s" % (nome, r.returncode, time.time() - t0, " ".join(out.strip().split("\n")[-1].split())[:260]), flush=True)
    return r.returncode, out


bld = sorted(glob.glob(os.path.join(HERE, "kernel", "RECIBO_KERNEL_CANDIDATO_v417_*.json")))[-1]
aud = bld.replace("RECIBO_KERNEL_", "RECIBO_AUDIT_")
assert os.path.isfile(aud), "the newest sandbox pass has no audit receipt"
B, A = js(bld), js(aud)
assert B["rc"] == 0 and A["rc"] == 0 and not A["perdidas"] and not A["fora_do_trio"] and A["sorryAx_no_log"] == 0 and A.get("nao_lidas") == [], "the sandbox pass is not clean"
print("caixa: %s | decl %d thm %d fora %d | novas %d (da casa %d, de terceiros %d) perdidas %d | entradas %d" % (
    os.path.basename(bld)[-20:-5], A["cobertura"]["decl"], A["cobertura"]["thm"], A["cobertura"]["fora_do_trio"], A["novas"], A["novas_da_casa"],
    A["novas_de_terceiros"], A["perdidas"], B["entradas_do_hash"]), flush=True)
stamp = time.strftime("%Y%m%d_%H%M%S")
for f in ("FLAGS_v417.json", "FLAGS_v417_RELATORIO.json"):
    p = os.path.join(HERE, "kernel", f)
    if os.path.isfile(p):
        shutil.copyfile(p, "%s.bak_%s" % (p, stamp))
rc, _ = passo("bandeiras", [os.path.join("kernel", "bandeiras_v417.py"), "--audit", A["log"], "--base", NOS_CORE, "--modulos-de", "PEDRAS_v417.json", "--tag", "417",
                            "--out", os.path.join("kernel", "FLAGS_v417.json"), "--pertenca", "fonte", "--sobrescrever", "--terceiros-prefixo", "TGLExt.CLRSLean"])
F = js(os.path.join(HERE, "kernel", "FLAGS_v417.json"))
if rc != 0 or not all(F["checagens"].values()) or F["log_sha256"] != A["log_sha256"]:
    print("checagens:", F.get("checagens"), "| fora:", (F.get("fora_dos_modulos") or [])[:12])
    raise SystemExit("as bandeiras nao fecharam")
print("bandeiras: %d | escada %s | de terceiros (sem bandeira) %d" % (F["n_flags"], F["escada"], F["de_terceiros"]), flush=True)
PASSOS = [("paginas P = nP", ["gerar_paginas_pnp_v417.py"], None, True),
          ("pagina", ["preencher_pagina_v417.py", ARGS[0], ARGS[1]], None, True),
          ("candidato", ["-B", "gerar_candidato_v417.py"], "gerar_candidato_v417_saida.txt", False),
          ("pasta da rodada", ["preparar_rodada_v417.py"], "preparar_rodada_v417_saida.txt", True),
          ("ferramentas da rodada", ["derivar_rodada_v417.py"], None, True),
          ("guarda privada (pre)", ["guarda_privada_v417.py", "--fase", "pre"], "guarda_privada_v417_pre_saida.txt", False),
          ("ensaio a seco", ["ensaio_a_seco_v417.py"], "ensaio_a_seco_v417_saida.txt", False)]
for nome, args, saida, isolado in PASSOS:
    if nome.startswith("guarda") and "--sem-guarda" in sys.argv:
        print("%-24s PULADA a pedido (--sem-guarda): roda antes da rodada que sela" % nome, flush=True)
        continue
    rc, _ = passo(nome, args, saida, isolado)
    if rc != 0:
        raise SystemExit("parou em: " + nome)
C = js(os.path.join(HERE, "CANDIDATO_v417.json"))
E = js(sorted(glob.glob(os.path.join(HERE, "ENSAIO_A_SECO_v417_*.json")))[-1])
print("candidato sha16 %s | %d bytes | remendos %d | ensaio do mesmo candidato: %s | ENSAIO PASSOU: %s" % (
    C["sha256"][:16], C["bytes"], C["n_remendos"], E["candidato_sha256"] == C["sha256"], E["passou"]), flush=True)
if not (E["passou"] is True and E["candidato_sha256"] == C["sha256"]):
    raise SystemExit("o ensaio a seco nao passou")
rc, _ = passo("nada se perdeu", ["conferir_nada_se_perdeu_v417.py"], "conferir_nada_se_perdeu_v417_saida.txt", True)
N = js(os.path.join(HERE, "NADA_SE_PERDEU_v417.json"))
print("nada se perdeu: %s | casa %s de %s teoremas | terceiros %s de %s" % (N["nada_se_perdeu"], N["total"]["no_audit_no_trio"], N["total"]["teoremas_na_fonte_congelada"],
                                                                         N["terceiros"]["no_audit_no_trio"], N["terceiros"]["teoremas_no_original"]), flush=True)
if rc != 0 or N["nada_se_perdeu"] is not True or N["candidato_sha256"] != C["sha256"]:
    raise SystemExit("o conferidor do «nada se perdeu» nao fechou")
print("PRONTO PARA A RODADA", flush=True)
