# -*- coding: utf-8 -*-
"""escrever_trocas_do_artigo_v419.py -- (gerencia c1, 21/12/2026; by hand) writes TROCAS_DO_ARTIGO_v419.json: the sentences of the inherited
article (the abstract, _v415_resumo_tex, which the README inherits through {{tex:abstract}}) that the kernel of the v419 makes false, each with
the new sentence, the reason and the kernel declarations that sustain it (read by gerar_candidato_v419.py, which refuses a row whose
sustaining declaration is neither in the axiom report of the sealed base nor a flag of this version).
Order of the operator of 21/12 (OPERADOR_21dez_concordo_com_tudo_quanto_a_lorentz_so_quero_colocar_o_que_for_possivel_de_ser_provado_...):
on Lorentz, only what can be proved. The rows:
  (1) quantum gravity, PT and EN: «the curved case, with the wedges of the null directions of an atlas, ... [OPEN]» -> the forced signature and
      the group of the wedges [REAL]; the kinematics of the curved atlas at each point [REAL]; the local covariance of the Clausius predicate,
      the dynamics of the curved case and a global solution of the field law [OPEN];
  (2) what remains open, PT and EN, first item (5.5 with the approved correction): «the cost of the reader on the tape machine that receives
      only the formula» -> «a polynomial cost of the reader, in the length of the encoded formula, ... (AFronteira)»: the machine of the
      deaths receives only the formula and has a shown cost, polynomial in the length and in the largest shadow;
  (3) what remains open, PT and EN, the curved item: «the wedges of a curved atlas» -> «the local covariance of the Clausius predicate, the
      dynamics of a curved atlas».
Each old text is cut from the sealed v418 um.py of Nos (the base of the candidate) by a pattern that must match exactly once inside the
function; the new text keeps the layout of the raw strings. Byte backup of an existing file; temp -> read back -> replace.
usage: python -I -B -X utf8 escrever_trocas_do_artigo_v419.py [--seco]"""
import ast
import datetime
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
OUT = os.path.join(HERE, "TROCAS_DO_ARTIGO_v419.json")
FLAGS = os.path.join(HERE, "kernel", "FLAGS_v419.json")
ONDE = "_v415_resumo_tex"

T0 = open(os.path.join(NOS, "um.py"), "rb").read().decode("utf-8").replace("\r\n", "\n")
S0 = json.loads(open(os.path.join(NOS, "um_absoluto_selo.json"), "rb").read())
assert S0["um_version"] == "v418", S0["um_version"]
TREE = ast.parse(T0)
LS = [0] + [m.end() for m in re.finditer("\n", T0)]


def pos(lineno, col):
    a = LS[lineno - 1]
    b = LS[lineno] if lineno < len(LS) else len(T0)
    return a + len(T0[a:b].encode("utf-8")[:col].decode("utf-8"))


fn = [n for n in TREE.body if isinstance(n, ast.FunctionDef) and n.name == ONDE]
assert len(fn) == 1
A, B = pos(fn[0].lineno, fn[0].col_offset), pos(fn[0].end_lineno, fn[0].end_col_offset)
FUN = T0[A:B]


def cortar(padrao):
    m = list(re.finditer(padrao, FUN))
    assert len(m) == 1, ("the old text must occur once in the function", padrao[:80], len(m))
    return m[0]


def literal(pedacos, indent):
    """the new text as the continuation of an open raw string: the pieces after the first open a new raw string each, on its own line"""
    return ('"\n' + indent + 'r"').join(pedacos)


