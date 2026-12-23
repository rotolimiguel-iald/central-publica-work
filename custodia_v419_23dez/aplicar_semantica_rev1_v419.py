# -*- coding: utf-8 -*-
r"""Grava a SEMANTICA_CUSTODIA.rev1.json da v419 no cofre, REVISADA pela gerência c1 (construtor ≠ revisor; claude-site-custodia, 23/12/2026).
Molde: work\custodia_v417_14dez\aplicar_semantica_rev1_v417.py. Parte da PROPOSTA que a gerência revisou
(work\custodia_v419_23dez\SEMANTICA_CUSTODIA.rev1.PROPOSTA_v419.json, sha16 aa876bae6ff5e506, que fica como está) e da revisão dela, guardada
como chegou em REVISAO_C1_SEMANTICA_rev1_v419_23dez.txt. O motivo e a linha do revisor saem desse arquivo por script (nunca redigitados).
Confere de novo o rascunho rev0 do cofre, os segmentos nos dois cores e cada fato que o motivo afirma (fail-closed). As mudanças são só as que a
gerência autorizou: o motivo, a linha do revisor, o estatuto e a precisão dos checks (o campo vazio sai; entra all_verified, lido do core).
Nunca sobrescreve; temporário -> tamanho -> substituir. Sem --gravar, só mostra."""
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
PROP = W / "SEMANTICA_CUSTODIA.rev1.PROPOSTA_v419.json"
REV = W / "REVISAO_C1_SEMANTICA_rev1_v419_23dez.txt"
ALVO = COFRE / "SEMANTICA_CUSTODIA.rev1.json"
NOME = "quantum_pillar_reuse_v386"
CANDIDATO = CEN / "work" / "cadeia_de_selo" / "v419" / "gerar_candidato_v419.py"
HORA_RECEBIDA = "12h55"   # a mensagem da gerência chegou a esta sessão às 12:54:48 de 23/12/2026 (hora de Brasília; 15:54:48Z na transcrição)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ler(p):
    return json.load(open(p, encoding="utf-8"))


def parar(msg):
    sys.exit("PARAR: " + msg)


if ALVO.exists():
    parar("já existe " + str(ALVO))
sp = sha(PROP)
if not sp.startswith("aa876bae6ff5e506"):
    parar("a proposta não é a que a gerência revisou (sha16 %s)" % sp[:16])
rt = REV.read_text(encoding="utf-8")
if "sha16 aa876bae6ff5e506" not in rt or not rt.startswith("Revisão da gerência c1 sobre a SEMANTICA_CUSTODIA rev1 da v419: DE ACORDO"):
    parar("o arquivo da revisão não é o da proposta revisada")
# o motivo: o parágrafo depois do título do item 2, até o item 3
m = re.search(r"\n2\. O motivo \([^\n]*\):\n\n(.+?)\n\n3\. Duas precisões", rt, re.S)
if not m or "\n" in m.group(1):
    parar("o motivo não se lê como um parágrafo só no arquivo da revisão")
MOTIVO = m.group(1)
mr = re.search(r'^"revisor": "(.+?\(recebida pela custódia cerca de )HHhMM\)"$', rt, re.M)
if not mr:
    parar("a linha do revisor não se lê no arquivo da revisão")
REVISOR = mr.group(1) + HORA_RECEBIDA + ")"
ABERTURA = rt.split("\n", 1)[0]
# os fatos que o motivo afirma, conferidos aqui
if not CANDIDATO.is_file() or not sha(CANDIDATO).startswith("fad897556d4679d4"):
    parar("gerar_candidato_v419.py não tem o sha16 que o motivo cita")
P = ler(PROP)
rev0 = COFRE / "SEMANTICA_CUSTODIA.json"
if sha(rev0) != P["rev0_sha256"]:
    parar("o rascunho rev0 do cofre mudou desde a proposta")
S0 = ler(rev0)
_ACRESCIDOS = {"revisao", "mudados_permitidos", "estatuto", "revisor", "proposta_por", "rev0_sha256"}
if any(P.get(k) != S0[k] for k in S0 if k not in _ACRESCIDOS) or set(P) - set(S0) - _ACRESCIDOS:
    parar("a proposta não é o rev0 acrescido")
ca, cb = ler(COFRE_A / "um_absoluto.json")["core"], ler(COFRE / "um_absoluto.json")["core"]
mp = P["mudados_permitidos"]
if [x["nome"] for x in mp] != [NOME]:
    parar("a proposta traz outros nomes: %s" % [x["nome"] for x in mp])
