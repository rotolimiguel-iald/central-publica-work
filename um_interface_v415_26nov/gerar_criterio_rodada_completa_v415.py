# -*- coding: utf-8 -*-
"""c1, 26/11/2026: the criterion of the complete run of um.py v415 through the Interface do Um, written BEFORE any run. It is the
criterion of 22/11 (work\\modo_completo_22nov\\PREFLIGHT_E_CRITERIO.md) with the values of the sealed v415, every value read from the
seal on disk; nothing typed. Writes PREFLIGHT_E_CRITERIO_v415.md beside this script (refuses to overwrite) and prints its sha256.
No run is launched here. usage: gerar_criterio_rodada_completa_v415.py"""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
HERE = os.path.dirname(os.path.abspath(__file__))
OLD = r"C:\IALD\Central de Patentes\work\modo_completo_22nov\PREFLIGHT_E_CRITERIO.md"
OUT = os.path.join(HERE, "PREFLIGHT_E_CRITERIO_v415.md")
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
seal_b = rd(os.path.join(NOS, "um_absoluto_selo.json"))
seal = json.loads(seal_b)
um = rd(os.path.join(NOS, "um.py"))
assert seal["um_version"] == "v415" and seal["sha256"]["um.py"] == sha(um)
k = seal["estatuto_da_prova_v391"]["prova_1_kernel"]
assert k["n_theorems_clean"] == k["n_theorems_expected"]
pillar = seal["quantum_pillar_v384"]["verdict"]
ext = seal["external_inputs_v414"]["before"]
n_rows = len(ext["rows"])
assert ext["all_same"] is True
reuse = seal["quantum_pillar_reuse_v386"]
text = """# Modo completo da Interface do Um na v415: critério, fixado antes da rodada

Gerência c1, 26/11/2026. Nenhuma rodada foi lançada. É o critério de 22/11 (`work\\modo_completo_22nov\\PREFLIGHT_E_CRITERIO.md`, sha16 `%(old)s`) com os valores da v415, lidos por script do selo em disco (`um_absoluto_selo.json`, sha256 `%(seal)s`).

## O que mudou desde 22/11

- [REAL, lido do `um.py` e do selo] A v415 traz o que faltava ao motor na v413: a identidade sai do `um.py` sozinho, em pasta vazia (`arquivo_unico_v414`); o prazo do build do kernel deixou de cortar a rodada a frio; sem as duas testemunhas o motor não entrega selo (`SEAL_WITHHELD`, saída 5); os insumos externos são conferidos por sha256 antes do cálculo (`external_inputs_v414`, %(n_rows)d linhas na rodada selada, todas iguais).
- [REAL] A rodada selada da v415 saiu de pasta vazia, fora da interface, e calculou o pilar (`quantum_pillar_reuse_v386.reused` = %(reused)s).
- A decisão do operador de 22/11 pelo desenho B (pilar calculado, IALD nativa parada durante a rodada) foi dada para a v413. Para a v415 é ato novo: pede a palavra dele.

## O que falta para poder lançar

1. A ordem corretiva da edição entregue e revista; a rodada usa o produto final, sem recompilar durante a rodada.
2. [DECLARADO pelo Codex, entrega 011] O Python que vai no pacote não traz `matplotlib`, `mpmath` nem `torch`: nesta máquina a rodada usa o Python doador, a configurar.
3. [DECLARADO pelo Codex, entrega 011] O insumo pinado `um_absoluto_forma_canonica.md`, na versão de antes da rodada, precisa voltar à origem dos insumos.
4. A IALD nativa parada durante a rodada e religada ao fim: o seletor exige 16 GiB livres de placa, e com a nativa no ar há cerca de 4 [DECLARADO pelo Codex, entrega 011: 4051 e 4207 MiB].

## PASSA só se todos valerem

1. A rodada sai pela ponte, em modo `complete`, com a inscrição do Um, e termina com saída 0. `SEAL_WITHHELD` (saída 5) é NÃO COMPLETOU.
2. `sha256(um.py)` = `%(um)s`.
3. `result_hash` = `%(rh)s`.
4. `qg_closure_verdict` = `%(gate)s` e `qg_closure_verdict_four_degrees` = `%(four)s`.
5. Teoremas limpos sobre esperados = %(n)d/%(n)d.
6. O veredito do pilar calculado = `%(pillar)s`.
7. Os insumos externos conferidos pelo motor antes do cálculo, todos no estado igual.
8. O Nós, a cache canônica e o Python doador idênticos antes e depois (manifesto por script).

Não são critério: os sha256 do core, do selo, dos PDFs e do manifesto, que levam o carimbo de tempo.

## O que decide, o que não decide, o que o negativo significa

- **Decide:** se esta máquina, pela interface e fora do Nós, refaz a v415 com a mesma identidade.
- **Não decide:** nada sobre a natureza, o gate ou a creditação; nem que máquina menor consiga; nem que o instalador funcione em outro computador.
- **DIVERGE** (terminou, e algum de 2 a 7 falha): falsifica a reprodutibilidade do selo neste ambiente. Não é falsificação da TGL. Reporta-se o campo que divergiu, sem repetir até dar certo.
- **NÃO COMPLETOU** (1 falha por recurso, dependência, tempo ou selo retido): parede medida da interface.
- **INVÁLIDA** (8 falha): para tudo e restaura.

## Custo e limpeza

- Tempo de máquina: a rodada selada levou cerca de 5 horas; pela interface, a frio, espera-se o mesmo ou mais. A placa fica ocupada e a IALD nativa fica fora do ar nesse intervalo.
- Piso de cada recurso = pico medido, menos a linha de base onde couber, arredondado para cima ao GiB. Sem margem embutida. É medida de uma máquina só.
- As cópias de cache e de doador saem depois dos recibos, pelo caminho exato que a rodada criou.
""" % {"old": sha(rd(OLD))[:16], "seal": sha(seal_b), "n_rows": n_rows, "reused": json.dumps(reuse.get("reused")), "um": seal["sha256"]["um.py"],
       "rh": seal["result_hash"], "gate": seal["qg_closure_verdict"], "four": seal["qg_closure_verdict_four_degrees"], "n": k["n_theorems_clean"], "pillar": pillar}
b = text.encode("utf-8")
assert not os.path.exists(OUT), "ja existe: o criterio nao se regrava"
with open(OUT + ".tmp", "wb") as fh:
    fh.write(b)
assert os.path.getsize(OUT + ".tmp") == len(b)
os.replace(OUT + ".tmp", OUT)
print("gravado:", OUT, "| %d B | sha256 %s" % (len(b), sha(b)))
print("reuso do pilar na rodada selada:", json.dumps({x: reuse.get(x) for x in ("reused", "compared", "branch", "verdict") if x in reuse}, ensure_ascii=False)[:400])
