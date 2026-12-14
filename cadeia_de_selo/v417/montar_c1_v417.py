# -*- coding: utf-8 -*-
"""montar_c1_v417.py -- the house modules written by the management for the v417 (candidatas_c1\\<Name>.lean, listed in MODULOS below),
to the kernel form: the source itself (it is written without process words and without commands that print), copied to
limpas\\TGLExt\\<Name>.lean and integradas\\TGLExt\\<Name>.lean. The gate is the same as for the other house sources: no word of the
process in a comment, none of the tokens the program forbids in kernel code, no command that prints at compile time, imports only of the
sealed kernel, of the other new modules of the house and of Mathlib, a name not yet in the kernel nor among the other sources.
Writes PEDRAS_C1_v417.json (the modules come after the branch's and before the executor's in the order).
usage: python -I -B -X utf8 montar_c1_v417.py"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from montar_ramo_v417 import GATE, ISENTO, AUTOR, FORBIDDEN, segmentos, strip  # noqa: E402  (the same gate as the branch's modules)

MODULOS = ["AConjugacaoInverteOGradiente", "OBitDoSentido", "AMaquinaLeOProprioCodigo", "ABuscaQueLeOsCodigos", "ONaoEORelogio"]
SRC = os.path.join(HERE, "candidatas_c1")
K = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"
sha = lambda b: hashlib.sha256(b).hexdigest()
rd = lambda p: open(p, "rb").read()
ramo = json.load(open(os.path.join(HERE, "PEDRAS_RAMO_v417.json"), encoding="utf-8"))
man = json.load(open(os.path.join(HERE, "MANIFESTO_FONTES_v417.json"), encoding="utf-8"))
outros = set(x["modulo"] for x in ramo["pedras"]) | set(man["executor"]["na_ordem_de_dependencia"])
kern = set()
for dp, ds, fs in os.walk(K):
    ds[:] = [d for d in ds if d != ".lake"]
    for f in fs:
        if f.endswith(".lean"):
            kern.add(os.path.relpath(os.path.join(dp, f), K).replace(os.sep, "/")[:-5].replace("/", "."))
pedras, ok_all = [], True
for name in MODULOS:
    b = rd(os.path.join(SRC, name + ".lean"))
    t = b.decode("utf-8")
    assert "\r" not in t
    code = strip(t)
    coms = [x for k, x in segmentos(t) if k != "code"]
    hist = sorted(set(w.group(0) for x in coms for w in GATE.finditer(ISENTO.sub("", x))))
    autor = sorted(set(w.group(0) for x in coms for w in AUTOR.finditer(x)))
    forb = [x for x in FORBIDDEN if re.search(r"\b%s\b" % re.escape(x), code)]
    cmds = sorted(set(re.findall(r"(?m)^\s*(#[a-z_]+)", code)))
    imps = re.findall(r"(?m)^import[ \t]+(\S+)", t)
    imps_ok = all(i in kern or (i.startswith("TGLExt.") and (i[7:] in outros or i[7:] in MODULOS)) or i.split(".")[0] in ("Mathlib", "Init", "Std", "Lean", "Batteries", "Aesop", "Qq") for i in imps)
    nome_livre = ("TGLExt." + name) not in kern and name not in outros
    ns_ok = re.search(r"(?m)^namespace TGLExt\.%s\s*$" % re.escape(name), t) is not None
    teoremas = len(re.findall(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)?(?:theorem|lemma)\s", code))
    ok = not hist and not autor and not forb and not cmds and imps_ok and nome_livre and ns_ok and teoremas > 0
    ok_all &= ok
    print("%-34s processo=%s autor=%s proibidos=%s comandos=%s imports_ok=%s nome_livre=%s namespace_ok=%s | teoremas %d | %d B" % (
        name, hist or "-", autor or "-", forb or "-", cmds or "-", imps_ok, nome_livre, ns_ok, teoremas, len(b)))
    paths = {}
    for pasta in ("integradas", "limpas"):
        p = os.path.join(HERE, pasta, "TGLExt", name + ".lean")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(b)
        paths[pasta] = p
    pedras.append({"modulo": name, "rel": "TGLExt/%s.lean" % name, "origem": "gerencia", "fonte_oficina": os.path.join(SRC, name + ".lean"), "sha256_oficina": sha(b),
                   "fonte_integrada": paths["integradas"], "sha256_integrada": sha(b), "fonte_limpa": paths["limpas"], "sha256_limpa": sha(b),
                   "mudancas": {"linhas_print": 0}, "comentarios_removidos": 0, "teoremas": teoremas,
                   "imports_da_casa": [i[7:] for i in imps if i.startswith("TGLExt.") and i[7:] in outros]})
if not ok_all:
    raise SystemExit("algum modulo nao passou no portao: PEDRAS_C1_v417.json NAO foi escrito")
rec = {"contrato": "PEDRAS_C1_v417_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "pedras": pedras}
bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
P = os.path.join(HERE, "PEDRAS_C1_v417.json")
with open(P + ".tmp", "wb") as f:
    f.write(bts)
os.replace(P + ".tmp", P)
print("PEDRAS_C1_v417.json: %d pedras | sha16 %s" % (len(pedras), sha(bts)[:16]))
