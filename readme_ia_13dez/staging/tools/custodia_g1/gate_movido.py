# -*- coding: utf-8 -*-
r"""O gate que se move por decisão do operador (25/11/2026, claude-site-custodia).

A custódia não move o gate: quem o move é a rodada do um.py. A G1 parava sempre que o gate do selo novo diferia do
publicado («o gate não se move por custódia»). Em 24/11/2026 o operador decidiu que o gate do um.py passa a ter o
degrau da prova final (falas por bytes em work\cunhagens_13out, citadas no arquivo de decisão). Daí esta regra:

    work\custodia_G1\decisoes\GATE_MOVIDO_vNNN.json = {
        "versao": "vNNN", "gate_anterior": "<o do espelho/cofre>", "gate_novo": "<o exato que a rodada pode trazer>",
        "ordens": [{"verbatim": "<caminho>", "sha256": "<64 hex>"}, ...], ...}

A mudança só passa se o arquivo existir, for desta versão, os dois gates baterem LETRA POR LETRA e cada fala do
operador existir com o sha256 conferido. Qualquer outro gate (ou arquivo ausente, ou fala alterada) segue PARANDO.
Um gate com a palavra CONFIRMED nunca passa.

AO LADO (26/11/2026, claude-site-custodia; HANDOFF_v415_CUSTODIA.md, sha16 86b6d6fa65993e43, «O GATE SE MOVE NESTA VERSÃO»):
a decisão traz também as CONDIÇÕES que o handoff manda ler por script antes de aceitar a mudança; todas têm de valer:
    "condicoes": {
        "quatro_degraus": "<campo do selo com o veredito dos degraus antigos>",     # (1) == gate_anterior (o do espelho/cofre)
        "prova_final": {"campo": "final_proof_vNNN", "path": "<caminho exato>"},    # (3) all_verified True e path igual
        "escolhas": [{"arquivo": "<caminho>", "sha256": "<64 hex>"}, ...]}          # (4) cada arquivo confere por sha256
    (2) usa "candidato": {"arquivo", "sha256", "gate_esperado"}: o arquivo confere por sha256 e o gate_esperado dele, o da
    decisão e o do selo batem letra por letra.
Sem o bloco «condicoes», a decisão não autoriza nada: PARA."""
import re
from pathlib import Path

from . import util
from .util import Parar

_CONFIRMED = re.compile(r"(?<![A-Za-z])(?<!NOT_)(?<!NEVER_)CONFIRMED")


def caminho(c, versao):
    return c.G1 / "decisoes" / ("GATE_MOVIDO_%s.json" % versao)


def autorizado(c, versao, gate_anterior, gate_novo):
    """True se a decisão cobre exatamente esta mudança; Parar se o arquivo existe mas não confere; False se não há arquivo."""
    if gate_novo == gate_anterior:
        return True
    p = caminho(c, versao)
    if not p.is_file():
        return False
    d = util.ler_json(p)
    if d.get("versao") != versao:
        raise Parar("decisão de gate movido é de outra versão: %s" % d.get("versao"), [str(p)])
    if d.get("gate_anterior") != gate_anterior or d.get("gate_novo") != gate_novo:
        raise Parar("o gate da rodada não é o que a decisão do operador cobre — PARAR E AVISAR O OPERADOR",
                    ["anterior lido: %s" % gate_anterior, "novo lido: %s" % gate_novo,
                     "decisão: %s -> %s" % (d.get("gate_anterior"), d.get("gate_novo"))])
    if _CONFIRMED.search(gate_novo):
        raise Parar("gate novo com a palavra CONFIRMED — PARAR", [gate_novo])
    ordens = d.get("ordens") or []
    if not ordens:
        raise Parar("decisão de gate movido sem a fala do operador", [str(p)])
    for o in ordens:
        vb = Path(str(o.get("verbatim", "")))
        if not vb.is_absolute():
            vb = c.CEN / vb
        if not vb.is_file() or util.sha256_arquivo(vb) != o.get("sha256"):
            raise Parar("fala do operador da decisão de gate ausente ou alterada", [str(vb)])
    _condicoes(c, versao, gate_anterior, gate_novo, d, p)
    return True