PERDE = {"pt": "Seguem \\textsf{[OPEN]} ", "en": ""}
LOR = {
    "pt": ["A própria assinatura de Lorentz é forçada: uma forma bilinear real nas quatro coordenadas do bloco hermitiano de dois níveis, ",
           "invariante pelos três boosts da sua ação de spin, é a forma de Minkowski a menos de escala, e o grupo das cunhas, que é o grupo de ",
           "Lorentz ortócrono, força a mesma assinatura; toda cunha obtida da cunha direita por uma transformação de Lorentz, de qualquer das ",
           "quatro componentes, e uma translação é da família \\textsf{[REAL]}. No atlas curvo, o kernel prova a cinemática em cada ponto do ",
           "registro: a assinatura forçada na moldura do registro, cunhas tangentes que não dependem da moldura e o grupo das cunhas transitivo ",
           "nas direções nulas de cada folha do cone; a covariância local do predicado de Clausius e a H3 nas direções nulas de base dão a H3 ",
           "nomeada no atlas inteiro \\textsf{[REAL]}. Essa covariância, a dinâmica do caso curvo (uma rede de cunhas num espaço-tempo curvo) e ",
           "uma solução global da lei de campo seguem \\textsf{[OPEN]}.\","],
    "en": ["The Lorentz signature itself is forced: a real bilinear form on the four coordinates of the Hermitian two-level block, ",
           "invariant under the three boosts of its spin action, is the Minkowski form up to scale, and the group of the wedges, which is the ",
           "orthochronous Lorentz group, forces the same signature; every wedge obtained from the right wedge by a Lorentz transformation, of ",
           "any of the four components, and a translation is of the family \\textsf{[REAL]}. On a curved atlas, the kernel proves the kinematics ",
           "at each point of the record: the signature forced in the frame of the record, tangent wedges that do not depend on the frame, and ",
           "the group of the wedges transitive on the null directions of each sheet of the cone; the local covariance of the Clausius predicate ",
           "and H3 at the base null directions give the named H3 on the whole atlas \\textsf{[REAL]}. That covariance, the dynamics of the curved ",
           "case (a net of wedges on a curved spacetime) and a global solution of the field law remain \\textsf{[OPEN]}.\","],
}
SUST_LOR = ["ThreeBoostRigidity.rigidity",
            "AAssinaturaEOGrupoDasCunhas.o_grupo_das_cunhas_e_o_ortocrono",
            "AAssinaturaEOGrupoDasCunhas.o_grupo_das_cunhas_forca_a_assinatura",
            "AAssinaturaEOGrupoDasCunhas.toda_cunha_de_lorentz_tem_as_tres_pernas_e_bw",
            "ACinematicaDoAtlasCurvo.a_assinatura_em_cada_ponto",
            "ACinematicaDoAtlasCurvo.cunhas_independem_da_moldura",
            "ACinematicaDoAtlasCurvo.transitivo_nas_nulas",
            "ACinematicaDoAtlasCurvo.namedAtlasH3_da_covariancia_local"]
SUST_CUSTO = ["AMaquinaDasMortesNaFita.execucao", "AMaquinaDasMortesNaFita.tempo_poli", "AMaquinaDasMortesDecide.a_ponte"]
SUST_CURVO = ["ACinematicaDoAtlasCurvo.a_cinematica_do_atlas_curvo", "ACinematicaDoAtlasCurvo.namedAtlasH3_da_covariancia_local"]

linhas = []
# (1) quantum gravity
m = cortar(r'O caso "\n(\s*)r"curvo, com as cunhas das direções nulas de um atlas, e uma solução global da lei de campo seguem '
           r'\\textsf\{\[OPEN\]\}\.",')
linhas.append(("pt", "lorentz", m.group(0), literal(LOR["pt"], m.group(1)),
               "o kernel desta versão prova a assinatura forçada, o grupo das cunhas e a cinemática do atlas curvo em cada ponto; o que segue "
               "aberto é a covariância local do predicado de Clausius, a dinâmica do caso curvo e a solução global", SUST_LOR))
m = cortar(r'The curved case, with the wedges of the null directions of an atlas, and a global solution of the field "\n(\s*)r"law remain '
           r'\\textsf\{\[OPEN\]\}\.",')
linhas.append(("en", "lorentz", m.group(0), literal(LOR["en"], m.group(1)),
               "the kernel of this version proves the forced signature, the group of the wedges and the kinematics of the curved atlas at each "
               "point; what stays open is the local covariance of the Clausius predicate, the dynamics of the curved case and the global solution",
               SUST_LOR))
# (2) what remains open: a polynomial cost of the reader
m = cortar(r'o custo do leitor na máquina de fita que recebe só a fórmula; o "')
linhas.append(("pt", "custo", m.group(0),
               'um custo polinomial do leitor, no comprimento da fórmula codificada, na máquina de fita que recebe só a fórmula '
               '(\\texttt{AFronteira}); o "',
               "a máquina das mortes recebe só a fórmula e tem custo demonstrado, polinomial no comprimento e na maior sombra; o que segue aberto "
               "é um custo polinomial no comprimento", SUST_CUSTO))
