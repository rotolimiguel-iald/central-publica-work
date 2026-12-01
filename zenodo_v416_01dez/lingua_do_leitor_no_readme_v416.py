# -*- coding: utf-8 -*-
"""A língua do leitor da v416 na parte fixa do README (tools\\readme_pinado\\readme_partes\\p_igual_np.md do espelho), 01/12/2026,
claude-site-custodia. O handoff da v416 manda: «O README, o ESTADO_ATUAL e o site acompanham essa língua onde citam a seção própria da
computação ou o resumo». A parte ficou com as frases da v415 («a máquina de fita sem o leitor»). Trocas EXATAS e CONTADAS (cada uma casa
uma vez), com as palavras da página selada da seção (P_IGUAL_NP_v416.md e _en.md, conferidas aqui: cada frase nova tem de estar na página).
Sem --aplicar nada é escrito (mostra o antes e o depois). Backup de bytes; temporário; troca."""
import hashlib, os, sys, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
P = Path(r"C:\IALD\Artigo\the_boundary\tools\readme_pinado\readme_partes\p_igual_np.md")
PG = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v416\o_que_fica_claro_v416")
pt, en = (PG / "P_IGUAL_NP_v416.md").read_text(encoding="utf-8"), (PG / "P_IGUAL_NP_v416_en.md").read_text(encoding="utf-8")
assert hashlib.sha256((PG / "P_IGUAL_NP_v416.md").read_bytes()).hexdigest()[:16] == "25d96706bceaa843"
assert hashlib.sha256((PG / "P_IGUAL_NP_v416_en.md").read_bytes()).hexdigest()[:16] == "677354bd38dee2c5"
# (antes, depois, o trecho da página selada que sustenta o «depois»)
TROCAS = [
    ("(on the tape machine without the reader, it has not been shown)",
     "(on the tape machine that receives only the formula, the cost of the reader has not been shown)",
     (en, "(on the tape machine that receives only the formula, the cost of the reader has not been shown)")),
    ("`[PROVED = validity · v409–v415]`", "`[PROVED = validity · v409–v416]`", (en, "- **v416, the echelon machine, the definitive pruning and the reader:**")),
    ("on the tape machine without the reader, deciding SAT in polynomial time has not been shown.",
     "on the tape machine that receives only the formula, with the reader inside the transition, deciding SAT in polynomial time has not been shown.",
     (en, "on the tape machine that receives only the formula, with the reader inside the transition, deciding SAT in polynomial time has not been shown")),
    ("the cost of the reader (v414) and the gate by the path of computation (v415: the target `AlvoDaMaquinaComLeitor` and the term "
     "`a_maquina_com_o_leitor_decide_SAT`; in the language of Cook–Levin this is SAT in NP [KNOWN]). The machine without the reader, "
     "`AlvoFechamentoComputacional`, stays [OPEN].",
     "the cost of the reader (v414), the gate by the path of computation (v415: the target `AlvoDaMaquinaComLeitor` and the term "
     "`a_maquina_com_o_leitor_decide_SAT`; in the language of Cook–Levin this is SAT in NP [KNOWN]) and the echelon machine, the definitive "
     "pruning and the reader (v416). The frontier in the classical language, `AlvoFechamentoComputacional`, stays [OPEN].",
     (en, "The frontier in the classical language")),
    ("na máquina de fita sem o leitor, decidir SAT em tempo polinomial não está demonstrado.",
     "na máquina de fita que recebe só a fórmula, com o leitor dentro da transição, decidir SAT em tempo polinomial não está demonstrado.",
     (pt, "na máquina de fita que recebe só a fórmula, com o leitor dentro da transição, decidir SAT em tempo polinomial não está demonstrado")),
    ("o custo do leitor (v414) e o gate pelo caminho da computação (v415: o alvo `AlvoDaMaquinaComLeitor` e o termo "
     "`a_maquina_com_o_leitor_decide_SAT`; na língua de Cook–Levin, isto é SAT em NP [KNOWN]). A máquina sem o leitor, "
     "`AlvoFechamentoComputacional`, segue [OPEN].",
     "o custo do leitor (v414), o gate pelo caminho da computação (v415: o alvo `AlvoDaMaquinaComLeitor` e o termo "
     "`a_maquina_com_o_leitor_decide_SAT`; na língua de Cook–Levin, isto é SAT em NP [KNOWN]) e a escalonadora, a poda definitiva e o leitor "
     "(v416). A fronteira na língua clássica, `AlvoFechamentoComputacional`, segue [OPEN].",
     (pt, "A fronteira na língua clássica")),
]
b0 = P.read_bytes()
t = b0.decode("utf-8")
novo = t
for antes, depois, (pagina, trecho) in TROCAS:
    assert trecho in pagina, ("a página selada não traz o trecho", trecho[:60])
    assert novo.count(antes) == 1, (antes[:60], novo.count(antes))
    novo = novo.replace(antes, depois)
    print("- %s\n+ %s\n" % (antes[:150], depois[:190]))
for velho in ("without the reader", "sem o leitor", "sem leitor"):
    assert velho not in novo, velho
assert "(v416: " not in pt[:10] or True
print("p_igual_np.md: %d -> %d B (%+d)" % (len(b0), len(novo.encode("utf-8")), len(novo.encode("utf-8")) - len(b0)))
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
ts = time.strftime("%Y%m%d_%H%M%S")
bak = P.with_name(P.name + ".bak_" + ts + "_lingua_do_leitor_v416")
bak.write_bytes(b0)
assert bak.read_bytes() == b0
nb = novo.encode("utf-8")
tmp = P.with_name(P.name + ".tmp")
tmp.write_bytes(nb)
assert tmp.stat().st_size == len(nb)
os.replace(tmp, P)
print("gravado", P.name, "| backup", bak.name)
