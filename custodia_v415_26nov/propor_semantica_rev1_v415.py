# -*- coding: utf-8 -*-
"""A PROPOSTA da SEMANTICA_CUSTODIA.rev1 da v415, para a revisão da gerência c1 (construtor ≠ revisor; claude-site-custodia, 26/11/2026).
Lê o rascunho rev0 que o C3 grava no cofre (vault\\originals_copy\\um_unificado_v415\\SEMANTICA_CUSTODIA.json) e acrescenta os três registros
cujo veredito mudou de forma que não é só dígito e pino (S8 da pedra genérica), com os segmentos MEDIDOS nos dois cores (cofre v413 e Nós
v415) e o motivo de cada um. Grava só a proposta em work\\custodia_v415_26nov\\; o rev1 no cofre só com o de acordo da gerência (--aplicar
--revisor "<quem>, <onde>"), e então com o revisor dito. Nada mais é escrito."""
import glob
import hashlib
import json
import os
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
COFRE = CEN / "vault" / "originals_copy" / "um_unificado_v415"
NOS = Path(os.path.join(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um", "N\u00f3s"))
W = CEN / "work" / "custodia_v415_26nov"
MOTIVOS = {
    "qg_closure": ("o gate da rodada: o estado corrente passou do veredito dos quatro degraus ao da prova final, por decisão do operador de 24/11 "
                   "(work\\custodia_G1\\decisoes\\GATE_MOVIDO_v415.json; as falas e as quatro condições do handoff conferidas no C3); os quatro "
                   "degraus ficam ao lado, sem mudança"),
    "quantum_pillar_reproducibility_v385": ("estado da rodada, não conteúdo da teoria: o pilar quântico foi calculado de novo nesta rodada (o "
                                            "reaproveitamento foi recusado por falta de cache válido), e a leitura de reprodutibilidade mudou de texto"),
    "quantum_pillar_reuse_v386": ("o mesmo fato da rodada: calculado de novo, reaproveitamento recusado sem cache válido, com o veredito igual ao "
                                  "da v385 e a reprodutibilidade medida contra o resultado anterior"),
}


def core(p):
    return json.load(open(p, encoding="utf-8"))["core"]


rev0 = COFRE / "SEMANTICA_CUSTODIA.json"
if not rev0.is_file():
    sys.exit("o rascunho rev0 ainda não está no cofre (o C3 não rodou): %s" % rev0)
S = json.load(open(rev0, encoding="utf-8"))
c413 = core(glob.glob(str(CEN / "vault" / "originals_copy" / "um_unificado_v413" / "**" / "um_absoluto.json"), recursive=True)[0])
c415 = core(COFRE / "um_absoluto.json") if (COFRE / "um_absoluto.json").is_file() else core(NOS / "um_absoluto.json")
perm = []
for k, motivo in MOTIVOS.items():
    a, b = str((c413.get(k) or {}).get("verdict")).split("__"), str((c415.get(k) or {}).get("verdict")).split("__")
    so_a, so_b = [x for x in a if x not in b], [x for x in b if x not in a]
    if not (so_a or so_b):
        sys.exit("o veredito de %s não mudou: reler antes de propor" % k)
    perm.append({"nome": k, "motivo": motivo, "segmentos_so_na_v413": so_a, "segmentos_so_na_v415": so_b,
                 "medido_em": "os cores do cofre v413 e da v415, por script (propor_semantica_rev1_v415.py)"})
S1 = dict(S)
S1.update({"revisao": 1, "mudados_permitidos": perm, "estatuto": "PROPOSTA (à espera da revisão da gerência c1)", "revisor": None,
           "proposta_por": "claude-site-custodia (construtor); a revisão é de outra sessão",
           "rev0_sha256": hashlib.sha256(rev0.read_bytes()).hexdigest()})
prop = W / "SEMANTICA_CUSTODIA.rev1.PROPOSTA_v415.json"
dados = (json.dumps(S1, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
tmp = prop.with_name(prop.name + ".tmp")
tmp.write_bytes(dados)
os.replace(tmp, prop)
print("proposta:", prop, len(dados), "B sha16", hashlib.sha256(dados).hexdigest()[:16])
for m in perm:
    print(" -", m["nome"], "| só v413:", m["segmentos_so_na_v413"][:4], "| só v415:", m["segmentos_so_na_v415"][:4])
if "--aplicar" in sys.argv:
    i = sys.argv.index("--revisor")
    revisor = sys.argv[i + 1]
    S1.update({"estatuto": "REVISADA", "revisor": revisor})
    alvo = COFRE / "SEMANTICA_CUSTODIA.rev1.json"
    if alvo.exists():
        sys.exit("já existe: %s" % alvo)
    d2 = (json.dumps(S1, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    tmp = alvo.with_name(alvo.name + ".tmp")
    tmp.write_bytes(d2)
    assert tmp.stat().st_size == len(d2)
    os.replace(tmp, alvo)
    print("rev1 gravada no cofre:", alvo, len(d2), "B sha16", hashlib.sha256(d2).hexdigest()[:16])
