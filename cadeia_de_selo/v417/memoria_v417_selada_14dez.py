# -*- coding: utf-8 -*-
"""memoria_v417_selada_14dez.py -- (gerencia c1) the memory of the manager after the seal of the v417: (1) the topic file
handoff-v417-custodia.md, new, with every hash read from the files here; (2) two lines of MEMORY.md (the mission line and the
handoff line), each replaced exactly once, the old lines going VERBATIM to MEMORY_2.md first (the rule of the two files); backup of
BYTES of each file touched, in the same folder; writing by temporary; the index stays under its ceiling; then the pin is renewed by
the queue's own tool.
usage: python -B -X utf8 memoria_v417_selada_14dez.py [--seco]"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
V = Path(__file__).resolve().parent
M1, M2, TOP = MEM / "MEMORY.md", MEM / "MEMORY_2.md", MEM / "handoff-v417-custodia.md"
TETO = 24000
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()   # noqa: E731
selo = json.loads((NOS / "um_absoluto_selo.json").read_text(encoding="utf-8"))
assert selo.get("um_version") == "v417" and selo["sha256"]["um.py"] == sha(NOS / "um.py"), "the Nos is not the sealed v417"
U16 = sha(NOS / "um.py")[:16]
RR = json.loads((V / "RODADA_v417_670d43c49b884215b77bd60fc42b7617.json").read_text(encoding="utf-8"))
assert RR["candidato_sha256"] == sha(NOS / "um.py") and RR["rc_final_do_lancador"] == 0 and RR["modo"] == "COMPLETA"
REC = json.loads((V / "RECIBO_HANDOFF_v417.json").read_text(encoding="utf-8"))
assert REC["handoff_sha256"] == sha(NOS / "HANDOFF_v417_CUSTODIA.md")
rev = (V / "REVISAO_FINAL_v417.md").read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
assert rev[0] == "VEREDITO: APROVADA_PELA_GERENCIA_POR_ORDEM_DO_AUTOR" and rev[1] == "UM_PY: %s" % sha(NOS / "um.py")
so = (NOS / "rodada_v417_stdout.txt").read_bytes().decode("utf-8", "replace")
import re
teor = re.search(r"teoremas limpos:\s*(\d+)/(\d+)", so)
assert teor and teor.group(1) == teor.group(2)

TOPICO = """---
name: handoff-v417-custodia
description: "HANDOFF v417 (14/12/2026): a igualdade clássica amarrada à fronteira, o eco e o zero modular na fita, o veredito na escala de β e o bit do sentido; selada por rodada completa desassistida, handoff no Nós; a custódia espera a palavra do operador sobre o B(n)"
metadata:
  type: project
---

**v417 SELADA em 14/12/2026, por rodada COMPLETA** (lido do selo e dos recibos por script, %(agora)s): um.py sha16 `%(u16)s` sobre a v416 `%(base16)s`; escada %(esc)s/%(esc)s no selo; 850 arquivos novos no kernel (161 módulos da casa: 48 do ramo do autor, 108 do executor e 5 da gerência; e 689 arquivos da biblioteca pública CLRS-Lean, citados, sem bandeira); gate `%(gate)s` (o da v416, lido de novo); selo sha16 `%(selo16)s` (`%(ts)s`); rodada `%(rid)s`, `RITO_RC=0`, `LANCADOR_RC=0`, %(seg)s s; autoteste do fecho rodado e aprovado; pilar calculado; 0 ritos reaproveitados.

**Por ordem do operador de 13/12/2026** (bytes em `work\\cunhagens_13out\\OPERADOR_13dez_eu_vou_dormir_rodar_a_versao_completa_de_forma_desassistida_ate_enviar_o_handoff_verbatim.txt`, sha16 `%(fala16)s`): a completa rodou desassistida até o handoff. A forma fixa «1: concordo» não foi pedida, e ele não leu a página na forma final: o que quiser mudar entra na versão seguinte ou numa rodada nova, por ordem dele.

**O handoff:** `Nós\\HANDOFF_v417_CUSTODIA.md` sha16 `%(ho16)s` (conferência LIMPA, 93 marcadores); bloco «v417 SELADA» na `MEMORIA_DA_LINHAGEM.md` e adendo no `DESENHO_DO_FECHAMENTO_QG.md`; parecer `work\\cadeia_de_selo\\v417\\REVISAO_FINAL_v417.md` sha16 `%(rev16)s` (APROVADA 39/39); Atlas e índice vivo atualizados por `atlas_indice.py v417`.

**A custódia** [DECLARADO por ela, mensagem de 14/12]: conferiu o handoff e planejou a esteira, mas NÃO começou. A gravação de `BN_DISPENSADO_v417.json` como leitura dela foi recusada pela guarda de permissões da sessão dela; ela espera a palavra do operador sobre o B(n), dada na sessão da custódia. **A gerência não grava esse arquivo por ela** (a recusa vale para o ato, não para quem o faz).

**O que a conferência achou** [REAL]: a primeira passagem do conferidor disse NAO_BATE, 61 de 62, por defeito de ferramenta da gerência: quatro ferramentas esperavam no selo o bloco `selftest_inheritance_v417`, que o programa só grava quando o autoteste é herdado. Corrigida a leitura, TUDO_BATE 62 de 62, com o mesmo candidato, a mesma rodada e o mesmo selo; só então a versão foi instalada. Está dito no handoff, na linhagem e no parecer.

**Pendências só do operador:** a palavra sobre o B(n) (na sessão da custódia); a leitura da página na forma final; o Zenodo; as respostas de `work\\cadeia_de_selo\\v417\\RESPONDER_AQUI_um_py_v417.md` (a pedra da fórmula; «tipo II» e «a passagem»; a redação da frase herdada da v409; a ponte como torção de Cartan).

