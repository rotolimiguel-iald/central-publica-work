# -*- coding: utf-8 -*-
r"""Grava a SEMANTICA_CUSTODIA.rev1.json da v417 no cofre, REVISADA pela gerência c1 (construtor ≠ revisor; claude-site-custodia, 14/12/2026).
Molde: work\custodia_v415_26nov\aplicar_semantica_rev1_v415.py. Parte da PROPOSTA que a gerência revisou
(work\custodia_v417_14dez\SEMANTICA_CUSTODIA.rev1.PROPOSTA_v417.json, sha16 8433f268bfdd8679, que fica como está), confere de novo o rascunho
rev0 do cofre e os segmentos nos dois cores, e troca o MOTIVO pelo texto da gerência, verbatim (mensagem de 14/12/2026). Acrescenta, a pedido
dela, a nota do segundo registro antigo mudado de propósito (kh_n1_cobertura_v416, sem mudança de veredito), com a medida da custódia ao lado.
O arquivo da ordem que o motivo cita é conferido por sha256 aqui. Nunca sobrescreve; temporário -> tamanho -> substituir. Sem --gravar, só mostra."""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
OC = CEN / "vault" / "originals_copy"
COFRE, COFRE_A = OC / "um_unificado_v417", OC / "um_unificado_v416"
W = CEN / "work" / "custodia_v417_14dez"
PROP = W / "SEMANTICA_CUSTODIA.rev1.PROPOSTA_v417.json"
ALVO = COFRE / "SEMANTICA_CUSTODIA.rev1.json"
NOME = "arquivo_unico_v414"
ORDEM_CITADA = (CEN / "work" / "cunhagens_13out"
                / "OPERADOR_01dez_agora_vamos_comecar_a_preparar_a_v417_com_os_ultimos_avancos_com_o_kimi_e_o_codex_somente_a_curta_e_publicar_tudo_verbatim.txt")
ORDEM_SHA16 = "0907a6156dd6bb73"   # o que a gerência escreveu; conferido abaixo contra o arquivo
REVISOR_DA_GERENCIA = ("gerência c1 (central-de-patentes-2e), mensagem de 14/12/2026; autora da mudança no programa, distinta do script e da sessão "
                       "que rascunharam esta semântica")
MOTIVO_DA_GERENCIA = (
    "Mudança deliberada da gerência na montagem do candidato (gerar_candidato_v417.py, passo 4): regra do programa, não resultado da rodada. Na "
    "v416 o registro só era verdadeiro numa rodada completa: exigia o pilar no modo COMPUTE e dizia o selo só depois do autoteste. O programa já "
    "sabia reaproveitar ritos pela chave (v321) e o pilar pela chave (v386); a v417 acrescenta o autoteste herdado da rodada completa selada da "
    "versão-base, sob condições que o próprio programa confere (o selo da base pinado; a fonte da auditoria e os arquivos de que ela depende "
    "iguais aos da base; faltando qualquer uma, o autoteste roda). A origem é a ordem do autor de 01/12/2026, por bytes "
    r"(work\cunhagens_13out\OPERADOR_01dez_agora_vamos_comecar_a_preparar_a_v417_com_os_ultimos_avancos_com_o_kimi_e_o_codex_somente_a_curta_e_publicar_tudo_verbatim.txt, "
    "sha16 0907a6156dd6bb73), de rodar só a curta e publicar; o mecanismo é desenho da gerência (selo_por_heranca_v417.py). O registro passou a "
    "dizer os dois ramos de cada par, e o selo diz qual valeu. Na rodada selada da v417, que foi completa, valeu o primeiro ramo de cada par: a "
    "chave dos ritos desligada, nenhum rito reaproveitado, o pilar no modo COMPUTE e o autoteste rodado nela (o selo não traz o bloco da "
    "herança). O gate e as negações do registro não mudam; os 13 checks estão ok.")
OUTRO_DA_GERENCIA = (
    "`kh_n1_cobertura_v416`, checks k2, k3 e k6 (gerar_candidato_v417.py, passo 4, `_V416_SPECS`). O operador foi de `igual` para `maior_igual` "
    "(k2, k3) e de `tamanho_igual` para `tamanho_maior_igual` (k6), com a descrição nova («… não são menos que as do sandbox da v416»). Motivo: o "
    "kernel cresceu; a igualdade com os números do sandbox da v416 seria falsa na v417, e «não menos» guarda o sentido de que nada coberto se "
    "perdeu. Na v417: veredito igual ao da v416, 20 checks ok, all_verified True.")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ler(p):
    return json.load(open(p, encoding="utf-8"))


if ALVO.exists():
    sys.exit("PARAR: já existe " + str(ALVO))
sp = sha(PROP)
if not sp.startswith("8433f268bfdd8679"):
    sys.exit("PARAR: a proposta não é a que a gerência revisou (sha16 %s)" % sp[:16])
if not ORDEM_CITADA.is_file() or not sha(ORDEM_CITADA).startswith(ORDEM_SHA16):
    sys.exit("PARAR: o arquivo da ordem que o motivo cita não existe ou não tem o sha16 dito (%s)" % ORDEM_SHA16)
P = ler(PROP)
rev0 = COFRE / "SEMANTICA_CUSTODIA.json"
if sha(rev0) != P["rev0_sha256"]:
    sys.exit("PARAR: o rascunho rev0 do cofre mudou desde a proposta")