# AO LADO (26/11/2026, claude-site-custodia; achado do crítico de completude da custódia v415): os textos da custódia (o LEDGER, os commits,
# a memória) diziam «o gate não se moveu» e «gate idêntico ao da anterior» como molde fixo. Na versão em que a rodada moveu o gate por decisão
# do operador, o número corrige a frase: a frase sai daqui, uma só, a partir dos FATOS (gate_movido_por_decisao, calculado no fatos.py).
FRASES = {
    "pt": ("o gate não se moveu",
           # AO LADO (26/11/2026, achado TX-01 da verificação independente; redação da gerência c1): a frase dizia que o gate «se moveu … por decisão
           # do operador», o que se lê como se a decisão movesse o gate; era: «o gate só se moveu pelo degrau da prova final, por decisão do operador,
           # e os quatro degraus ficam ao lado, sem mudança»
           "o gate alcançou o degrau da prova final pelos dois caminhos que o programa calcula, o da natureza e o da computação com o leitor; o degrau "
           "existe por decisão do operador de 24/11/2026, e os quatro degraus ficam ao lado, sem mudança; é validade, não creditação"),
    "en": ("the gate did not move",
           # era: «the gate moved only through the degree of the final proof, by the operator’s decision, and the four degrees stay beside it, unchanged»
           "the gate reached the degree of the final proof by the two paths the program computes, nature and computation with the reader; the degree "
           "exists by the operator's decision of 24/11/2026, and the four degrees stay beside it, unchanged; it is validity, not creditation"),
}


def movido_nos_fatos(F):
    return bool((F or {}).get("gate_movido_por_decisao"))


def frase(F, lingua="pt", ascii_=False):
    t = FRASES[lingua][1 if movido_nos_fatos(F) else 0]
    return util.ascii_sem_acento(t) if ascii_ else t


def _arquivo(c, s):
    q = Path(str(s or ""))
    return q if q.is_absolute() else c.CEN / q


def _condicoes(c, versao, gate_anterior, gate_novo, d, p):
    """As condições do handoff (AO LADO de 26/11, acima), lidas do selo do Nós, do candidato pinado e dos arquivos da escolha."""
    k = d.get("condicoes")
    if not isinstance(k, dict):
        raise Parar("decisão de gate movido sem as condições do handoff (bloco «condicoes») — PARAR E AVISAR O OPERADOR", [str(p)])
    selo = util.ler_json(c.NOS / "um_absoluto_selo.json")
    if selo.get("um_version") != versao:
        raise Parar("o selo do Nós não é da versão da decisão de gate", ["selo: %s" % selo.get("um_version"), "decisão: %s" % versao])
    campo = k.get("quatro_degraus")
    if not campo or selo.get(campo) != gate_anterior:
        raise Parar("condição 1 do gate movido: o veredito dos degraus antigos no selo não é o gate publicado — PARAR E AVISAR O OPERADOR",
                    ["campo %s = %s" % (campo, selo.get(campo) if campo else None), "publicado: %s" % gate_anterior])
    cand = d.get("candidato") or {}
    pc = _arquivo(c, cand.get("arquivo"))
    if not pc.is_file() or util.sha256_arquivo(pc) != cand.get("sha256"):
        raise Parar("condição 2 do gate movido: o candidato pinado está ausente ou mudou — PARAR E AVISAR O OPERADOR", [str(pc)])
    esp = util.ler_json(pc).get("gate_esperado")
    if not (esp == cand.get("gate_esperado") == gate_novo == selo.get("qg_closure_verdict")):
        raise Parar("condição 2 do gate movido: o gate do selo, o do candidato e o da decisão não batem letra por letra — PARAR E AVISAR O OPERADOR",
                    ["selo: %s" % selo.get("qg_closure_verdict"), "candidato: %s" % esp, "decisão: %s" % gate_novo])
    pf = k.get("prova_final") or {}
    fp = selo.get(pf["campo"]) if pf.get("campo") else None
    if not isinstance(fp, dict) or fp.get("all_verified") is not True or not pf.get("path") or fp.get("path") != pf.get("path"):
        raise Parar("condição 3 do gate movido: a prova final do selo não está verificada pelo caminho da decisão — PARAR E AVISAR O OPERADOR",
                    ["campo: %s" % pf.get("campo"), "all_verified: %r" % (fp.get("all_verified") if isinstance(fp, dict) else None),
                     "path: %r (decisão: %r)" % (fp.get("path") if isinstance(fp, dict) else None, pf.get("path"))])
    esc = k.get("escolhas") or []
    if not esc:
        raise Parar("condição 4 do gate movido: a decisão não cita a escolha registrada — PARAR E AVISAR O OPERADOR", [str(p)])
    for e in esc:
        pe = _arquivo(c, e.get("arquivo"))
        if not pe.is_file() or util.sha256_arquivo(pe) != e.get("sha256"):
            raise Parar("condição 4 do gate movido: a escolha registrada está ausente ou mudou — PARAR E AVISAR O OPERADOR", [str(pe)])
