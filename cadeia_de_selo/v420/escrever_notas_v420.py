# -*- coding: utf-8 -*-
"""escrever_notas_v420.py -- (gerencia c1) writes the first version of NOTAS_DA_MONTAGEM_v420.md, the manager's working notebook of the v420
(it does not enter the program). Every hash and number is READ here from the files of the chain; nothing is typed. Refuses to overwrite:
later sections are appended beside, dated.
usage: python -I -B -X utf8 escrever_notas_v420.py"""
import glob
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CUN = os.path.join(os.path.dirname(os.path.dirname(HERE)), "cunhagens_13out")
rd = lambda p: open(p, "rb").read()
s16 = lambda p: hashlib.sha256(rd(p)).hexdigest()[:16]
js = lambda p: json.loads(rd(p))
at = lambda *a: os.path.join(HERE, *a)
fmt = lambda x: "{:,}".format(x).replace(",", ".")
DST = at("NOTAS_DA_MONTAGEM_v420.md")
assert not os.path.exists(DST), "the notebook already exists: append beside, never overwrite"

FALA = os.path.join(CUN, "OPERADOR_23dez_ja_esta_no_git_pull_15_o_final_para_fecharmos_a_v420_a_fronteira_custo_existencial_do_feixo_referencial_do_nome_verbatim.txt")
CAN = js(at("CANDIDATO_v420.json"))
assert hashlib.sha256(rd(CAN["candidato"])).hexdigest() == CAN["sha256"], "the candidate on disk is not the one of CANDIDATO_v420.json"
P = js(at("PEDRAS_PRS_v420.json"))
MG = js(at("gerencia_v420", "MANIFESTO_GERENCIA_v420.json"))
AUD = js(at("kernel", CAN["recibos_do_sandbox"]["audit"]))
BLD = js(at("kernel", CAN["recibos_do_sandbox"]["build"]))
FL = js(at("kernel", "FLAGS_v420.json"))
N = js(at("NADA_SE_PERDEU_v420.json"))
G = js(at("GUARDA_PRIVADA_v420_pre.json"))
DIF = js(at("CADEIA_v420_DIFERENCAS.json"))
ens = sorted(p for p in glob.glob(at("ENSAIO_A_SECO_v420_*.json")) if js(p).get("candidato_sha256") == CAN["sha256"])
assert ens and js(ens[-1])["passou"] is True, "the dry rehearsal of this candidate did not pass"
E = js(ens[-1])
assert N["candidato_sha256"] == CAN["sha256"] and N["nada_se_perdeu"] is True and G["candidato_sha256"] == CAN["sha256"] and G["termos_novos"] == 0
prep = sorted(glob.glob(at("PREPARO_DA_PASTA_v420_*.json")))[-1]
prep_e = sorted(glob.glob(at("PREPARO_DA_PASTA_ENSAIO_v420_*.json")))[-1]
assert js(prep)["pronto"] is True and js(prep_e)["pronto"] is True
BANCADA = os.path.join(os.path.dirname(os.path.dirname(HERE)), "bancada_de_derivacao", "20261223_a_fronteira_e_o_custo_existencial_do_feixe")
assert os.path.isdir(BANCADA)

mods = []
for m in MG["modulos"]:
    pr = m["procedencia"]
    de = ("pull request %s, commit `%s`, original conferido contra o blob do commit" % (pr["pull_request"], pr["commit"][:12])) if pr.get("pull_request") \
        else "escrito pela gerência a partir da frase do autor de 23/12"
    mods.append("   - `%s`: %d teoremas; %s; compilado no sandbox da caixa (%s), só com os três axiomas." % (m["modulo"], m["teoremas"], de, m["compilacao"]["ultima_linha"]))