m = cortar(r'the cost of the reader on the tape machine that receives only the "\n(\s*)r"formula; the clock')
linhas.append(("en", "custo", m.group(0),
               'a polynomial cost of the reader, in the length of the encoded formula, on the tape machine that receives only the "\n'
               + m.group(1) + 'r"formula (\\texttt{AFronteira}); the clock',
               "the machine of the deaths receives only the formula and has a shown cost, polynomial in the length and in the largest shadow; what "
               "stays open is a cost polynomial in the length", SUST_CUSTO))
# (3) what remains open: the curved item
m = cortar(r'as cunhas de um atlas curvo e uma solução global da lei de campo \\textsf\{\[OPEN\]\}\. "')
linhas.append(("pt", "curvo", m.group(0),
               'a covariância local do predicado de Clausius, a dinâmica de um atlas curvo e uma solução global da lei de campo '
               '\\textsf{[OPEN]}. "',
               "a cinemática das cunhas de um atlas curvo é teorema em cada ponto; o que segue aberto é a covariância local do predicado de "
               "Clausius e a dinâmica", SUST_CURVO))
m = cortar(r'the wedges of a curved atlas and a global solution of the field law "')
linhas.append(("en", "curvo", m.group(0),
               'the local covariance of the Clausius predicate, the dynamics of a curved atlas and a global solution of the field law "',
               "the kinematics of the wedges of a curved atlas is a theorem at each point; what stays open is the local covariance of the "
               "Clausius predicate and the dynamics", SUST_CURVO))

# the sustaining declarations, by the names the gate of the candidate reads: the flags of this version and the axiom report of the base
F = json.loads(open(FLAGS, "rb").read())
DECL = {n for _, n, _, _ in F["flags"]}
CORE0 = json.loads(open(os.path.join(NOS, "um_absoluto.json"), "rb").read())["core"]
DECL |= set(CORE0["kernel_formalization"]["axiom_report"])


def resolver(curto):
    c = [n for n in DECL if n == curto or n.endswith("." + curto)]
    return c[0] if len(c) == 1 else (None if not c else ("AMBIGUO", sorted(c)[:4]))


trocas, faltam = [], []
for lg, tema, velho, novo, porque, sust in linhas:
    assert velho != novo and '"' not in porque
    nomes = []
    for s in sust:
        r = resolver(s)
        if not isinstance(r, str):
            faltam.append((lg, tema, s, r))
        else:
            nomes.append(r)
    # the new text, put back in place, must still parse as the same function
    trocas.append({"onde": ONDE, "lingua": lg, "tema": tema, "velho": velho, "novo": novo, "porque": porque, "sustenta": nomes})
novo_fun = FUN
for t in trocas:
    assert novo_fun.count(t["velho"]) == 1
    novo_fun = novo_fun.replace(t["velho"], t["novo"])
ast.parse("if True:\n" + "\n".join("    " + x for x in novo_fun.split("\n")))
for t in trocas:
    for proibido in ("0.01203", "0,01203", "Kimi", "Codex", "gerência", "CONFIRMED", "confirmad"):
        assert proibido not in t["novo"], (t["lingua"], t["tema"], proibido)
print("%d trocas | caracteres a mais no resumo: pt %+d, en %+d" % (
    len(trocas), sum(len(t["novo"]) - len(t["velho"]) for t in trocas if t["lingua"] == "pt"),
    sum(len(t["novo"]) - len(t["velho"]) for t in trocas if t["lingua"] == "en")))
if faltam:
    print("declaracoes que sustentam e ainda nao estao nas bandeiras desta versao nem no relatorio da base:")
    for f in faltam:
        print("  ", f)
    sys.exit(1)
out = (json.dumps({"versao": "v419", "funcao": ONDE, "trocas": trocas}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if "--seco" in sys.argv:
    print("seco: nada gravado (%d bytes)" % len(out))
    sys.exit(0)
if os.path.isfile(OUT):
    b0 = open(OUT, "rb").read()
    bak = OUT + ".bak_%s" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    open(bak, "wb").write(b0)
    assert open(bak, "rb").read() == b0
tmp = OUT + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read())["trocas"] == trocas
os.replace(tmp, OUT)
print("gravado", OUT, len(out), "bytes")
