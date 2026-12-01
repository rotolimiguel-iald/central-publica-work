# -*- coding: utf-8 -*-
"""Grava a SEMANTICA_CUSTODIA.rev1.json da v415 no cofre, REVISADA pela gerência c1 (construtor ≠ revisor; claude-site-custodia, 26/11/2026).
Parte da PROPOSTA que a gerência revisou (work\\custodia_v415_26nov\\SEMANTICA_CUSTODIA.rev1.PROPOSTA_v415.json, sha16 18f08bb808165e60, que fica
como está), confere de novo o rascunho rev0 do cofre e os segmentos nos dois cores, e troca os três MOTIVOS pelo texto da gerência, verbatim
(mensagem de 26/11/2026, cerca de 12h55): ela concordou com os segmentos, os blocos e o «não se afirma», e corrigiu os motivos (os da proposta
diziam que o reaproveitamento foi «recusado por falta de cache válido»; o core diz que não foi tentado: as chaves estão desligadas).
Nunca sobrescreve; temporário -> tamanho -> substituir."""
import glob
import hashlib
import json
import os
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
COFRE = CEN / "vault" / "originals_copy" / "um_unificado_v415"
W = CEN / "work" / "custodia_v415_26nov"
PROP = W / "SEMANTICA_CUSTODIA.rev1.PROPOSTA_v415.json"
ALVO = COFRE / "SEMANTICA_CUSTODIA.rev1.json"
REVISOR = "gerência c1 (central-de-patentes-53), mensagem de 26/11, cerca de 12h55"
MOTIVOS_DA_GERENCIA = {
    "qg_closure": (
        "o gate desta rodada alcançou o degrau da prova final pelos dois caminhos que o programa calcula (a natureza, lida do registro do teste "
        "H0DN × BG1, e a computação com o leitor, por termo de kernel); o degrau existe por decisão do operador de 24/11 "
        "(work\\custodia_G1\\decisoes\\GATE_MOVIDO_v415.json; as falas e as quatro condições do handoff conferidas no C3); os quatro degraus "
        "ficam ao lado, sem mudança"),
    "quantum_pillar_reproducibility_v385": (
        "estado da rodada, não conteúdo da teoria: a v413 reaproveitou o pilar do cache e por isso não tinha resultado a comparar; a v415 "
        "calculou o pilar na própria rodada (mode COMPUTE; desde a v414 a rodada selada parte de pasta vazia, com as chaves de reaproveitamento "
        "desligadas) e não havia resultado anterior no cache desta chave (compared: false; why: «nenhum resultado anterior conferido no cache "
        "desta chave»)"),
    "quantum_pillar_reuse_v386": (
        "o mesmo fato da rodada: o pilar foi calculado de novo (reused: false; mode COMPUTE), com o veredito igual ao da v385 selada "
        "(verdict_same_as_v385_sealed: true), a mesma chave e a cadeia de custódia íntegra; o arquivo de resultado não é byte a byte o da v385 "
        "(result_sha256_matches_v385_sealed: false), porque leva os tempos e os identificadores da rodada. Dois segmentos do literal são texto "
        "fixo do ramo «calculado de novo», escrito na v386, e nesta rodada não descrevem o que aconteceu: REUSE_REFUSED_NO_VALID_CACHE (o "
        "reaproveitamento não foi tentado: as chaves estão desligadas) e REPRODUCIBILITY_V385_MEASURED_AGAINST_THE_PREVIOUS_RESULT (o registro "
        "da reprodutibilidade diz compared: false). Errata da gerência c1, ao lado; o literal é selado e não se reescreve; a correção entra na "
        "próxima versão do programa"),
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def core(p):
    return json.load(open(p, encoding="utf-8"))["core"]


if ALVO.exists():
    sys.exit("PARAR: já existe " + str(ALVO))
sp = sha(PROP)
if not sp.startswith("18f08bb808165e60"):
    sys.exit("PARAR: a proposta não é a que a gerência revisou (sha16 %s)" % sp[:16])
P = json.load(open(PROP, encoding="utf-8"))
rev0 = COFRE / "SEMANTICA_CUSTODIA.json"
if sha(rev0) != P["rev0_sha256"]:
    sys.exit("PARAR: o rascunho rev0 do cofre mudou desde a proposta")
S0 = json.load(open(rev0, encoding="utf-8"))
_ACRESCIDOS = {"revisao", "mudados_permitidos", "estatuto", "revisor", "proposta_por", "rev0_sha256"}
if any(P.get(k) != S0[k] for k in S0 if k not in _ACRESCIDOS) or set(P) - set(S0) - _ACRESCIDOS:
    sys.exit("PARAR: a proposta não é o rev0 acrescido")
c413 = core(glob.glob(str(CEN / "vault" / "originals_copy" / "um_unificado_v413" / "**" / "um_absoluto.json"), recursive=True)[0])
c415 = core(COFRE / "um_absoluto.json")
perm = []
for m in P["mudados_permitidos"]:
    k = m["nome"]
    a, b = str((c413.get(k) or {}).get("verdict")).split("__"), str((c415.get(k) or {}).get("verdict")).split("__")
    if ([x for x in a if x not in b], [x for x in b if x not in a]) != (m["segmentos_so_na_v413"], m["segmentos_so_na_v415"]):
        sys.exit("PARAR: os segmentos de %s não são mais os da proposta" % k)
    if k not in MOTIVOS_DA_GERENCIA:
        sys.exit("PARAR: sem motivo da gerência para " + k)
    perm.append(dict(m, motivo=MOTIVOS_DA_GERENCIA[k], motivo_por="gerência c1, na revisão (texto dela, verbatim)"))
if sorted(x["nome"] for x in perm) != sorted(MOTIVOS_DA_GERENCIA):
    sys.exit("PARAR: os nomes não fecham com os motivos")
S1 = dict(P)
S1.update({"mudados_permitidos": perm, "estatuto": "REVISADA", "revisor": REVISOR,
           "revisao_da_gerencia": ("de acordo com os segmentos, os blocos e o «não se afirma» (conferidos por ela, por script, nos dois cores); os "
                                   "três motivos trocados pelo texto dela"),
           "proposta_revisada_sha256": sp})
d = (json.dumps(S1, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
tmp = ALVO.with_name(ALVO.name + ".tmp")
tmp.write_bytes(d)
assert tmp.stat().st_size == len(d)
os.replace(tmp, ALVO)
assert sha(ALVO) == hashlib.sha256(d).hexdigest()
print("rev1 gravada:", ALVO, len(d), "B sha16", hashlib.sha256(d).hexdigest()[:16])
for m in perm:
    print(" -", m["nome"], "| motivo", len(m["motivo"]), "car.")