**O que segue aberto na teoria** [OPEN]: a fronteira na língua clássica (`AFronteira`), que esta versão prova equivalente à igualdade clássica das duas classes e à existência de um leitor de unidade fixa; nenhuma das duas tem termo no kernel. Validade não é creditação.

Detalhe da preparação, das rodadas e das lições (1–48): [[v417-preparacao-01dez]]. A versão anterior: [[handoff-v416-custodia]]. A missão: [[missao-ultima-flag-um-py]].
""" % {"agora": time.strftime("%d/%m/%Y %H:%M"), "u16": U16, "base16": RR["selo_v416_sha256"] and json.loads((V / "CANDIDATO_v417.json").read_text(encoding="utf-8"))["base_sha256"][:16],
       "esc": teor.group(1), "gate": selo["qg_closure_verdict"], "selo16": sha(NOS / "um_absoluto_selo.json")[:16],
       "ts": selo.get("timestamp") or selo.get("ts") or REC.get("quando"), "rid": RR["rodada_id"], "seg": "{:,}".format(RR["segundos"]).replace(",", "."),
       "fala16": sha(Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_13dez_eu_vou_dormir_rodar_a_versao_completa_de_forma_desassistida_ate_enviar_o_handoff_verbatim.txt"))[:16],
       "ho16": sha(NOS / "HANDOFF_v417_CUSTODIA.md")[:16], "rev16": sha(V / "REVISAO_FINAL_v417.md")[:16]}

VELHO_A = ("**v416 SELADA 01/12** · **v417: 161 pedras, ensaio aprovado 13/12; a curta e depois a completa** ([preparo](v417-preparacao-01dez.md)) · "
           "íntegra no MEMORY_2.md (movidas 24/11, 13/12)")
NOVO_A = "**v417 SELADA 14/12 (completa)** · [preparo](v417-preparacao-01dez.md) · íntegra no MEMORY_2.md (movidas 24/11, 13 e 14/12)"
VELHO_B = ("- **[HANDOFF v416 — o leitor como veredito da fronteira](handoff-v416-custodia.md)** — **01/12: SELADA · 13/12: PUBLICADA** (custódia) · "
           "`087b2b3881d097a2` · íntegra no MEMORY_2.md (movidas 01 e 13/12)")
NOVO_B = ("- **[HANDOFF v417 — a igualdade clássica amarrada à fronteira](handoff-v417-custodia.md)** — **14/12: SELADA**; a custódia espera o B(n) · `%s` · "
          "[v416](handoff-v416-custodia.md) PUBLICADA 13/12 · íntegra no MEMORY_2.md (movidas 01, 13 e 14/12)" % U16)
r1, r2 = M1.read_bytes(), M2.read_bytes()
t = r1.decode("utf-8")
assert t.count(VELHO_A) == 1 and t.count(VELHO_B) == 1, (t.count(VELHO_A), t.count(VELHO_B))
nl = "\r\n" if r1.count(b"\r\n") > r1.count(b"\n") // 2 else "\n"
linhas = [x for x in t.split(nl) if VELHO_A in x or x == VELHO_B]
assert len(linhas) == 2, len(linhas)
b1 = t.replace(VELHO_A, NOVO_A).replace(VELHO_B, NOVO_B).encode("utf-8")
print("MEMORY.md: %d -> %d B (teto %d)" % (len(r1), len(b1), TETO))
for x in b1.decode("utf-8").split(nl):
    if NOVO_A in x or x == NOVO_B:
        print("linha nova:", x)
print("topico: %d B | ts do selo: %s" % (len(TOPICO.encode("utf-8")), selo.get("timestamp") or selo.get("ts")))
if len(b1) > TETO or "--seco" in sys.argv:
    raise SystemExit(0 if len(b1) <= TETO else 3)
assert not TOP.exists(), "the topic already exists: update it beside, not over"
nl2 = "\r\n" if r2.count(b"\r\n") > r2.count(b"\n") // 2 else "\n"
b2 = r2.rstrip(b"\r\n") + (nl2 * 2 + "## 14/12/2026 — linhas movidas do MEMORY.md (regra dos dois arquivos; íntegras, como estavam)"
                           + nl2 * 2 + (nl2 * 2).join(linhas) + nl2).encode("utf-8")
stamp = time.strftime("%Y%m%d_%H%M%S")
tmp = TOP.with_name(TOP.name + ".tmp_c1")
tmp.write_bytes(TOPICO.encode("utf-8"))
assert tmp.stat().st_size == len(TOPICO.encode("utf-8")) > 1500
tmp.replace(TOP)
for p, raw, b in ((M2, r2, b2), (M1, r1, b1)):
    p.with_name(p.name + ".bak_" + stamp + "_c1").write_bytes(raw)
    tmp = p.with_name(p.name + ".tmp_c1")
    tmp.write_bytes(b)
    assert tmp.read_bytes() == b
    tmp.replace(p)
assert len(M2.read_bytes()) > len(r2) and len(M1.read_bytes()) <= TETO
print("MEMORY_2.md: %d -> %d B | topico gravado: %s (%d B)" % (len(r2), len(b2), TOP.name, TOP.stat().st_size))
env = dict(os.environ, MEMORIA_GERENCIA="claude-c1")
r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(MEM / "fila" / "memoria.py"), "pinar", "--motivo",
                    "14/12: a v417 esta' SELADA por rodada completa e o handoff no Nos; a linha da missao e o gancho do handoff (v417; a v416 publicada fica na mesma linha); as linhas integras no MEMORY_2.md"],
                   capture_output=True, env=env)
print("pinar rc %d | %s" % (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace").strip()[:300]))
