# -*- coding: utf-8 -*-
"""Pré-visualização, SEM ESCREVER NADA, dos textos que o trecho final da Central publica na v416: o registro do C13 (o estado da Central, o diário do
site, o Atlas, os depósitos da fila e a troca da linha do índice), a mensagem do commit do C14 com a lista de permissão, e a rota do C16
(montar_rota). As funções que escrevem (ap, registrar_memoria, propor_linha_memory, depositar, registrar_rota) são trocadas, só neste processo,
por funções que guardam o texto; cada texto passa pelo portão. A saída vai a PREVIA_TEXTOS_CENTRAL_v416.md, para a leitura antes do C13.
claude-site-custodia, 01/12/2026 (derivado do da v415 por trocas contadas)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import central, memorias, motor, textos  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

W = Path(r"C:\IALD\Central de Patentes\work\custodia_v416_01dez")
ORDEM = r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_01dez_daqui_a_pouco_chegara_a_custodia_da_v416_atualizar_tudo_um_py_primeiro_depois_o_site_zenodo_no_caminho_verbatim.txt"
ctx = motor.Ctx(c=Caminhos({}), versao="v416", data=None, sessao="site", ordem=ORDEM, coautor="Claude Fable 5.2 <noreply@anthropic.com>",
                rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=str(W))
capt = []


def _ap(p, texto, sentinela):
    capt.append(("ap -> %s" % Path(p).name, texto))
    return {"estado": "PREVIA"}


def _reg(ctx_, nome, texto, bloco):
    capt.append(("fila -> %s (bloco %s)" % (nome, bloco), texto))
    return {"estado": "PREVIA"}


def _prop(ctx_, marcas_ja, rotulo, extra, bloco):
    antiga, ok = memorias._memory_ja(ctx_, marcas_ja)
    nova = memorias._linha_nova_memory(ctx_, antiga, rotulo, extra) if antiga else None
    capt.append(("fila -> MEMORY.md (linha de indice, %s; já aplicada: %s)" % (rotulo, ok), "ANTIGA:\n%s\n\nNOVA:\n%s" % (antiga, nova)))
    return {"estado": "PREVIA"}


memorias.ap = _ap
memorias.registrar_memoria = _reg
memorias.propor_linha_memory = _prop
memorias.depositar = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("depositar não pode ser chamado na prévia"))
memorias.registrar_rota = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("registrar_rota não pode ser chamado na prévia"))

out = ["# Prévia dos textos do trecho final da Central (v416)", "", "Gerada sem escrever nada; cada texto passou pelo portão de texto da G1.", ""]
falhas = []
pre13 = memorias._pre_c13(ctx)
out += ["## C13 — pré-condições", "", "```", json.dumps(pre13, ensure_ascii=False), "```", ""]
r13 = memorias._ap_c13(ctx)
out += ["## C13 — o que escreveria (%d textos)" % len(capt), ""]
conhecidos = set(textos.conhecidos_da_rodada(ctx))
for rot, t in capt:
    v = textos.portao(t, conhecidos, rotulo="previa")
    if v:
        falhas.append((rot, v))
    out += ["### %s — portão: %s" % (rot, "ok" if not v else v), "", "```text", t, "```", ""]
ps, notas = central.caminhos_a_commitar(ctx)
msg = central.commit_central(ctx, ctx.fatos, ps, notas)
v = textos.portao(msg, conhecidos, rotulo="commit")
if v:
    falhas.append(("C14", v))
out += ["## C14 — a mensagem do commit — portão: %s" % ("ok" if not v else v), "", "```text", msg, "```", "",
        "## C14 — a lista de permissão (%d caminhos; notas: %s)" % (len(ps), notas), "", "```text", "\n".join(ps), "```", ""]
estado = memorias.estado_central(ctx)
rota = memorias.montar_rota(ctx, estado)
rt = json.dumps(rota, ensure_ascii=False, indent=1)
v = textos.portao(rt, conhecidos, rotulo="rota")
if v:
    falhas.append(("rota", v))
out += ["## C16 — a rota custodia.v416 (montar_rota sobre o estado do C13) — portão: %s" % ("ok" if not v else v), "", "```json", rt, "```", ""]
p = W / "PREVIA_TEXTOS_CENTRAL_v416.md"
p.write_bytes(("\n".join(out) + "\n").encode("utf-8"))
print("prévia:", p, p.stat().st_size, "B |", len(capt), "textos do C13 | C14:", len(ps), "caminhos | falhas do portão:", falhas or "nenhuma")
sys.exit(1 if falhas else 0)
