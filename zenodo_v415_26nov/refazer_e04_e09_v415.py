# -*- coding: utf-8 -*-
"""Refaz, pelas funções da própria G1, o E04 → E05 → E08 → E09 da custódia v415 depois dos achados do crítico de completude (26/11/2026):
os textos da custódia que diziam «gate idêntico» e «o gate não se moveu» saem agora pelos fatos (o gate movido por decisão do operador).
1. Guarda a entrada do depósito Zenodo da v415 que está no fim do LEDGER (gerada e medida pelo registrar_zenodo_v415.py).
2. Guarda o estado de agora (backup de bytes) e volta LEDGER.md e tools/gerar_estado_atual.py aos backups que o E04 fez às 09:41:45 (o estado
   antes do remendo dele) e ESTADO_ATUAL.md ao HEAD.
3. E04 (o bloco da custódia no LEDGER e no gerador do ESTADO, com o portão de texto e a guarda de valor não lido); devolve a entrada do Zenodo
   ao fim do LEDGER (só acréscimo); E05, E08 e E09. Nenhum ato para fora. claude-site-custodia."""
import hashlib
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, motor  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\zenodo_v415_26nov")
ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_25nov_quando_a_v415_chegar_atualize_tudo_comecando_pelo_repositorio_e_custodia_verbatim.txt"
TS = time.strftime("%Y%m%d_%H%M%S")
MARCA_Z = "\n### The Zenodo deposit of v415 (2026-11-26)\n"


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


def gravar(p, dados):
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(dados)
    assert tmp.stat().st_size == len(dados)
    os.replace(tmp, p)


led = TB / "LEDGER.md"
cur = led.read_bytes().decode("utf-8")
assert cur.count(MARCA_Z) == 1, "a entrada do Zenodo da v415 não está uma vez no LEDGER"
entrada = cur[cur.index(MARCA_Z):]
(W / "ENTRADA_LEDGER_ZENODO_v415.md").write_bytes(entrada.encode("utf-8"))
print("entrada do Zenodo guardada:", len(entrada.encode("utf-8")), "B sha16", sha16(entrada.encode("utf-8")))

head = subprocess.run(["git", "-C", str(TB), "show", "HEAD:ESTADO_ATUAL.md"], capture_output=True).stdout
assert head
volta = [(led, TB / "LEDGER.md.bak_20261126_094145"), (TB / "tools" / "gerar_estado_atual.py", TB / "tools" / "gerar_estado_atual.py.bak_20261126_094145")]
for p, bak in volta:
    b = p.read_bytes()
    (p.with_name(p.name + ".bak_" + TS + "_antes_de_refazer_E04_2")).write_bytes(b)
    gravar(p, bak.read_bytes())
    print("restaurado", p.name, len(b), "->", p.stat().st_size, "(de", bak.name + ")")
e = TB / "ESTADO_ATUAL.md"
(e.with_name(e.name + ".bak_" + TS + "_antes_de_refazer_E04_2")).write_bytes(e.read_bytes())
gravar(e, head)
print("restaurado ESTADO_ATUAL.md ao HEAD:", len(head), "B")

ctx = motor.Ctx(c=Caminhos({}), versao="v415", data=None, sessao="site", ordem=ORDEM,
                coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\custodia_v415_26nov")
r = espelho._ap_e04(ctx)
f = espelho._conf_e04(ctx)
print("E04:", r, "| conferência:", "ok" if not f else f)
if f:
    sys.exit(1)
t = led.read_bytes().decode("utf-8")
assert MARCA_Z not in t
novo = (t.rstrip("\n") + "\n" + entrada).encode("utf-8")
(led.with_name(led.name + ".bak_" + TS + "_antes_da_entrada_zenodo")).write_bytes(led.read_bytes())
gravar(led, novo)
print("entrada do Zenodo devolvida ao fim do LEDGER:", len(novo), "B")
falhas = []
for nome, ap, conf in (("E05", espelho._ap_e05, espelho._conf_e05), ("E08", espelho._ap_e08, espelho._conf_e08)):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print(nome, "aplicado:", str(r)[:200], "| conferência:", "ok" if not f else f)
    falhas += f
print("E09:", str(espelho._ap_e09(ctx))[:300])
sys.exit(1 if falhas else 0)
