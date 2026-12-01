# -*- coding: utf-8 -*-
"""depois_da_caixa_v416.py -- the steps between a sandbox pass and the short run, in order, each one stopping the chain if it fails:
the flags of the newest audit (membership by source module), the page with its final counts, the candidate, the house guard of
private material (before the run), the dry rehearsal and the «nothing was lost» check. Prints one line per step.
usage: python -X utf8 depois_da_caixa_v416.py <draft_pt.md> <draft_en.md>"""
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


def passo(nome, args, saida=None):
    t0 = time.time()
    r = subprocess.run([PY, "-X", "utf8"] + args, cwd=HERE, capture_output=True)
    out = (r.stdout + r.stderr).decode("utf-8", "replace")
    if saida:
        open(os.path.join(HERE, saida), "w", encoding="utf-8", newline="\n").write(out)
    print("%-22s rc %d | %3.0f s | %s" % (nome, r.returncode, time.time() - t0, " ".join(out.strip().split("\n")[-1].split())[:230]), flush=True)
    return r.returncode, out


bld = sorted(glob.glob(os.path.join(HERE, "kernel", "RECIBO_KERNEL_CANDIDATO_v416_*.json")))[-1]
aud = bld.replace("RECIBO_KERNEL_", "RECIBO_AUDIT_")
assert os.path.isfile(aud), "the newest sandbox pass has no audit receipt"
B, A = js(bld), js(aud)
assert B["rc"] == 0 and A["rc"] == 0 and not A["perdidas"] and not A["fora_do_trio"] and A["sorryAx_no_log"] == 0 and A.get("nao_lidas") == [], "the sandbox pass is not clean"
print("caixa: %s | decl %d thm %d fora %d | novas %d perdidas %d | entradas %d" % (os.path.basename(bld)[-20:-5], A["cobertura"]["decl"], A["cobertura"]["thm"],
                                                                                 A["cobertura"]["fora_do_trio"], A["novas"], A["perdidas"], B["entradas_do_hash"]), flush=True)
stamp = time.strftime("%Y%m%d_%H%M%S")
for f in ("FLAGS_v416.json", "FLAGS_v416_RELATORIO.json"):
    p = os.path.join(HERE, "kernel", f)
    if os.path.isfile(p):
        shutil.copyfile(p, "%s.bak_%s" % (p, stamp))
rc, _ = passo("bandeiras", [os.path.join(os.path.dirname(HERE), "v415", "kernel", "bandeiras_v415.py"), "--audit", A["log"], "--base", NOS_CORE, "--modulos-de",
                            "PEDRAS_v416.json", "--tag", "416", "--out", os.path.join("kernel", "FLAGS_v416.json"), "--pertenca", "fonte", "--sobrescrever"])
F = js(os.path.join(HERE, "kernel", "FLAGS_v416.json"))
if rc != 0 or not all(F["checagens"].values()) or F["log_sha256"] != A["log_sha256"]:
    raise SystemExit("as bandeiras nao fecharam")
print("bandeiras: %d | escada %s" % (F["n_flags"], F["escada"]), flush=True)
for nome, args, saida in (("pagina", ["preencher_pagina_v416.py", sys.argv[1], sys.argv[2]], None),
                          ("candidato", ["gerar_candidato_v416.py"], "gerar_candidato_v416_saida.txt"),
                          ("guarda privada (pre)", ["guarda_privada_v416.py", "--fase", "pre"], None),
                          ("ensaio a seco", ["ensaio_a_seco_v416.py"], "ensaio_a_seco_v416_saida.txt")):
    rc, _ = passo(nome, args, saida)
    if rc != 0:
        raise SystemExit("parou em: " + nome)
C = js(os.path.join(HERE, "CANDIDATO_v416.json"))
E = js(sorted(glob.glob(os.path.join(HERE, "ENSAIO_A_SECO_v416_*.json")))[-1])
print("candidato sha16 %s | %d bytes | remendos %d | ensaio do mesmo candidato: %s | ENSAIO PASSOU: %s" % (
    C["sha256"][:16], C["bytes"], C["n_remendos"], E["candidato_sha256"] == C["sha256"], E["passou"]), flush=True)
if not (E["passou"] is True and E["candidato_sha256"] == C["sha256"]):
    raise SystemExit("o ensaio a seco nao passou")
rc, _ = passo("nada se perdeu", ["-B", "conferir_nada_se_perdeu_v416.py"], "conferir_nada_se_perdeu_v416_saida.txt")
N = js(os.path.join(HERE, "NADA_SE_PERDEU_v416.json"))
print("nada se perdeu: %s | %s de %s teoremas das fontes no kernel candidato" % (N["nada_se_perdeu"], N["total"]["no_audit_no_trio"], N["total"]["teoremas_na_fonte_congelada"]), flush=True)
if rc != 0 or N["nada_se_perdeu"] is not True or N["candidato_sha256"] != C["sha256"]:
    raise SystemExit("o conferidor do «nada se perdeu» nao fechou")
print("PRONTO PARA A RODADA CURTA", flush=True)