S0 = ler(rev0)
_ACRESCIDOS = {"revisao", "mudados_permitidos", "estatuto", "revisor", "proposta_por", "rev0_sha256"}
if any(P.get(k) != S0[k] for k in S0 if k not in _ACRESCIDOS) or set(P) - set(S0) - _ACRESCIDOS:
    sys.exit("PARAR: a proposta não é o rev0 acrescido")
ca, cb = ler(COFRE_A / "um_absoluto.json")["core"], ler(COFRE / "um_absoluto.json")["core"]
m = P["mudados_permitidos"]
if [x["nome"] for x in m] != [NOME]:
    sys.exit("PARAR: a proposta traz outros nomes: %s" % [x["nome"] for x in m])
a, b = str(ca[NOME]["verdict"]).split("__"), str(cb[NOME]["verdict"]).split("__")
if ([x for x in a if x not in b], [x for x in b if x not in a]) != (m[0]["segmentos_so_na_v416"], m[0]["segmentos_so_na_v417"]):
    sys.exit("PARAR: os segmentos de %s não são mais os da proposta" % NOME)
perm = [dict(m[0], motivo=MOTIVO_DA_GERENCIA, motivo_por="gerência c1, na revisão (texto dela, verbatim)")]
# o segundo registro: a medida da custódia, dos dois cores
K = "kh_n1_cobertura_v416"
xa, xb = ca[K], cb[K]
mud = [(i, x.get("descricao"), y.get("descricao")) for i, (x, y) in enumerate(zip(xa.get("checks") or [], xb.get("checks") or [])) if x != y]
so_descricao = all(sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k)) == ["descricao"]
                   for x, y in zip(xa.get("checks") or [], xb.get("checks") or []) if x != y)
medida_k = {"veredito_igual_ao_da_v416": xa.get("verdict") == xb.get("verdict"), "checks_v416": len(xa.get("checks") or []), "checks_v417": len(xb.get("checks") or []),
            "checks_ok_na_v417": sum(1 for x in xb.get("checks") or [] if x.get("ok") is True), "all_verified_v417": xb.get("all_verified"),
            "checks_com_descricao_trocada": [{"posicao_na_lista": i, "v416": d0, "v417": d1} for i, d0, d1 in mud],
            "so_a_descricao_mudou_no_core": so_descricao,
            "outras_chaves_do_registro_mudadas": sorted(k for k in set(xa) | set(xb) if k != "checks" and xa.get(k) != xb.get(k))}
if not (medida_k["veredito_igual_ao_da_v416"] and medida_k["checks_ok_na_v417"] == medida_k["checks_v417"] == 20 and len(mud) == 3 and xb.get("all_verified") is True):
    sys.exit("PARAR: a medida de %s não é a que a gerência descreveu: %s" % (K, json.dumps(medida_k, ensure_ascii=False)[:600]))
hora = time.strftime("%Hh%M")
S1 = dict(P)
S1.update({
    "mudados_permitidos": perm, "estatuto": "REVISADA",
    "revisor": "%s (recebida pela custódia cerca de %s)" % (REVISOR_DA_GERENCIA, hora),
    "revisao_da_gerencia": ("de acordo: a mudança é deliberada e legítima; os segmentos, o que mudou dentro do registro e a rodada selada foram "
                            "conferidos por ela, por script, nos dois cores selados; o motivo da proposta foi trocado pelo texto dela. Ressalva "
                            "dela: é a autora da mudança no programa; o que revisou é o rascunho da semântica, e a legitimidade se apoia na "
                            "ordem do autor por bytes, no registro verificado na rodada completa selada e no «diz» do próprio registro"),
    "proposta_revisada_sha256": sp,
    "ordem_citada_no_motivo": {"arquivo": str(ORDEM_CITADA.relative_to(CEN)), "sha256": sha(ORDEM_CITADA)},
    "outros_registros_antigos_mudados_de_proposito": [{
        "nome": K, "muda_o_veredito": False,
        "o_que": OUTRO_DA_GERENCIA, "o_que_por": "gerência c1, na revisão (texto dela, verbatim)",
        "nota_da_custodia": ("«operador», no texto acima, é o operador de comparação do check, não o autor. Como o veredito não muda, o S8 da pedra "
                             "não para neste registro e ele não entra em mudados_permitidos; fica dito aqui a pedido da gerência"),
        "medido_pela_custodia": medida_k,
        "medido_em": "os cores dos cofres v416 e v417, por script (aplicar_semantica_rev1_v417.py)"}],
    "o_handoff_nao_avisa": ("dito pela gerência na revisão: o handoff da v417 não avisa de nenhuma das duas mudanças; só o bloco da linhagem diz a "
                            "do arquivo_unico_v414; entra como lição para o compositor da próxima versão"),
})
d = (json.dumps(S1, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
print(json.dumps({k: S1[k] for k in ("versao", "estatuto", "revisor", "revisao")}, ensure_ascii=False))
print("medida de %s: %s" % (K, json.dumps(medida_k, ensure_ascii=False)[:700]))
if "--gravar" not in sys.argv:
    print("MODO SECO: nada foi gravado (use --gravar); a rev1 teria %d B" % len(d))
    sys.exit(0)
tmp = ALVO.with_name(ALVO.name + ".tmp")
tmp.write_bytes(d)
assert tmp.stat().st_size == len(d)
os.replace(tmp, ALVO)
assert sha(ALVO) == hashlib.sha256(d).hexdigest()
print("rev1 gravada:", ALVO, len(d), "B sha16", hashlib.sha256(d).hexdigest()[:16], "| motivo", len(perm[0]["motivo"]), "car.")
