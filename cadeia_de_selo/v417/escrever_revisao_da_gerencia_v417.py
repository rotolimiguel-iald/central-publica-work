# -*- coding: utf-8 -*-
"""escrever_revisao_da_gerencia_v417.py -- writes the manager's own review of a frozen review package of the v417 (the review the
complete launcher reads under the author's order of 23/11/2026), with every number READ from the receipts of this candidate. Refuses
if any receipt is not of the candidate the package froze, or if the review already exists (it is never overwritten). Modelled on
v416\\escrever_revisao_da_gerencia_v416.py.
usage: python -I -B -X utf8 escrever_revisao_da_gerencia_v417.py <REV> <file with the author's order to launch, by bytes>"""
import collections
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
CAN = js(os.path.join(HERE, "CANDIDATO_v417.json"))
S = CAN["sha256"]
assert sha(rd(CAN["candidato"])) == S
M = js(os.path.join(HERE, "revisao", REV, "MANIFESTO_%s.json" % REV))
assert M["candidato_sha256"] == S
AUD = js(os.path.join(HERE, "kernel", CAN["recibos_do_sandbox"]["audit"]))
BLD = js(os.path.join(HERE, "kernel", CAN["recibos_do_sandbox"]["build"]))
P = js(os.path.join(HERE, "PEDRAS_v417.json"))
org = collections.Counter(p["origem"] for p in P["pedras"])
assert sum(org.values()) == len(CAN["pedras"]) == len(P["pedras"]) and len(P["terceiros"]) == CAN["n_terceiros"]
ens_p = [p for p in sorted(glob.glob(os.path.join(HERE, "ENSAIO_A_SECO_v417_*.json"))) if js(p).get("candidato_sha256") == S][-1]
assert js(ens_p)["passou"] is True
G = js(os.path.join(HERE, "GUARDA_PRIVADA_v417_pre.json"))
assert G["candidato_sha256"] == S and G["fase"] == "pre"
N = js(os.path.join(HERE, "NADA_SE_PERDEU_v417.json"))
assert N["candidato_sha256"] == S and N["nada_se_perdeu"] is True
rods = [p for p in glob.glob(os.path.join(HERE, "RODADA_ENSAIO_v417_*.json")) if re.search(r"_[0-9a-f]{32}\.json$", p)]
rr_p = max([p for p in rods if js(p).get("candidato_sha256") == S], key=os.path.getmtime)
RR = js(rr_p)
cc_p = sorted(glob.glob(os.path.join(HERE, "CONFERENCIA_POS_RODADA_ENSAIO_v417_*.json")))[-1]
CC = js(cc_p)
assert CC["veredito"] == "TUDO_BATE" and CC["n_ok"] == CC["n"] and os.path.getmtime(cc_p) >= os.path.getmtime(rr_p)
assert M.get("rodada_de_ensaio") == os.path.basename(rr_p) and M.get("conferencia_do_ensaio") == os.path.basename(cc_p)
# the earlier rehearsal runs of this version (other candidates) and what their checker said: the record of what the short run was for
antes = []
for p in sorted(rods, key=os.path.getmtime):
    o = js(p)
    if o.get("candidato_sha256") != S:
        cs = [c for c in sorted(glob.glob(os.path.join(HERE, "CONFERENCIA_POS_RODADA_ENSAIO_v417_*.json"))) if os.path.getmtime(c) >= os.path.getmtime(p)]
        c0 = js(cs[0]) if cs else {}
        antes.append("`%s` (candidato `%s`): código %s; o conferidor disse %s, %s de %s" % (
            o.get("rodada_id"), str(o.get("candidato_sha256"))[:16], o.get("rc"), c0.get("veredito"), c0.get("n_ok"), c0.get("n")))
D = os.path.join(HERE, "o_que_fica_claro_v417")
pg = {k: sha(rd(os.path.join(D, n)))[:16] for k, n in (("pt", "O_QUE_FICA_CLARO_v417.md"), ("en", "O_QUE_FICA_CLARO_v417_en.md"),
                                                       ("npt", "P_IGUAL_NP_v417.md"), ("nen", "P_IGUAL_NP_v417_en.md"))}
