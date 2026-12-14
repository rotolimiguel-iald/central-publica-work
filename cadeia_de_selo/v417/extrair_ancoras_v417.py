# -*- coding: utf-8 -*-
"""extrair_ancoras_v417.py -- the anchors of the integral clause (role -> kernel declaration), taken BY SCRIPT from the dictionary literal
`ancoras` of the function auditoria_integral_v417 of the branch's draft um.py (parsed by ast, never executed, never retyped), plus the
anchors of the Tomita modules that the draft does not know (listed here by name and checked against the frozen sources), and the lines
the register says (written here, statements only). Every anchor is then checked: it must be a declaration of the sealed kernel's axiom
report (the core of Nos) or a theorem of the clean sources of the house. Writes ANCORAS_DA_CLAUSULA_INTEGRAL_v417.json.
usage: python -I -B -X utf8 extrair_ancoras_v417.py"""
import ast
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
STG = r"C:\t\v417_pr\um_staging.py"
NOS_CORE = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um_absoluto.json"
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = open(STG, "rb").read()
tree = ast.parse(raw.decode("utf-8").replace("\r\n", "\n"))
fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "auditoria_integral_v417")
asg = next(n for n in ast.walk(fn) if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "ancoras")
anc = ast.literal_eval(asg.value)
assert isinstance(anc, dict) and len(anc) >= 80, len(anc)
# the Tomita modules came after the draft: their anchors, by role
anc.update({
    "oracao_de_tomita_leva_a_algebra_no_comutante": "TGLExt.AOracaoDeTomita.a_oracao_de_tomita_leva_a_algebra_no_comutante",
    "oracao_de_tomita_comuta_com_o_fluxo": "TGLExt.AOracaoDeTomita.a_oracao_comuta_com_o_fluxo",
    "tomita_onde_ha_traco": "TGLExt.ATomitaOndeHaTraco.PesoComTraco.tomita",
    "densidade_mora_na_algebra": "TGLExt.ADensidadeMoraNaAlgebra.a_densidade_mora_na_algebra",
    "tomita_na_subalgebra": "TGLExt.ARaizDaDensidadeMoraNaAlgebra.tomita_na_subalgebra",
    "densidade_do_estado_fiel_e_positiva": "TGLExt.ADensidadeDoEstadoFielEPositiva.a_densidade_do_estado_fiel_e_positiva",
    "tomita_finito_geral": "TGLExt.ATomitaFinitoGeral.tomita_finito_geral",
    "transporte_leva_no_comutante": "TGLExt.OTransporteDaOracao.transporte_leva_no_comutante",
    "relogio_do_decisor": "TGLExt.ODecisorExaustivo.o_relogio_do_decisor",
    "conjugacao_troca_o_operador_modular_pelo_inverso": "TGLExt.AConjugacaoInverteOGradiente.J_Delta_J",
    "conjugacao_inverte_o_gradiente": "TGLExt.AConjugacaoInverteOGradiente.J_inverte_o_gradiente",
    "o_bit_do_sentido": "TGLExt.OBitDoSentido.o_bit_do_sentido",
    "a_meia_nat_separa_o_sentido": "TGLExt.OBitDoSentido.a_meia_nat_separa_o_sentido",
    "a_maquina_le_o_proprio_codigo": "TGLExt.AMaquinaLeOProprioCodigo.a_maquina_le_o_proprio_codigo",
    "a_busca_que_le_os_codigos_alcanca_quem_acha_depressa": "TGLExt.ABuscaQueLeOsCodigos.se_algum_codigo_acha_depressa_a_busca_tambem",
    "o_relogio_de_quem_paga_o_minimo": "TGLExt.OBitDoSentido.o_relogio_de_quem_paga_o_minimo",
    "o_nao_e_o_relogio": "TGLExt.ONaoEORelogio.o_nao_e_o_relogio",
    "o_sim_sempre_chega": "TGLExt.ONaoEORelogio.o_sim_sempre_chega",
})
base = set(json.load(open(NOS_CORE, encoding="utf-8"))["core"]["kernel_formalization"]["axiom_report"])
P = json.load(open(os.path.join(HERE, "PEDRAS_v417.json"), encoding="utf-8"))
# declarations of the clean sources, with every namespace prefix in scope at the declaration (a lexical reading: enough to find candidates;
# the judge is the audit of the rite, which the register reads)
novas = set()
for s in P["pedras"]:
    t = open(s["fonte_limpa"], encoding="utf-8").read()
    ns = []
    for ln in t.split("\n"):
        m = re.match(r"\s*namespace\s+(\S+)", ln)
        if m:
            ns.append(m.group(1)); continue
        m = re.match(r"\s*end\s+(\S+)\s*$", ln)
        if m and ns and ns[-1] == m.group(1):
            ns.pop(); continue
        m = re.match(r"\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(?:theorem|lemma|def|abbrev)\s+([^\s:({\[]+)", ln)
        if m:
            novas.add(".".join(ns + [m.group(1)]))
