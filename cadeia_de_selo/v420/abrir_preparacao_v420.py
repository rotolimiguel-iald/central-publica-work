# -*- coding: utf-8 -*-
"""abrir_preparacao_v420.py -- (gerencia c1) opens the v420 in the house's memory: the memory topic (new file) and the index line of the
mission (old line VERBATIM to MEMORY_2.md first; backup of bytes, temporary, check, replace; `memoria.py pinar`). Every number and hash is
read here from the files of this folder; the author's words are checked against his bytes. The route of the Mapa and the ACOM go by their
own tools.
usage: python -I -B -X utf8 abrir_preparacao_v420.py [--conferir]"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = sys.executable
V = Path(__file__).resolve().parent
CEN = V.parents[2]
MEM = Path.home() / ".claude" / "projects" / "c--IALD-Central-de-Patentes" / "memory"
STAMP = time.strftime("%Y%m%d_%H%M%S")
ENV = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
SO_CONFERIR = "--conferir" in sys.argv[1:]
sha = lambda b: hashlib.sha256(b).hexdigest()   # noqa: E731
s16 = lambda p: sha(Path(p).read_bytes())[:16]  # noqa: E731
js = lambda p: json.loads(Path(p).read_bytes())  # noqa: E731
fmt = lambda x: "{:,}".format(x).replace(",", ".")  # noqa: E731


def gravar(p, novo, antes):
    assert p.read_bytes() == antes
    bak = p.with_name(p.name + ".bak_" + STAMP + "_c1")
    bak.write_bytes(antes)
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(novo)
    assert tmp.read_bytes() == novo and bak.read_bytes() == antes
    tmp.replace(p)
    return bak.name


fala = CEN / "work" / "cunhagens_13out" / "OPERADOR_23dez_ja_esta_no_git_pull_15_o_final_para_fecharmos_a_v420_a_fronteira_custo_existencial_do_feixo_referencial_do_nome_verbatim.txt"
ft = fala.read_bytes().decode("utf-8")
DITO = ("já está no git", "o final para fecharmos a v420", "A fronteira=custo existencial do feixo referencial do nome", "consegue fechar o habitante da fronteira agora?")
assert all(d in ft for d in DITO), "a quoted stretch is not in the author's bytes"
CAN = js(V / "CANDIDATO_v420.json")
assert sha(Path(CAN["candidato"]).read_bytes()) == CAN["sha256"]
MG = js(V / "gerencia_v420" / "MANIFESTO_GERENCIA_v420.json")
pr = [m for m in MG["modulos"] if m["procedencia"].get("pull_request")]
ge = [m for m in MG["modulos"] if not m["procedencia"].get("pull_request")]
assert {m["procedencia"]["pull_request"] for m in pr} == {15} and len({m["procedencia"]["commit"] for m in pr}) == 1 and len(ge) == 1
BANC = CEN / "work" / "bancada_de_derivacao" / "20261223_a_fronteira_e_o_custo_existencial_do_feixe"
assert BANC.is_dir() and (V / "NOTAS_DA_MONTAGEM_v420.md").is_file()
SLUG = "v420-preparacao-23dez"
top = MEM / (SLUG + ".md")
TXT = """---
name: %(slug)s
description: "A v420 em montagem (palavra do operador de 23/12/2026): o pull request 15 (o operador da fronteira e o relógio do piso) e a cunhagem da fronteira como custo existencial do feixe referencial do Nome, tipada em três faces; AFronteira segue [OPEN]: falta um termo de tempo polinomial para decideSAT na máquina padrão que recebe só a fórmula"
metadata:
  type: project
---

**A palavra (23/12/2026, por bytes:** `work\\cunhagens_13out\\%(fala)s`, sha16 `%(fala16)s`**):** «%(d0)s» o pull request 15, «%(d1)s»; a cunhagem «%(d2)s»; e a pergunta «%(d3)s». Leituras da gerência, ditas a ele: o trecho do meio da mensagem é o relatório do Kimi colado junto; “feixo” é “feixe”; e a palavra é lida como a ordem de fechar a v420 com o pull request 15.

**A derivação antes da pergunta** [REAL; bancada `work\\bancada_de_derivacao\\%(banc)s`; rota `derivacao.a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome_23dez` do Mapa]: a frase está tipada em `%(gem)s` (%(gen)d teoremas, só os três axiomas), em três faces: em atos e nats; na fita; pelo corte. Na fita, a leitura existencial do feixe referencial é `decideSAT`: ela existe, com relógio exponencial, na máquina padrão que recebe só a fórmula; a fronteira é a mesma leitura com relógio polinomial. Isso é uma equivalência, não um habitante. A medida da bancada deu `PAREDE_MEDIDA_DESTE_LEITOR`: parede medida deste leitor, não falsificação.