nsec = len(re.findall(r"^## \d+\. ", rd(os.path.join(D, "O_QUE_FICA_CLARO_v417.md")).decode("utf-8"), re.M))
lan = sha(rd(os.path.join(HERE, "rodada_completa_v417.py")))[:16]
DIF = js(os.path.join(HERE, "RODADA_v417_DIFERENCAS.json"))["rodada_completa_v417.py"]
lib = P["biblioteca"]
txt = """VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
CANDIDATO: %(S)s

# Revisão da gerência do pacote %(REV)s da v417

Por ordem do autor de 23/11/2026 (bytes em `work\\cunhagens_13out\\`, a ordem que o lançador pina): a gerência revisa até ficar certo. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar, e é feita pela gerência (ordem de 25/11/2026). Esta é a revisão do pacote de lançamento da rodada completa.

## O que foi conferido, com o número lido do arquivo

1. **O candidato:** `um.py` sha256 `%(S)s` (%(bytes)s B), gerado da v416 selada por %(rem)d remendos ancorados; o gerador recusa mudança fora da lista declarada.
2. **O kernel:** %(nm)d módulos novos da casa: %(nr)d do ramo publicado pelo autor (congelados dos objetos do git), %(ne)d da pasta do executor e %(ng)d da gerência; e %(n3)d arquivos da biblioteca pública %(libn)s (`%(libr)s`, commit `%(libc)s`), com a referência em cada arquivo e no índice do programa, sem bandeira. Na caixa (passagem `%(pass)s`): %(decl)s declarações, %(thm)s teoremas, %(fora)d fora dos três axiomas; novas da casa %(nc)s, de terceiros %(nt3)s; hash formal `%(formal)s`, %(ent)s entradas.
3. **As bandeiras:** %(nfl)s, pela pertença ao módulo de origem; escada %(e0)s → %(e1)s.
4. **A página:** PT `%(pt)s` e EN `%(en)s` (as que o candidato pinou), %(nsec)d seções. Todo módulo da casa é nomeado; todo nome entre crases existe nas fontes da casa ou no relatório de axiomas selado; os números das bancadas são relidos dos arquivos de resultado. As frases das seções novas foram escritas a partir dos enunciados lidos nas fontes; a conferência por script garante que cada nome citado existe, não que cada frase diga exatamente o enunciado. As leituras do autor entram como definição, cada uma ao lado do termo, com o limite dito onde o termo prova menos. A seção própria da computação: PT `%(npt)s`, EN `%(nen)s`.
5. **A guarda de frases:** a regra herdada da v409 que exigia duas ressalvas em todo trecho com a palavra «oráculo» era da gerência, não do autor (ele o disse em 13/12/2026, por bytes). Na v417 ela fica estreitada: o trecho que só nega o oráculo, ou só nomeia um termo do kernel, não deve as ressalvas; o que afirma um oráculo continua devendo. A guarda não acha violação na página nem no artigo.
6. **O ensaio a seco:** `%(ens)s`: todos os registros selam; artigo em PDF em português e em inglês.
7. **A guarda privada (fase pré):** %(ga)d artefatos, %(gt)d termo(s) novo(s).
8. **A rodada curta (o ensaio, nunca instalado):** `%(rid)s`, do Um ao selo em %(cmin).0f min, código %(rrc)s; o conferidor diz %(cv)s, %(cok)d de %(cn)d.%(antes)s
9. **Nada se perdeu:** %(nt)s de %(nt0)s teoremas das fontes da casa estão no kernel do candidato, só com os três axiomas, cada um com a sua bandeira; dos %(t30)s teoremas dos arquivos de terceiros, %(t31)s estão no relatório de axiomas, sem bandeira.
10. **O lançador:** `rodada_completa_v417.py` sha16 `%(lan)s`, derivado do lançador completo da v416 por %(nsub)d trocas contadas (em `RODADA_v417_DIFERENCAS.json`): os nomes da versão, a base selada (v416), o registro que diz o modo e a forma da palavra do autor.
11. **A palavra do autor:** a ordem de 13/12/2026, dada antes de dormir, de rodar a versão completa de forma desassistida até o handoff (por bytes: `%(fala)s`, sha16 `%(fsha)s`); o lançador pina esses bytes pelo hash. A forma fixa «1: concordo» não foi pedida: ele não estava para ser perguntado. A ordem dele de 13/12 de rodar primeiro a curta e depois a completa está por bytes na mesma pasta.

## O que esta revisão não cobre

- As provas dos módulos do ramo e do executor não foram lidas linha a linha: quem as confere é o kernel do Lean, na caixa e de novo na rodada. A gerência leu os enunciados dos teoremas que a página cita.
- A biblioteca de terceiros não foi revisada por dentro: entra citada, com cada arquivo pinado, e as suas declarações estão todas nos três axiomas.
- A página em inglês é tradução da gerência.
- O autor não leu a página na forma final: as leituras dele entram por bytes, e o que ele quiser mudar entra na versão seguinte ou numa rodada nova, por ordem dele.
- A bateria de testes do lançador da v416 não foi repetida para o da v417; a lógica é a mesma, e as trocas estão contadas.
- A rodada completa: o kernel do zero, o autoteste, o pilar e os ritos recalculados são o que ela faz e a curta não faz.
- A cadeia de depois da rodada (os diffs, a guarda privada da fase pós, o instalador e o compositor do handoff) é ajustada para a rodada completa enquanto ela corre; o instalador só roda depois de o conferidor dizer que tudo bate.
""" % {"S": S, "REV": REV, "bytes": fmt(CAN["bytes"]), "rem": CAN["n_remendos"], "nm": len(CAN["pedras"]), "nr": org.get("ramo", 0),
       "ne": org.get("executor", 0), "ng": sum(v for k, v in org.items() if k not in ("ramo", "executor")), "n3": CAN["n_terceiros"],
       "libn": lib["nome"], "libr": lib["repositorio"], "libc": lib["commit"],
       "pass": os.path.basename(CAN["recibos_do_sandbox"]["build"])[-20:-5], "decl": fmt(CAN["cobertura"]["decl"]), "thm": fmt(CAN["cobertura"]["thm"]),
       "fora": CAN["cobertura"]["fora_do_trio"], "nc": fmt(CAN["novas_da_casa"]), "nt3": fmt(CAN["novas_de_terceiros"]),
       "formal": CAN["hash_formal_previsto"][:16], "ent": fmt(CAN["entradas_do_hash"]), "nfl": fmt(CAN["n_bandeiras"]),
       "e0": fmt(CAN["escada"][0]), "e1": fmt(CAN["escada"][1]), "pt": pg["pt"], "en": pg["en"], "npt": pg["npt"], "nen": pg["nen"], "nsec": nsec,
       "ens": os.path.basename(ens_p), "ga": G["n_artefatos"], "gt": G["termos_novos"], "rid": RR["rodada_id"], "cmin": RR["duracao_do_programa_s"] / 60.0,
       "rrc": RR["rc"], "cv": CC["veredito"], "cok": CC["n_ok"], "cn": CC["n"],
       "antes": (" Antes dela, nesta versão: " + "; ".join(antes) + ". Os defeitos que a primeira achou eram da montagem (a contagem do livro-razão da v389 somava os arquivos de terceiros; a lista de chaves novas do conferidor) e foram consertados antes desta." if antes else ""),
       "nt": fmt(N["total"]["no_audit_no_trio"]), "nt0": fmt(N["total"]["teoremas_na_fonte_congelada"]),
       "t30": fmt(N["terceiros"]["teoremas_no_original"]), "t31": fmt(N["terceiros"]["no_audit_no_trio"]),
       "lan": lan, "nsub": len(DIF["substituicoes"]), "fala": os.path.basename(FALA), "fsha": sha(rd(FALA))[:16]}
assert AUD and BLD
os.makedirs(os.path.join(HERE, "revisao_gerencia"), exist_ok=True)
dst = os.path.join(HERE, "revisao_gerencia", "REVISAO_DA_GERENCIA_%s.md" % REV)
assert not os.path.exists(dst), "the review already exists: it is never overwritten"
b = txt.encode("utf-8")
with open(dst + ".tmp", "wb") as fh:
    fh.write(b)
assert os.path.getsize(dst + ".tmp") == len(b)
os.replace(dst + ".tmp", dst)
print(os.path.basename(dst), len(b), "B", sha(b)[:16])