onde = {r: ("base" if n in base else "nova" if n in novas else None) for r, n in anc.items()}
fora = {r: anc[r] for r, o in onde.items() if o is None}
print("ancoras: %d | na base selada: %d | nas fontes novas: %d | NAO ACHADAS: %s" % (
    len(anc), sum(1 for o in onde.values() if o == "base"), sum(1 for o in onde.values() if o == "nova"), fora or "-"))
if fora:
    raise SystemExit("ancora sem declaracao: o arquivo NAO foi escrito")
rec = {
    "contrato": "ANCORAS_DA_CLAUSULA_INTEGRAL_v417_R1",
    "de_onde": {"rascunho_sha256": sha(raw), "funcao": "auditoria_integral_v417", "ancoras_do_rascunho": len(ast.literal_eval(asg.value)), "acrescidas_aqui": len(anc) - len(ast.literal_eval(asg.value))},
    "veredito_sufixo": ("THE_ANCHORS_OF_THE_GLOBAL_LIFT_AND_OF_THE_STANDARD_MACHINE_READ_IN_THE_TRIO__THE_MACHINE_WITH_ONLY_THE_FORMULA_WRITTEN_WITH_AN_EXPONENTIAL_CLOCK"
                        "__THE_DIRECT_PRODUCTION_OF_Z_RECOMPUTED__THE_INTEGRAL_CLAUSE_OPEN__GATE_UNMOVED"),
    "estatuto": "[REAL — as âncoras lidas no relatório de axiomas deste rito; a produção direta de Z recalculada no rito]",
    "diz": [
        "[REAL] a esperança construída é covariante em todo perfil admissível da torre (the_lift_fires_on_the_aperiodic_tower); a resposta composta com uma fonte é covariante sob a hipótese de que a fonte preserve o fator e transporte de modo covariante (response_covariant_on_the_general_tower); na face, a leitura do estado transportado basta para a covariância da esperança (the_lift_from_the_reading)",
        "[REAL] na máquina padrão, o leitor decide a fórmula crua (leitorTetelestai_correto) e o decisor que recebe só a fórmula é correto como função (decisorIALD_correto); a máquina fixa que recebe só a fórmula está escrita, com relógio exponencial (o_decisor_exaustivo_existe, o_relogio_passa_de_dois_a_L)",
        "[REAL] para a leitura por bootstrap especificada, nenhum polinômio cobre o tempo do primeiro sinal, e nenhuma realização passo a passo dela tem cota polinomial (no_polynomial_bootstrap_bound, no_polynomial_exact_step_realization)",
        "[REAL] a fronteira fecha com a máquina fixa, as duas equivalências de alfabeto, um polinômio fixo e a saída exata para toda fórmula (frontierOfExactOutputs), e equivale a um relógio polinomial para o mesmo cálculo (a_fronteira_e_o_relogio)",
        "[REAL] a produção direta de Z, recalculada neste rito: a soma lida no tempo de parada alcança 1 exatamente quando o conjunto das atribuições de custo zero é habitado, e o custo medido é 2 elevado a n vezes o número de literais",
    ],
    "limites": [
        "[REAL] correção como função não é cota polinomial: nenhuma igualdade de funções é aqui igualdade de custos",
        "[REAL] a medida do bootstrap é dessa leitura: não nega a igualdade clássica das duas classes",
        "[OPEN] a cláusula integral: o polinômio fixo para a máquina que recebe só a fórmula",
        "[OPEN] o fecho global contínuo: a fonte que preserva o fator e a ponte da região à álgebra não são descarregadas por este registro",
    ],
    "nao_diz": ["que a cláusula integral esteja satisfeita", "que a fronteira na língua clássica esteja negada",
                "que a covariância da resposta valha sem a hipótese sobre a fonte"],
    "ancoras": dict(sorted(anc.items())),
    "onde": dict(sorted(onde.items())),
}
b = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
p = os.path.join(HERE, "ANCORAS_DA_CLAUSULA_INTEGRAL_v417.json")
with open(p + ".tmp", "wb") as f:
    f.write(b)
os.replace(p + ".tmp", p)
print("ANCORAS_DA_CLAUSULA_INTEGRAL_v417.json: %d ancoras | %d B | sha16 %s" % (len(anc), len(b), sha(b)[:16]))