txt = """# Notas da montagem da v420 (gerência c1; caderno de trabalho, não entra no programa)

Molde: `v419\\NOTAS_DA_MONTAGEM_v419.md` (a ordem da cadeia, o gerador do candidato, as lições). A palavra do autor está por bytes em `work\\cunhagens_13out\\%(fala)s` (sha16 `%(fala16)s`).

**A v420 só se sela pela rodada completa. A rodada completa para o servidor do modelo nativo e o religa no fecho: antes do lançamento falta a palavra do autor sobre isso.**

## O que a v420 traz

1. **Três módulos da casa, todos pelo canal da gerência** (`gerencia_v420\\MANIFESTO_GERENCIA_v420.json`, contrato `%(mgc)s`, sha16 `%(mg16)s`). O catálogo (`PEDRAS_PRS_v420.json`, sha16 `%(pe16)s`) não congelou pull request.
%(mods)s
2. **A frase do autor de 23/12, derivada antes de perguntar** (bancada `work\\bancada_de_derivacao\\20261223_a_fronteira_e_o_custo_existencial_do_feixe`). O módulo `AFronteiraEOCustoExistencialDoFeixe` a lê em três faces: em atos e nats; na fita; pelo corte. Na fita, a leitura existencial do feixe referencial é `decideSAT`; ela existe na máquina padrão que recebe só a fórmula, com relógio exponencial; a fronteira é a mesma leitura com relógio polinomial. Isso é uma equivalência, não um habitante.
3. **`AFronteira` segue [OPEN].** Falta um objeto: um termo de tempo polinomial para `decideSAT` na máquina padrão que recebe só a fórmula. A medida da bancada é parede medida deste leitor, não falsificação. Nenhuma igualdade nem diferença de classes é afirmada.
4. **O gate não muda de regra.** O veredito esperado é o da base selada: `%(gate)s`.

## De onde vêm as leituras da página

- A última leitura da seção 5 vem da frase do autor de 23/12, por bytes. O que vem depois dos dois-pontos nela (o que é o feixe referencial, a leitura existencial e o custo) é leitura da gerência.
- As outras seis a gerência leu nos cabeçalhos dos dois módulos do pull request 15, que as dão como do autor. A gerência não as tem por bytes dele: [DECLARADO pelo pull request].
- Leituras da gerência sobre a mensagem de 23/12: o trecho de “A meta está bloqueada” até “apenas no trio.” é o relatório de outro modelo, colado junto; «feixo» é “feixe”; e a palavra de que o pull request 15 é o final para fechar a v420 é lida como a ordem de fechar a v420 com ele. Essa última leitura vai escrita como da gerência no recibo da palavra e na revisão.

## Decisões de desenho (da gerência)

- **A v420 não muda função herdada.** Por isso não há tabela de trocas do artigo (o gerador registrou %(nart)d trocas) e duas dívidas de texto ficam como estão (ver abaixo).
- **O cabeçalho de cada módulo do pull request perdeu o parágrafo que transcrevia falas com data** antes de entrar na pasta da gerência (o programa guarda o que é verdade; a conversa fica ao lado). O manifesto diz isso módulo a módulo, com o hash do original.
- **As ferramentas que a v419 escreveu à mão são derivadas na v420** (o pacote da revisão, o aprovador do lançamento, a comparação dos artigos, a que escreve a revisão e a da isenção de termo privado), cada troca ancorada e com o motivo em `CADEIA_v420_DIFERENCAS.json`.
- **O aprovador do lançamento** confere a cabeça do pull request 15 no remoto contra o commit lido, que a derivação tira do manifesto da gerência. Se a cabeça andou, recusa.
- **A ferramenta da revisão pede, como terceiro argumento, a palavra do autor sobre o servidor do modelo nativo**, por bytes. Sem esse arquivo não há revisão, e sem revisão o lançador da completa recusa.

## Feito e conferido (23/12/2026)

1. **Caixa** (`C:\\t\\k420\\final`, passagem `%(pass)s`): construção e auditoria com código 0; %(decl)s declarações, %(thm)s teoremas, %(fora)d fora dos três axiomas; %(novas)s declarações novas da casa, %(perd)d perdidas, zero `sorryAx`; hash formal previsto `%(formal)s`, %(ent)s entradas.
2. **Bandeiras** (`kernel\\FLAGS_v420.json`): %(nfl)d, todas as checagens certas; escada %(e0)s → %(e1)s.
3. **Texto do registro** (`o_que_fica_claro_v420\\TEXTO_DO_REGISTRO_v420.json`, sha16 `%(reg16)s`) e **páginas finais**: PT sha16 `%(pt16)s`, EN sha16 `%(en16)s`; P = nP: PT `%(npt16)s`, EN `%(nen16)s`. Passaram o portão de forma, a guarda de frases e o conferidor de nomes.
4. **Candidato** `C:\\t\\k420\\candidato\\um.py`: sha16 `%(can16)s`, %(bytes)s B, %(rem)d remendos ancorados sobre a v419 selada (`%(base16)s`); autoteste herdado da v419 (`%(inh)s`).
5. **Nada se perdeu:** %(nt)s de %(nt0)s teoremas das fontes congeladas no kernel do candidato, só com os três axiomas; %(ncb)s com bandeira.
6. **Guarda privada (fase pré):** %(ga)d artefatos, %(gt)d termo novo. A decisão de isenção da v420 é a da v419 levada pelo mesmo rito, a mesma lista.
7. **Pastas:** `C:\\t\\k420\\rodada` e `C:\\t\\k420\\curta` prontas (`%(prep)s`, `%(prepe)s`).
8. **Ensaio a seco** (`%(ens)s`): passou; escada %(esc)s; os %(nreg)d registros novos selam; artigo em PDF nas duas línguas, com a seção da v420 e o item da v420 em P = nP.
9. **Cadeia derivada** (`derivar_cadeia_v420.py`): %(nfer)d ferramentas, %(nanc)d trocas ancoradas.

## Dívidas de texto herdadas que ficam

- No artigo em inglês, duas frases trazem em português a razão dada pelo programa na rodada.
- O segmento `REUSE_REFUSED_NO_VALID_CACHE` do veredito do pilar aparece também quando a chave do reaproveitamento está desligada.
- “do item anterior (`rigidity`)” no bloco público da seção 3 da v419.
- A parte `p_igual_np.md` do README para no arco da v416.
- Três deslizes de concordância na revisão R1 da v419.

## A fazer, nesta ordem

1. A rodada curta bater (o conferidor dizer `TUDO_BATE`).
2. Congelar o pacote da revisão (`pacote_revisao_v420.py`).
3. Ter a palavra do autor sobre o servidor do modelo nativo, por bytes; escrever a revisão; aprovar o lançamento.
4. A rodada completa (cerca de 5 h), sem acordar a sessão.
5. A cadeia de depois da rodada; a revisão final; o handoff à custódia; a memória, a linhagem e o Atlas.
""" % {"fala": os.path.basename(FALA), "fala16": s16(FALA), "mgc": MG["contrato"], "mg16": s16(at("gerencia_v420", "MANIFESTO_GERENCIA_v420.json")),
       "pe16": s16(at("PEDRAS_PRS_v420.json")), "mods": "\n".join(mods), "gate": CAN["gate_esperado"], "nart": CAN["trocas_do_artigo"],
       "pass": os.path.basename(CAN["recibos_do_sandbox"]["build"])[-20:-5], "decl": fmt(CAN["cobertura"]["decl"]), "thm": fmt(CAN["cobertura"]["thm"]),
       "fora": CAN["cobertura"]["fora_do_trio"], "novas": fmt(CAN["novas_da_casa"]), "perd": AUD["perdidas"] if isinstance(AUD["perdidas"], int) else len(AUD["perdidas"]), "formal": CAN["hash_formal_previsto"][:16],
       "ent": fmt(CAN["entradas_do_hash"]), "nfl": FL["n_flags"], "e0": fmt(CAN["escada"][0]), "e1": fmt(CAN["escada"][1]),
       "reg16": s16(at("o_que_fica_claro_v420", "TEXTO_DO_REGISTRO_v420.json")), "pt16": CAN["paginas"]["pt"][:16], "en16": CAN["paginas"]["en"][:16],
       "npt16": CAN["paginas_p_igual_np"]["pt"][:16], "nen16": CAN["paginas_p_igual_np"]["en"][:16], "can16": CAN["sha256"][:16], "bytes": fmt(CAN["bytes"]),
       "rem": CAN["n_remendos"], "base16": CAN["base_sha256"][:16], "inh": CAN["heranca_do_autoteste"]["estado_no_selo"],
       "nt": fmt(N["total"]["no_audit_no_trio"]), "nt0": fmt(N["total"]["teoremas_na_fonte_congelada"]), "ncb": fmt(N["total"]["com_bandeira"]),
       "ga": G["n_artefatos"], "gt": G["termos_novos"], "prep": os.path.basename(prep), "prepe": os.path.basename(prep_e), "ens": os.path.basename(ens[-1]),
       "esc": "%s/%s" % (fmt(E["escada"][0]), fmt(E["escada"][1])), "nreg": len(E["registros_v420"]), "nfer": DIF["n_ferramentas"], "nanc": DIF["n_substituicoes_ancoradas"]}
assert BLD["rc"] == 0 and AUD["rc"] == 0 and not AUD["fora_do_trio"] and AUD["sorryAx_no_log"] == 0 and all(FL["checagens"].values())
b = txt.encode("utf-8")
with open(DST + ".tmp", "wb") as fh:
    fh.write(b)
assert os.path.getsize(DST + ".tmp") == len(b)
os.replace(DST + ".tmp", DST)
print(os.path.basename(DST), len(b), "B", hashlib.sha256(b).hexdigest()[:16])