a, b = str(ca[NOME]["verdict"]).split("__"), str(cb[NOME]["verdict"]).split("__")
so_a, so_b = [x for x in a if x not in b], [x for x in b if x not in a]
if (so_a, so_b) != (mp[0]["segmentos_so_na_v418"], mp[0]["segmentos_so_na_v419"]):
    parar("os segmentos de %s não são mais os da proposta" % NOME)
ra, rb = ca[NOME], cb[NOME]
fatos = {
    "chaves que diferem = verdict, result_sha256, run_id": sorted(k for k in set(ra) | set(rb) if ra.get(k) != rb.get(k)) == ["result_sha256", "run_id", "verdict"],
    "mode COMPUTE e reused false nas duas": all(r.get("mode") == "COMPUTE" and r.get("reused") is False for r in (ra, rb)),
    "verdict_same_as_v385_sealed true nas duas": all(r.get("verdict_same_as_v385_sealed") is True for r in (ra, rb)),
    "switch_reuse_v386 false nas duas": all(r.get("switch_reuse_v386") is False for r in (ra, rb)),
    "all_verified true nas duas": all(r.get("all_verified") is True for r in (ra, rb)),
    "does_not_gate_core true nas duas": all(r.get("does_not_gate_core") is True for r in (ra, rb)),
    "sem as listas diz, limites e checks": all(k not in r for r in (ra, rb) for k in ("diz", "limites", "checks")),
    "REUSE_REFUSED_NO_VALID_CACHE nas duas": all("REUSE_REFUSED_NO_VALID_CACHE" in str(r.get("verdict")) for r in (ra, rb)),
    "reprodutibilidade igual nas duas, compared false": ca["quantum_pillar_reproducibility_v385"] == cb["quantum_pillar_reproducibility_v385"]
        and cb["quantum_pillar_reproducibility_v385"].get("compared") is False,
    "prova_3_gpu transporta o veredito do registro": all(
        ((c.get("estatuto_da_prova_v391") or {}).get("prova_3_gpu") or {}).get("numeros", {}).get("reuse_verdict_v386") == c[NOME]["verdict"] for c in (ca, cb)),
}
ruins = [k for k, ok in fatos.items() if not ok]
if ruins:
    parar("fato do motivo que não confere: %s" % ruins)
# a precisão dos checks: o campo vazio sai; entra o campo que o registro tem, lido do core
rod = dict(mp[0]["o_que_a_rodada_selada_foi"])
if rod.pop("checks_do_registro_todos_ok", "ausente") == "ausente":
    parar("a proposta não traz o campo dos checks que a gerência mandou trocar")
rod[NOME + ".all_verified"] = rb.get("all_verified")
perm = [dict(mp[0], motivo=MOTIVO, motivo_por="gerência c1, na revisão (texto dela, verbatim)", o_que_a_rodada_selada_foi=rod)]
S1 = dict(P)
S1.update({
    "mudados_permitidos": perm, "estatuto": "REVISADA", "revisor": REVISOR,
    "revisao_da_gerencia": ABERTURA,
    "revisao_da_gerencia_arquivo": {"arquivo": str(REV.relative_to(CEN)), "sha256": sha(REV)},
    "proposta_revisada_sha256": sp,
    "conferido_pela_custodia_antes_de_gravar": {"gerar_candidato_v419.py": sha(CANDIDATO), "fatos_do_motivo": sorted(fatos)},
})
d = (json.dumps(S1, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
print(json.dumps({k: S1[k] for k in ("versao", "estatuto", "revisor", "revisao")}, ensure_ascii=False))
print("motivo:", len(MOTIVO), "car. | começa:", MOTIVO[:90], "| fatos conferidos:", len(fatos))
print("o_que_a_rodada_selada_foi:", json.dumps(rod, ensure_ascii=False))
if "--gravar" not in sys.argv:
    print("MODO SECO: nada foi gravado (use --gravar); a rev1 teria %d B" % len(d))
    sys.exit(0)
tmp = ALVO.with_name(ALVO.name + ".tmp")
tmp.write_bytes(d)
assert tmp.stat().st_size == len(d)
os.replace(tmp, ALVO)
assert sha(ALVO) == hashlib.sha256(d).hexdigest()
print("rev1 gravada:", ALVO, len(d), "B sha16", hashlib.sha256(d).hexdigest()[:16])