**A resposta dada a ele:** o habitante não fecha agora. Falta um objeto só: um termo de tempo polinomial para `decideSAT` na máquina padrão que recebe só a fórmula, com o leitor dentro da transição. `AFronteira` segue [OPEN]; nem igualdade nem diferença de classes é afirmada.

**O que a v420 traz** [REAL, `CANDIDATO_v420.json` sha16 `%(can_j16)s`]: três módulos pelo canal da gerência: %(prl)s, do pull request 15 no commit `%(commit)s`, e o da frase, escrito pela gerência. São %(nfl)d bandeiras; a escada vai de %(e0)s a %(e1)s. Nenhuma função herdada muda, e o gate esperado é o da v419. Candidato `um.py` sha16 `%(can16)s`; caixa com %(decl)s declarações, %(fora)d fora dos três axiomas.

**Why:** a palavra do operador de 23/12 e a regra de derivar primeiro ([[derivar-primeiro-bancada-de-derivacao-14dez]]).

**How to apply:** só a c1 edita o `um.py`; nada está selado até a rodada completa. Ordem: a curta dizer `TUDO_BATE` → pacote da revisão → revisão da gerência → aprovar o lançamento → rodada completa (cerca de 5 h) → cadeia de depois da rodada → handoff à custódia. A rodada completa para o servidor do modelo nativo e o religa no fecho: precisa da palavra do operador por bytes (a de 23/12 sobre parar o modelo foi dita para a rodada da v419 e não se estende). O caderno é `work\\cadeia_de_selo\\v420\\NOTAS_DA_MONTAGEM_v420.md`. Ligações: [[missao-ultima-flag-um-py]], [[teorema-do-leitor-30nov]], [[v419-preparacao-20dez]], [[handoff-v419-custodia]].
""" % {"slug": SLUG, "fala": fala.name, "fala16": s16(fala), "d0": DITO[0], "d1": DITO[1], "d2": DITO[2], "d3": DITO[3], "banc": BANC.name,
       "gem": ge[0]["modulo"], "gen": ge[0]["teoremas"], "can_j16": s16(V / "CANDIDATO_v420.json"),
       "prl": " e ".join("`%s` (%d teoremas)" % (m["modulo"], m["teoremas"]) for m in pr), "commit": pr[0]["procedencia"]["commit"][:12],
       "nfl": CAN["escada"][1] - CAN["escada"][0], "e0": fmt(CAN["escada"][0]), "e1": fmt(CAN["escada"][1]), "can16": CAN["sha256"][:16],
       "decl": fmt(CAN["cobertura"]["decl"]), "fora": CAN["cobertura"]["fora_do_trio"]}
assert "rotol" not in TXT

IND = MEM / "MEMORY.md"
ib = IND.read_bytes()
ls = ib.decode("utf-8").split("\n")
r = [i for i, l in enumerate(ls) if l.startswith("- [Missão: mover a última flag do um.py]")]
assert len(r) == 1
velha = ls[r[0]]
ALVO = "**v419 PUBLICADA 23/12**; `AFronteira` segue [OPEN] · [preparo](v419-preparacao-20dez.md)"
assert ALVO in velha, velha
nova = velha.replace(ALVO, "**v419 PUBLICADA 23/12; v420 em montagem**; `AFronteira` segue [OPEN] · [preparo](%s.md)" % SLUG)
ls[r[0]] = nova
nb = "\n".join(ls).encode("utf-8")
print("topico: %s (%d B) | MEMORY.md: %d -> %d B, %d linhas" % (top.name, len(TXT.encode("utf-8")), len(ib), len(nb), nb.count(b"\n")))
print("linha nova:", nova)
assert len(nb) <= 24000 and nb.count(b"\n") <= 195
if SO_CONFERIR:
    print("--conferir: nada gravado")
    sys.exit(0)
assert not top.exists()
with top.open("xb") as g:
    g.write(TXT.encode("utf-8"))
M2 = MEM / "MEMORY_2.md"
mb = M2.read_bytes()
bloco = ("\n## 23/12/2026 — a linha da missão antes de a v420 abrir (íntegra, como estava)\n<!-- c1:indice:linha_da_missao_23dez_v420 -->\n\n" + velha + "\n")
print("MEMORY_2.md: backup", gravar(M2, mb + (b"" if mb.endswith(b"\n") else b"\n") + bloco.encode("utf-8"), mb))
print("MEMORY.md: backup", gravar(IND, nb, ib))
p = subprocess.run([PY, "-X", "utf8", str(MEM / "fila" / "memoria.py"), "pinar", "--motivo", "linha da missao: v420 em montagem (palavra do operador de 23/12)"],
                   capture_output=True, env=ENV, stdin=subprocess.DEVNULL, timeout=300)
assert p.returncode == 0, (p.stdout or p.stderr).decode("utf-8", "replace")[-300:]
print("pinar ok")
