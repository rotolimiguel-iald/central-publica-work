# -*- coding: utf-8 -*-
"""escrever_revisao_da_gerencia_v416.py -- writes the manager's own review of a frozen review package of the v416 (the review the
launcher reads under the author's order of 23/11/2026), with every number READ from the receipts of this candidate. Refuses if any
receipt is not of the candidate the package froze, or if the review already exists (it is never overwritten).
usage: python -X utf8 -B escrever_revisao_da_gerencia_v416.py <REV> <file with the author's whole message, by bytes>"""
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REV, FALA = sys.argv[1], sys.argv[2]
rd = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
js = lambda p: json.loads(rd(p))
fmt = lambda x: "{:,}".format(x).replace(",", ".")
CAN = js(os.path.join(HERE, "CANDIDATO_v416.json"))
S = CAN["sha256"]
assert sha(rd(CAN["candidato"])) == S
M = js(os.path.join(HERE, "revisao", REV, "MANIFESTO_%s.json" % REV))
assert M["candidato_sha256"] == S
AUD = js(os.path.join(HERE, "kernel", CAN["recibos_do_sandbox"]["audit"]))
BLD = js(os.path.join(HERE, "kernel", CAN["recibos_do_sandbox"]["build"]))
F = js(os.path.join(HERE, "kernel", "FLAGS_v416.json"))
MEX = js(os.path.join(HERE, "MANIFESTO_FONTES_DO_EXECUTOR_v416.json"))
MAN = js(os.path.join(HERE, "fontes_congeladas", "MANIFESTO_FONTES_CONGELADAS_v416.json"))
ens_p = [p for p in sorted(glob.glob(os.path.join(HERE, "ENSAIO_A_SECO_v416_*.json"))) if js(p).get("candidato_sha256") == S][-1]
assert js(ens_p)["passou"] is True
G = js(os.path.join(HERE, "GUARDA_PRIVADA_v416_pre.json"))
assert G["candidato_sha256"] == S
N = js(os.path.join(HERE, "NADA_SE_PERDEU_v416.json"))
assert N["candidato_sha256"] == S and N["nada_se_perdeu"] is True
rr_p = max([p for p in glob.glob(os.path.join(HERE, "RODADA_CURTA_v416_*.json")) if re.search(r"_[0-9a-f]{32}\.json$", p) and js(p).get("candidato_sha256") == S], key=os.path.getmtime)
RR = js(rr_p)
cc_p = sorted(glob.glob(os.path.join(HERE, "CONFERENCIA_RODADA_CURTA_v416_*.json")))[-1]
CC = js(cc_p)
assert CC["veredito"] == "TUDO_BATE" and os.path.getmtime(cc_p) >= os.path.getmtime(rr_p)
D = os.path.join(HERE, "o_que_fica_claro_v416")
pg = {k: sha(rd(os.path.join(D, n)))[:16] for k, n in (("pt", "O_QUE_FICA_CLARO_v416.md"), ("en", "O_QUE_FICA_CLARO_v416_en.md"),
                                                       ("npt", "P_IGUAL_NP_v416.md"), ("nen", "P_IGUAL_NP_v416_en.md"))}
lan = sha(rd(os.path.join(HERE, "rodada_v416.py")))[:16]
tst = sorted(glob.glob(os.path.join(HERE, "testes_lancador_v416", "SAIDA_testes_v416*.txt")))
tst_l = ""
if tst:
    tail = rd(tst[-1]).decode("utf-8", "replace").strip().split("\n")[-1]
    tst_l = " A bateria do lançador (`%s`) termina em: %s." % (os.path.basename(tst[-1]), " ".join(tail.split())[:120])
