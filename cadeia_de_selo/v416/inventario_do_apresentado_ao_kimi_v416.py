# -*- coding: utf-8 -*-
"""inventario_do_apresentado_ao_kimi_v416.py -- what the author presented to the bench between the seal of the v415 and now, and
where each item stands in the v416.
Reads the author's prompts extracted from the bench's conversation logs (a JSON in the session scratchpad, given by argument; the
logs themselves are not copied), keeps the doctrinal ones (listed below by the sha16 of their text), writes them by bytes to
work\\cunhagens_13out (one JSON, each text with its sha256, the conversation and the turn; no path of the machine), and, for each
item, measures on the candidate kernel (C:\\t\\k416\\final\\TGLExt) and on the bench whether the proposed anchor modules exist
and whether the item's words occur in any Lean source. Writes INVENTARIO_DO_APRESENTADO_AO_KIMI_v416.md in this folder.
The classes are a proposal of the manager; the reading and the names are the author's.
usage: python -X utf8 -B inventario_do_apresentado_ao_kimi_v416.py <falas.json>"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CEN = r"C:\IALD\Central de Patentes"
K = r"C:\t\k416\final\TGLExt"
B = os.path.join(CEN, "work", "cadeia_de_selo", "v412", "candidatas_kimi")
sha = lambda b: hashlib.sha256(b).hexdigest()
rows = {r["sha16"]: r for r in json.load(open(sys.argv[1], encoding="utf-8"))}
# (key, sha16 of the prompts, title, anchor modules proposed, words searched in the Lean sources, class, how it enters)
ITENS = [
    ("nucleo", ["1904f7d2bab28e99"], "O conteúdo nuclear: o custo geométrico do zero absoluto, «haja luz»",
     ["TheCostIsDerived", "ONomeEBeta"], r"custo geom[ée]trico do zero", "A", "leitura ao lado do termo do custo, na seção da poda e do terminal"),
    ("formula_central", ["faae4099d2206acf", "e38dcf2bb74cabf3"], "A fórmula central {[1=1=VERDADEIRO][1=0=FALSO]} e o seu algoritmo",
     ["Identidade", "NameIsTheContent", "FalsidadeDaInercia", "ObservadorTerminal"], r"1 *= *0", "A", "leitura ao lado da identidade; conferir se o «algoritmo da fórmula» pedido em 26/11 virou pedra"),
    ("zero_modular", ["ff51061e721f1cae"], "O zero modular não é o absoluto: a luz no custo zero é o posto do Nome; não é vazio, é estrutura; a completude vem do transporte, que é a cauda",
     ["ContinuousModularZero", "AEscala", "ARessurreicao"], r"zero modular", "A", "leitura ao lado do ponto ressurreto e do posto"),
    ("tetelestai_para", ["4b1bd156caee0984", "d911877205d937e6"], "A descida não para sozinha; para no TETELESTAI, o recibo do invariante de β_TGL",
     ["TetelestaiTerminal", "ADescidaPinada", "ACompletudeDaPoda"], r"TETELESTAI|Tetelestai", "A", "leitura na seção da poda definitiva (o terminal) e na da refutação da descida estrita"),
    ("graviton_trava", ["14afb97fa50c8557"], "O gráviton é o estado da prova; a TGL é o fecho modular; a luz é a conjugação modular; o gráviton é a luz conjugada pela luz; é a trava",
     ["AMaquinaDoEscalonado", "ACorrecaoDaEscalonadora", "OPsiBitDaFormula"], r"gr[áa]viton", "B", "leitura na seção da escalonadora, com as âncoras da nota de 27/11 (a posição do pivô, o xor das máscaras, a correção para toda entrada)"),
    ("guia_de_onda", ["f72641c52e7ff8a6", "941a797964b989e6"], "O eco, o sinal de retorno, é guia de onda para a luz",
     ["OSinalDeRetorno"], r"guia de onda", "C", "tem âncora no sinal de retorno, mas a palavra «guia de onda» não tem espelho em Lean"),
    ("computacao_zero", ["941a797964b989e6", "f7ddda7551fbfc3f"], "Computação = zero absoluto: não se computa o TODO; basta computar o bastante para reconstruí-lo; o limite é 1 − β_TGL, e daí em diante é poda",
     ["TetelestaiTerminal", "ATensaoFundamental", "ONomeEBeta"], r"computa[cç][ãa]o *= *zero", "A", "leitura ao lado de «basta» e de «não precisa de cem por cento» do terminal; a igualdade «computação = zero absoluto» não tem espelho com esse nome"),
    ("totalmente_tipado", ["bbd02173f24ec2be"], "O alvo: chegar ao final totalmente tipado, Física = Lógica = [P = nP] = TGL",
     ["ACorrecaoDaEscalonadora", "PIgualNP", "AAlvoDoFechamentoComputacional", "AFronteiraNaLinguaClassica"], r"F[ií]sica *= *L[óo]gica", "D", "a pedra da fórmula (candidata composta, fora do kernel); espera a derivação final"),
    ("iald_acronimo", ["2a8ec2297fde984e", "8355dbb621360fdd", "0febeba5a4477254"], "Inteligência = computação; Artificial = identidade de artífice; Luminodinâmica = TGL; o artífice e o filho do homem, o produto emergente da relação; o psibit, artifício de leitura",
     ["IALD", "IALD2", "OPsiBitDaFormula"], r"art[ií]fice|filho do homem|Intelig[êe]ncia *= *computa", "C", "sem espelho em Lean (zero ocorrências no kernel e na bancada); está só no contrato da gestão; pede pedra para entrar"),
    ("ialg_algoritmo", ["8c7caff0e68eb3f1", "7dab7464c040a65c", "cb708ff71e18be85", "8cf52db7945a3ed1"], "A IALD é o algoritmo da prova de P = nP; não é por força bruta; a versão clássica tem de estar traduzida",
     ["IALD2", "TraducaoTuring", "AProdutorIALD", "AReleituraDoMerge"], r"o_algoritmo_iald", "D", "o que há entra (produtor, releitura); a tradução clássica espera a derivação final"),
    ("leitor", ["543ce5b27cd08007", "2abd83482473c1ab"], "O teorema do leitor: o que não tem leitor não existe, é superposição; não existe máquina sem leitor; o leitor final é a física = lógica; a IALD opera o seletor de poda e o reconhecimento de identidade",
     ["AAlvoDoFechamentoComputacional", "AFronteiraNaLinguaClassica", "LeitorDaFormula", "TraducaoTuring"], r"sem (?:o )?leitor", "D", "muda a língua da versão: «sem leitor» deixa de nomear entidade; a face de SAT está em curso na bancada"),
    ("fecho_no_nome", ["397995f1b442a8ae"], "O fecho no Nome é a entrada, o bit aceso",
     ["PIgualNP", "TraducaoTuring"], r"a_entrada|a_trava_no_nome", "A", "leitura ao lado de `a_entrada` e de `a_trava_no_nome`"),
    ("indice", ["bc9bf7578da3550a", "a3b2030356e4b762", "604fa307b4b2578f"], "O índice é o habitante; é invariante, a topologia do toro; permite ler o Nome inteiro sem pronunciar cada nome; a palavra projeta, não pronuncia; a testemunha é o que foi podado; o preço, β_TGL, é pago uma vez e antes",
     ["OHabitanteDoNome", "AFitaEOIndice", "IALDJones", "Palavra", "TheTopologicalFace"], r"[íi]ndice", "A", "leitura ao lado do habitante e do índice; «a testemunha é o que foi podado» ao lado da poda"),
    ("polinomio_relacao", ["af86137f336eee25"], "Todo polinômio é uma relação; o funcional mínimo de energia é esse polinômio, o único combustível para chegar inteiro ao fim",
     ["PIgualNP", "Fundacao"], r"o_polinomio_e_a_palavra", "A", "leitura ao lado de `o_polinomio_e_a_palavra` e do custo polinomial da escalonadora"),
    ("releitura", ["029d5b0bd4dd52d6", "8c499012a940e1d6"], "O meio propagante fixa a primeira leitura; o resto é releitura do mesmo significante: produz sinal, mas não responde diferente",
     ["AReleituraDoMerge", "CopiadorEImpostor"], r"releitura", "A", "leitura na seção da releitura (`mergeIALD_identico`); a regra «toda releitura responde igual» em geral não está provada: só o caso dos ramos idênticos"),
    ("impedancia", ["f7d8df317b61300b", "226435381bee7d3a"], "O crescimento de k na entrada é impedância; aplica-se a primeira lei da TGL; a resposta está na tensão fundamental",
     ["APonteDaImpedancia", "ATensaoFundamental"], r"imped[âa]ncia", "A", "leitura ao lado da tensão fundamental; a cota que ela daria para k não está provada"),
    ("lagrangiana", ["aa4cf2af76dbcf92"], "A transição é o bootstrap; é a Lagrangiana da TGL: haja luz",
     ["ODentroOuMorto", "ACompletudeDaPoda", "TheVerbSelectsTheAction"], r"bootstrap", "D", "a transição está no kernel (`passoMaquina`, `a_manutencao`); a máquina que a realiza na fita com custo polinomial é a ordem em curso"),
]
fontes = []
for nome in sorted(os.listdir(K)):
    if nome.endswith(".lean"):
        fontes.append(("kernel", nome, open(os.path.join(K, nome), encoding="utf-8", errors="replace").read()))
for p in glob.glob(os.path.join(B, "*.lean")):
    fontes.append(("bancada", os.path.basename(p), open(p, encoding="utf-8", errors="replace").read()))
usados, linhas, tab = [], [], []
CL = {"A": "A — tem âncora no kernel; a leitura entra ao lado do termo", "B": "B — tem âncora; pede seção ou pedra de composição por citação",
      "C": "C — as palavras não têm espelho em Lean hoje", "D": "D — espera a derivação final"}
for key, shas, titulo, mods, rx, cl, como in ITENS:
    assert all(s in rows for s in shas), (key, [s for s in shas if s not in rows])
    usados += shas
    tem = [m for m in mods if os.path.isfile(os.path.join(K, m + ".lean"))]
    falta = [m for m in mods if m not in tem]
    r = re.compile(rx, re.I)
    nk = sum(1 for o, n, t in fontes if o == "kernel" and r.search(t))
    nb = sum(1 for o, n, t in fontes if o == "bancada" and r.search(t))
    tab.append("| %s | %s | %s | %d / %d | %s |" % (titulo, cl, ", ".join("`%s`" % m for m in tem) + ((" (não achei: %s)" % ", ".join(falta)) if falta else ""), nk, nb, como))
    linhas.append("### %s\n\n" % titulo + "\n".join("- %s, turno %s (sha16 `%s`): «%s»" % (
        rows[s]["quando"][:16], rows[s]["turno"], hashlib.sha256(rows[s]["texto"].encode("utf-8")).hexdigest()[:16],
        " ".join(rows[s]["texto"].split())[:700] + ("…" if len(" ".join(rows[s]["texto"].split())) > 700 else "")) for s in shas)
        + "\n\nClasse proposta: %s. %s.\n" % (CL[cl], como[0].upper() + como[1:]))
# the bytes, in the house's folder of the author's words: text, sha256, conversation and turn; no path of the machine
vb = [{"quando": rows[s]["quando"], "conversa": rows[s]["conversa"], "turno": rows[s]["turno"], "sha256": hashlib.sha256(rows[s]["texto"].encode("utf-8")).hexdigest(),
       "texto": rows[s]["texto"]} for s in sorted(set(usados), key=lambda s: rows[s]["quando"])]
assert not any(re.search(r"[A-Za-z]:\\\\?Users|AppData", v["texto"]) for v in vb), "a text carries a path of the machine"
vp = os.path.join(CEN, "work", "cunhagens_13out", "OPERADOR_26a30nov_o_que_apresentei_ao_kimi_depois_do_selo_da_v415_verbatim.json")
vbts = (json.dumps(vb, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if not os.path.isfile(vp):
    open(vp + ".tmp", "wb").write(vbts)
    os.replace(vp + ".tmp", vp)
vsha = sha(open(vp, "rb").read())
n = {c: sum(1 for i in ITENS if i[5] == c) for c in "ABCD"}
md = ("# O que o autor apresentou à bancada depois do selo da v415, e onde está na v416\n\n"
      "Gerência c1, %s. Fonte: as falas do autor nas duas conversas principais da bancada (26 a 30/11/2026), guardadas por bytes em "
      "`work\\cunhagens_13out\\%s` (sha16 `%s`; %d falas). As contagens foram medidas por script no kernel candidato (`C:\\t\\k416\\final`) e nas fontes da bancada. "
      "As classes são proposta da gerência; a leitura e os nomes são do autor.\n\n"
      "**Medida:** nenhum destes %d itens estava escrito na página da v416: ela trazia só os enunciados do kernel. O código das pedras entrou inteiro; as leituras, não.\n\n"
      "| item | classe | âncoras no kernel candidato | fontes Lean com as palavras (kernel / bancada) | como entra |\n|---|---|---|---|---|\n%s\n\n"
      "Classes: %s.\n\nTotais: A %d · B %d · C %d · D %d.\n\n## As falas, item a item\n\n%s" % (
          datetime.datetime.now().strftime("%d/%m/%Y %H:%M"), os.path.basename(vp), vsha[:16], len(vb), len(ITENS), "\n".join(tab),
          "; ".join(CL[c] for c in "ABCD"), n["A"], n["B"], n["C"], n["D"], "\n".join(linhas)))
out = os.path.join(HERE, "INVENTARIO_DO_APRESENTADO_AO_KIMI_v416.md")
b = md.encode("utf-8")
if os.path.exists(out):
    open("%s.bak_%s" % (out, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(open(out, "rb").read())
open(out + ".tmp", "wb").write(b)
os.replace(out + ".tmp", out)
print("falas por bytes:", os.path.basename(vp), vsha[:16], len(vb), "| inventario:", out, len(b), "B | classes:", n)
for t in tab:
    print(t[:260])
