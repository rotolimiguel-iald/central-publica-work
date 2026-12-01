# -*- coding: utf-8 -*-
"""montar_pedras_v415.py -- writes PEDRAS_v415.json: the stones of v415 in dependency order, each pinned by the sha256 of its
Kimi workshop source and of its clean (kernel) form, plus the register's own text (statements only).

Refuses unless every clean form passes the gate conferir_pedras_limpas_v415.py (same code as the workshop source integrated,
no history, no forbidden token) and the workshop source still has the sha256 the clean form was made from (the integrated
base in C:\\t\\k415\\oficina_v415\\src\\TGLExt must have been written from the current workshop file).
usage: python -X utf8 montar_pedras_v415.py <Name> [<Name> ...]"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
OFI = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi"
INT = r"C:\t\k415\oficina_v415\src\TGLExt"
CLEAN = os.path.join(HERE, "pedras_limpas", "TGLExt")
P = os.path.join(HERE, "PEDRAS_v415.json")
args = sys.argv[1:]
GER = [a.split("=", 1)[1] for a in args if a.startswith("--gerencia=")]    # modules written by the manager (no workshop source)
names = [a for a in args if not a.startswith("--")]
assert names and len(set(names + GER)) == len(names + GER)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
g = subprocess.run([sys.executable, "-X", "utf8", os.path.join(HERE, "conferir_pedras_limpas_v415.py")] + names, capture_output=True)
print(g.stdout.decode("utf-8", "replace"))
assert g.returncode == 0, "a clean form does not pass the gate"
HIST = re.compile(r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\bKimi\b|operador|gerência|gerencia|Codex|\bR[0-9]\b|NOTA D[OA]|PROVIS[OÓ]RI|candidat|sess[aã]o", re.I)
for m in GER:
    t = open(os.path.join(CLEAN, m + ".lean"), encoding="utf-8").read()
    assert not HIST.search(t), ("history in a manager module", m, HIST.findall(t)[:5])
    assert not re.search(r"\b(sorry|admit|axiom|native_decide|unsafe)\b", re.sub(r"/-.*?-/|--[^\n]*", " ", t, flags=re.S)), ("forbidden token", m)


FROZEN = os.path.join(HERE, "fontes_congeladas")   # a deposited workshop source frozen for the package (sha256 of the workshop's own receipt)


def src_of(name):
    """The workshop source of a stone: the frozen deposited copy when the package froze it, else the workshop file."""
    f = os.path.join(FROZEN, name + ".lean")
    return f if os.path.isfile(f) else os.path.join(OFI, name + ".lean")


def integrated_from_current(name):
    """The integrated base must be exactly the current workshop file with the house integration (imports, #print)."""
    raw = open(src_of(name), "rb").read().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    out = []
    for ln in raw.split(nl):
        m = re.fullmatch(r"import\s+([A-Za-z0-9_]+)\s*", ln)
        if m and not m.group(1).startswith("Mathlib"):
            out.append("import TGLExt." + m.group(1))
        elif ln.lstrip().startswith("#print"):
            continue
        else:
            out.append(ln)
    return nl.join(out).encode("utf-8") == open(os.path.join(INT, name + ".lean"), "rb").read()


rows = []
for n in names:
    assert integrated_from_current(n), ("the workshop source changed after it was integrated; integrate and clean again", n)
    rows.append({"modulo": n, "fonte_oficina": src_of(n), "sha256_oficina": sha(src_of(n)),
                 "fonte_limpa": os.path.join(CLEAN, n + ".lean"), "sha256_limpa": sha(os.path.join(CLEAN, n + ".lean"))})
ORIGEM_GER = {"AVacuidadeDosContratos": "gerencia (medida dos contratos)", "AMedidaDaHipoteseDoLaco": "gerencia (medida da hipotese do laco)",
              "AAlvoDoFechamentoComputacional": "gerencia (o alvo do gate: a maquina com o leitor, provado; a maquina sem o leitor, escrita e aberta)",
              "AMedidaDaHipoteseDaMontagem": "gerencia (medida da hipotese da montagem)",
              "AMedidaDaPonteDoDecisor": "gerencia (medida da hipotese da ponte do decisor)"}
for m in GER:
    rows.append({"modulo": m, "fonte_oficina": None, "sha256_oficina": None, "origem": ORIGEM_GER.get(m, "gerencia"),
                 "fonte_limpa": os.path.join(CLEAN, m + ".lean"), "sha256_limpa": sha(os.path.join(CLEAN, m + ".lean"))})
rec = {"quando": datetime.datetime.now().isoformat(timespec="seconds"), "pedras": rows,
       "texto_do_registro": {
           "veredito_sufixo": "THE_DESCENT_LAYERS_I_TO_IV__THE_PROCESS_ANSWERS_ONLY_WITH_A_WITNESS__SECOND_ROUTE_TO_THE_POLYNOMIAL_VERIFIER"
                              "__NAMED_CONTRACTS_MEASURED__THE_LOOP_OF_TENSION_RECORDS_AT_MOST_N"
                              "__THE_CONDITIONAL_ASSEMBLY_ITS_HYPOTHESIS_FALSE_ON_A_SATISFIABLE_FORMULA__THE_SEARCH_WITH_PRUNING_ANSWERS_ONLY_WITH_A_WITNESS"
                              "__THE_MACHINE_WITH_THE_READER_DECIDES_SAT__THE_MACHINE_WITHOUT_THE_READER_OPEN",
           "estatuto": "[REAL — o kernel (%d módulos novos de TGLExt), lido a cada rito; INPUT as leituras da descida]" % len(rows),
           "secoes_diz": [2, 3, 4, 5, 6],
           "limites": ["[OPEN] decidir SAT sem testemunha, em tempo polinomial, na máquina de fita (a máquina sem o leitor)",
                       "[OPEN] que a busca com a poda ache a solução sempre que ela existe, e em quanto tempo",
                       "[OPEN] que cada leitura de morte divida o resíduo e que, havendo solução, o eco venha",
                       "[OPEN] o transporte do processo para a fita, com o custo contado",
                       "[REAL] o enunciado do fecho da v392 não muda; o alvo do gate é a máquina com o leitor, provado por "
                       "`a_maquina_com_o_leitor_decide_SAT`; nenhuma destas pedras é termo da máquina sem o leitor"],
           "nao_diz": ["que algum processo, ou a máquina de Turing sem o leitor, decida SAT em tempo polinomial"]}}
b = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if os.path.exists(P):
    old = open(P, "rb").read()
    open("%s.bak_%s" % (P, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(old)
open(P + ".tmp", "wb").write(b)
os.replace(P + ".tmp", P)
print("PEDRAS_v415.json", len(rows), "pedras", hashlib.sha256(b).hexdigest()[:16])
