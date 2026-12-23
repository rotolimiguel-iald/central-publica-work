# -*- coding: utf-8 -*-
r"""A PROPOSTA da SEMANTICA_CUSTODIA.rev1 da v419, para a revisão da gerência c1 (construtor ≠ revisor; claude-site-custodia, 23/12/2026).
Molde: work\custodia_v417_14dez\propor_semantica_rev1_v417.py. O C4 parou no S8 da pedra genérica: o registro `quantum_pillar_reuse_v386` mudou
de veredito da v418 para a v419 de forma que não é só dígito e pino. Lê o rascunho rev0 que o C3 gravou no cofre e acrescenta esse registro a
`mudados_permitidos`, com os segmentos MEDIDOS nos dois cores (cofre v418 e cofre v419), o que mudou dentro do registro, o que a rodada selada
foi (lido do selo e do core) e um motivo PROPOSTO, que é a frase do próprio handoff da v419 sobre esse registro, lida por script. Grava só a
proposta nesta pasta; a rev1 no cofre só com a revisão da gerência. Nada mais é escrito."""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
OC = CEN / "vault" / "originals_copy"
COFRE, COFRE_A = OC / "um_unificado_v419", OC / "um_unificado_v418"
W = CEN / "work" / "custodia_v419_23dez"
HANDOFF = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v419_CUSTODIA.md")
NOME = "quantum_pillar_reuse_v386"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ler(p):
    return json.load(open(p, encoding="utf-8"))


rev0 = COFRE / "SEMANTICA_CUSTODIA.json"
if not rev0.is_file():
    sys.exit("o rascunho rev0 ainda não está no cofre (o C3 não rodou): %s" % rev0)
S = ler(rev0)
# o motivo proposto: a linha do handoff sobre o registro, na seção «Mudanças de propósito em registros herdados»
ht = HANDOFF.read_text(encoding="utf-8")
ini = ht.index("**Mudanças de propósito em registros herdados:**")
fim = ht.index("\n\n", ini)
linhas = [l for l in ht[ini:fim].splitlines() if l.startswith("- %s:" % NOME)]
if len(linhas) != 1:
    sys.exit("PARAR: o handoff não traz exatamente uma linha de %s na seção das mudanças de propósito (%d)" % (NOME, len(linhas)))
frase_handoff = linhas[0][2:].strip()
MOTIVO_PROPOSTO = ("Do handoff da v419 (HANDOFF_v419_CUSTODIA.md, sha16 %s, «Mudanças de propósito em registros herdados»; texto da gerência, verbatim): %s"
                   % (sha(HANDOFF)[:16], frase_handoff))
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
    dentro[campo] = {"itens_v418": len(xa), "itens_v419": len(xb), "sairam": sum(1 for x in xa if x not in xb), "entraram": sum(1 for x in xb if x not in xa)}
outras = sorted(k for k in set(ca[NOME]) | set(cb[NOME]) if k not in ("verdict", "diz", "limites", "checks") and ca[NOME].get(k) != cb[NOME].get(k))
rc = selo.get("rite_checkpoints") or {}
rep = cb.get("quantum_pillar_reproducibility_v385") or {}
rodada = {"rite_checkpoints.switch_on": rc.get("switch_on"), "rite_checkpoints.reused": rc.get("reused"), "rite_checkpoints.reading": rc.get("reading"),
          "selftest_inheritance_v417_no_selo": "selftest_inheritance_v417" in selo, "fail_closed_selftest": selo.get("fail_closed_selftest"),
          NOME + ".reused": cb[NOME].get("reused"), NOME + ".mode": cb[NOME].get("mode"),
          NOME + ".verdict_same_as_v385_sealed": cb[NOME].get("verdict_same_as_v385_sealed"),
          "quantum_pillar_reproducibility_v385.compared": rep.get("compared"), "quantum_pillar_reproducibility_v385.why": rep.get("why"),
          "checks_do_registro_todos_ok": all(x.get("ok") is True for x in cb[NOME].get("checks") or [])}
# os outros mudados são «só dígitos e pino» (conferido pelos FATOS do cofre): não entram em mudados_permitidos
F = ler(COFRE / "FATOS_CUSTODIA.json")
fora_do_padrao = [m["nome"] for m in F["registro"]["mudados"] if not m["so_digitos_e_pino"]]
if fora_do_padrao != [NOME]:
    sys.exit("os FATOS dizem outros mudados fora do padrão: %s" % fora_do_padrao)
perm = [{"nome": NOME, "motivo": MOTIVO_PROPOSTO, "segmentos_so_na_v418": so_a, "segmentos_so_na_v419": so_b,
         "o_que_mudou_dentro_do_registro": dentro, "outras_chaves_do_registro_mudadas": outras, "o_que_a_rodada_selada_foi": rodada,
         "medido_em": "os cores e o selo dos cofres v418 e v419, por script (propor_semantica_rev1_v419.py)"}]
S1 = dict(S)
S1.update({"revisao": 1, "mudados_permitidos": perm, "estatuto": "PROPOSTA (à espera da revisão da gerência c1)", "revisor": None,
           "proposta_por": "claude-site-custodia (construtor); a revisão é de outra sessão", "rev0_sha256": sha(rev0)})
prop = W / "SEMANTICA_CUSTODIA.rev1.PROPOSTA_v419.json"
dados = (json.dumps(S1, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if prop.exists() and prop.read_bytes() != dados and "--regravar" not in sys.argv:
    sys.exit("PARAR: a proposta já existe com outro conteúdo (%s); use --regravar se a mudança é querida" % prop)
tmp = prop.with_name(prop.name + ".tmp")
tmp.write_bytes(dados)
assert tmp.stat().st_size == len(dados)
os.replace(tmp, prop)
print("proposta:", prop, len(dados), "B sha16", hashlib.sha256(dados).hexdigest()[:16])
print("só na v418:", so_a)
print("só na v419:", so_b)
print("dentro do registro:", json.dumps(dentro, ensure_ascii=False), "| outras chaves mudadas:", outras)
print("a rodada selada:", json.dumps(rodada, ensure_ascii=False))
print("motivo proposto:", MOTIVO_PROPOSTO)
print("revisão do rascunho (rev0): estatuto %s, revisor %s, mudados_permitidos %s, sha16 %s" % (S.get("estatuto"), S.get("revisor"), S.get("mudados_permitidos"), sha(rev0)[:16]))