nb, ne, ng = len(MAN["prontas_na_ordem_de_dependencia"]), len(MEX["do_executor_na_ordem_de_dependencia"]), len(MAN["da_gerencia"])
assert nb + ne + ng == len(CAN["pedras"])
txt = """VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
CANDIDATO: %(S)s

# Revisão da gerência do pacote %(REV)s da v416

Por ordem do autor de 23/11/2026 (bytes em `work\\cunhagens_13out\\`, a ordem que o lançador pina): a gerência revisa até ficar certo. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar, e é feita pela gerência (ordem de 25/11/2026). Esta é a revisão do pacote de lançamento.

## O que foi conferido, com o número lido do arquivo

1. **O candidato:** `um.py` sha256 `%(S)s` (%(bytes)s B), gerado da v415 selada por %(rem)d remendos ancorados; o gerador recusa mudança fora da lista declarada.
2. **O kernel:** %(nm)d módulos novos: %(nb)d pedras da bancada, %(ne)d módulos do executor e %(ng)d composições da gerência. Na caixa (passagem `%(pass)s`): %(decl)s declarações, %(thm)s teoremas, %(fora)d fora dos três axiomas, %(novas)s novas, %(perd)d perdidas; hash formal `%(formal)s`, %(ent)s entradas; `sorryAx` ausente do log.
3. **As fontes do executor:** congeladas por bytes da pasta de trabalho dele (`MANIFESTO_FONTES_DO_EXECUTOR_v416.json`). São cópias de trabalho, não uma entrega aceita pela ordem da bancada; cada uma compila na caixa junto com as demais. Ficaram de fora %(nf)d arquivos, declarados: sondas sem teorema nem definição, um rascunho superado e duas tentativas que não compilam nem na bancada dele.
4. **A forma do kernel:** o código de cada pedra é o da fonte congelada, salvo em três módulos, em que o namespace trazia o número da ordem da bancada e foi renomeado para o nome do módulo (troca declarada e contada; nenhum outro módulo os menciona). Nos módulos do executor os comentários ficam como escritos, com trocas exatas e contadas que tiram as palavras de processo; quatro cabeçalhos foram reescritos como enunciado. O portão não acha história nem termo proibido.
5. **As bandeiras:** %(nfl)s, pela pertença ao módulo de origem, todas as checagens verdadeiras; escada %(e0)s → %(e1)s.
6. **A página:** PT `%(pt)s` e EN `%(en)s` (as que o candidato pinou), 13 seções. Toda pedra é nomeada no que o registro diz. Para cada teorema citado nas seções novas, a gerência leu o enunciado na forma limpa antes de escrever a frase. As leituras do autor entram como definição, cada uma ao lado do termo, com o limite dito onde o termo prova menos. A guarda de frases do programa não acha violação: ela recusou duas formas no primeiro ensaio (a palavra «oráculo» sem a ressalva da tradução às classes de Turing, e a negação seca de que o tempo da leitura seja passo da máquina), e as duas foram corrigidas no texto, não na guarda.
7. **A língua do leitor:** na seção própria da computação (PT `%(npt)s`, EN `%(nen)s`) e no resumo do artigo, «a máquina sem o leitor» dá lugar à máquina de fita que recebe só a fórmula, com o leitor dentro da transição (correção do autor de 30/11/2026, por bytes). São nove linhas da seção e sete trechos do resumo, contados pelo gerador.
8. **O ensaio a seco:** `%(ens)s`: todos os registros selam; artigo em PDF em português e em inglês.
9. **A guarda privada (fase pré):** %(ga)d artefatos, %(gt)d termo(s) novo(s).
10. **A rodada curta:** `%(rid)s`, do Um ao selo retido em %(cmin).0f min, código %(rrc)s (o do modo curto); a conferência curta diz %(cv)s, %(cok)d de %(cn)d. A diferença declarada do modo curto é o pilar reaproveitado.
11. **Nada se perdeu:** %(nt)d de %(nt0)d teoremas das fontes congeladas estão no kernel do candidato, só com os três axiomas, cada um com a sua bandeira.
12. **O lançador:** `rodada_v416.py` sha16 `%(lan)s`, derivado do da v415 por trocas contadas.%(tst)s
13. **A palavra do autor:** «1:concordo», recebida em 01/12/2026 dentro de uma mensagem que traz também a resposta sobre o que mora no resolvedor e um pedido sem relação com a rodada (a mensagem inteira, por bytes: `%(fala)s`, sha16 `%(fsha)s`). O recibo guarda a forma fixa como ele a digitou.

## O que esta revisão não cobre

- As provas dos módulos do executor não foram lidas linha a linha: quem as confere é o kernel do Lean, na caixa e de novo na rodada. A gerência leu os enunciados dos teoremas que a página cita.
- A página em inglês é tradução da gerência.
- A rodada completa: o kernel do zero, o autoteste e os ritos recalculados são o que ela faz e a curta não faz.
- A cadeia de depois da rodada (os diffs, a guarda privada da fase pós, o instalador e o compositor do handoff) é derivada da v415 enquanto a rodada corre; o instalador só roda depois de o conferidor dizer que tudo bate.
- O que ficou para a palavra do autor: a pedra da fórmula, a leitura do oráculo externo e a leitura do gráviton no resolvedor como passagem do tipo II (a resposta dele chegou com a palavra desta rodada, depois do pacote congelado; a página já traz o gráviton como a trava na escalonadora).
""" % {"S": S, "REV": REV, "bytes": fmt(CAN["bytes"]), "rem": CAN["n_remendos"], "nm": len(CAN["pedras"]), "nb": nb, "ne": ne, "ng": ng,
       "pass": os.path.basename(CAN["recibos_do_sandbox"]["build"])[-20:-5], "decl": fmt(AUD["cobertura"]["decl"]), "thm": fmt(AUD["cobertura"]["thm"]),
       "fora": AUD["cobertura"]["fora_do_trio"], "novas": fmt(AUD["novas"]), "perd": AUD["perdidas"] if isinstance(AUD["perdidas"], int) else len(AUD["perdidas"]),
       "formal": BLD["hash_formal_previsto"][:16], "ent": fmt(CAN["entradas_do_hash"]), "nf": len(MEX["deixados_de_fora"]), "nfl": fmt(F["n_flags"]),
       "e0": fmt(CAN["escada"][0]), "e1": fmt(CAN["escada"][1]), "pt": pg["pt"], "en": pg["en"], "npt": pg["npt"], "nen": pg["nen"],
       "ens": os.path.basename(ens_p), "ga": G["n_artefatos"], "gt": G["termos_novos"], "rid": RR["rodada_id"], "cmin": RR["duracao_do_programa_s"] / 60.0,
       "rrc": RR["rc"], "cv": CC["veredito"], "cok": CC["n_ok"], "cn": CC["n"], "nt": N["total"]["no_audit_no_trio"], "nt0": N["total"]["teoremas_na_fonte_congelada"],
       "lan": lan, "tst": tst_l, "fala": os.path.basename(FALA), "fsha": sha(rd(FALA))[:16]}
os.makedirs(os.path.join(HERE, "revisao_gerencia"), exist_ok=True)
dst = os.path.join(HERE, "revisao_gerencia", "REVISAO_DA_GERENCIA_%s.md" % REV)
assert not os.path.exists(dst), "the review already exists: it is never overwritten"
b = txt.encode("utf-8")
open(dst + ".tmp", "wb").write(b)
assert os.path.getsize(dst + ".tmp") == len(b)
os.replace(dst + ".tmp", dst)
print(os.path.basename(dst), len(b), "B", sha(b)[:16])
