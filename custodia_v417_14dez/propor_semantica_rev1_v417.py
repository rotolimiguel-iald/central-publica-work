# -*- coding: utf-8 -*-
r"""A PROPOSTA da SEMANTICA_CUSTODIA.rev1 da v417, para a revisão da gerência c1 (construtor ≠ revisor; claude-site-custodia, 14/12/2026).
Molde: work\custodia_v415_26nov\propor_semantica_rev1_v415.py. O C4 parou no S8 da pedra genérica: o registro `arquivo_unico_v414` mudou de
veredito da v416 para a v417 de forma que não é só dígito e pino. Lê o rascunho rev0 que o C3 gravou no cofre e acrescenta esse registro a
`mudados_permitidos`, com os segmentos MEDIDOS nos dois cores (cofre v416 e cofre v417), o que mudou dentro do registro, o que a rodada selada
foi (lido do selo e do core) e um motivo PROPOSTO. Grava só a proposta nesta pasta; a rev1 no cofre só com a revisão da gerência
(aplicar_semantica_rev1_v417.py). Nada mais é escrito."""
import hashlib
import json
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
OC = CEN / "vault" / "originals_copy"
COFRE, COFRE_A = OC / "um_unificado_v417", OC / "um_unificado_v416"
W = CEN / "work" / "custodia_v417_14dez"
NOME = "arquivo_unico_v414"
MOTIVO_PROPOSTO = (
    "regra do programa, não resultado da rodada: a v417 distingue a rodada completa da rodada intermediária, e o registro passou a dizer os dois "
    "ramos (o pilar calculado nesta rodada ou reaproveitado pela chave; o selo só depois do autoteste da rodada ou herdado da rodada completa "
    "selada da versão-base). Na rodada selada da v417 valeu o primeiro ramo de cada par: a chave dos ritos desligada, nenhum rito reaproveitado, "
    "o pilar calculado na própria rodada e o autoteste rodado nela (o selo não traz herança). O gate e as negações do registro não mudam")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ler(p):
    return json.load(open(p, encoding="utf-8"))


rev0 = COFRE / "SEMANTICA_CUSTODIA.json"
if not rev0.is_file():
    sys.exit("o rascunho rev0 ainda não está no cofre (o C3 não rodou): %s" % rev0)
S = ler(rev0)
ca, cb = ler(COFRE_A / "um_absoluto.json")["core"], ler(COFRE / "um_absoluto.json")["core"]
selo = ler(COFRE / "um_absoluto_selo.json")
a, b = str(ca[NOME]["verdict"]).split("__"), str(cb[NOME]["verdict"]).split("__")
so_a, so_b = [x for x in a if x not in b], [x for x in b if x not in a]
if not (so_a or so_b):
    sys.exit("o veredito de %s não mudou: reler antes de propor" % NOME)
dentro = {}
for campo in ("diz", "limites", "checks"):
    xa = [json.dumps(x, ensure_ascii=False, sort_keys=True) for x in ca[NOME].get(campo) or []]
    xb = [json.dumps(x, ensure_ascii=False, sort_keys=True) for x in cb[NOME].get(campo) or []]
    dentro[campo] = {"itens_v416": len(xa), "itens_v417": len(xb), "sairam": sum(1 for x in xa if x not in xb), "entraram": sum(1 for x in xb if x not in xa)}
rc = selo.get("rite_checkpoints") or {}
rodada = {"rite_checkpoints.switch_on": rc.get("switch_on"), "rite_checkpoints.reused": rc.get("reused"), "rite_checkpoints.reading": rc.get("reading"),
          "selftest_inheritance_v417_no_selo": "selftest_inheritance_v417" in selo, "fail_closed_selftest": selo.get("fail_closed_selftest"),
          "quantum_pillar_reuse_v386.reused": (cb.get("quantum_pillar_reuse_v386") or {}).get("reused"),
          "quantum_pillar_reuse_v386.mode": (cb.get("quantum_pillar_reuse_v386") or {}).get("mode"),
          "checks_do_registro_todos_ok": all(x.get("ok") is True for x in cb[NOME].get("checks") or [])}
# os outros mudados são «só dígitos e pino» (conferido pelos FATOS do cofre): não entram em mudados_permitidos
F = ler(COFRE / "FATOS_CUSTODIA.json")
fora_do_padrao = [m["nome"] for m in F["registro"]["mudados"] if not m["so_digitos_e_pino"]]
if fora_do_padrao != [NOME]:
    sys.exit("os FATOS dizem outros mudados fora do padrão: %s" % fora_do_padrao)
perm = [{"nome": NOME, "motivo": MOTIVO_PROPOSTO, "segmentos_so_na_v416": so_a, "segmentos_so_na_v417": so_b,
         "o_que_mudou_dentro_do_registro": dentro, "o_que_a_rodada_selada_foi": rodada,
         "medido_em": "os cores e o selo dos cofres v416 e v417, por script (propor_semantica_rev1_v417.py)"}]
S1 = dict(S)
S1.update({"revisao": 1, "mudados_permitidos": perm, "estatuto": "PROPOSTA (à espera da revisão da gerência c1)", "revisor": None,
           "proposta_por": "claude-site-custodia (construtor); a revisão é de outra sessão", "rev0_sha256": sha(rev0)})
prop = W / "SEMANTICA_CUSTODIA.rev1.PROPOSTA_v417.json"
dados = (json.dumps(S1, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if prop.exists() and prop.read_bytes() != dados and "--regravar" not in sys.argv:
    sys.exit("PARAR: a proposta já existe com outro conteúdo (%s); use --regravar se a mudança é querida" % prop)
tmp = prop.with_name(prop.name + ".tmp")
tmp.write_bytes(dados)
assert tmp.stat().st_size == len(dados)
os.replace(tmp, prop)
print("proposta:", prop, len(dados), "B sha16", hashlib.sha256(dados).hexdigest()[:16])
print("só na v416:", so_a)
print("só na v417:", so_b)
print("dentro do registro:", json.dumps(dentro, ensure_ascii=False))
print("a rodada selada:", json.dumps(rodada, ensure_ascii=False))
print("revisão do rascunho (rev0): estatuto %s, revisor %s, mudados_permitidos %s" % (S.get("estatuto"), S.get("revisor"), S.get("mudados_permitidos")))
