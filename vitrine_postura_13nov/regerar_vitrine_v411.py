# -*- coding: utf-8 -*-
"""Regenera as superfícies do espelho e do site com os textos ratificados da vitrine (13/11/2026, claude-site-custodia; ordem e ratificação do
operador de 13/11; errata ao lado da custódia da v411, de acordo da gerência c1). Os passos E04, E05 e E08 da G1 recusam-se depois do commit
da custódia («reparar o espelho DEPOIS do commit é uma errata ao lado, decisão da gerência»): esta É a errata ao lado, e por isso as funções
da própria G1 são chamadas aqui, com o mesmo contexto do custodiar.py (molde: work\\zenodo_v411_13nov\\regerar_superficies_v411.py).

Fases (uma por chamada, na ordem; cada uma diz o que fez e confere):
  e04   o estatuto_h0dn.json v2 e o gancho v2 nos três geradores do espelho (h0dn.estatuto_e04, com os corpos do handoff já sobrepostos
        pelo arquivo ratificado);
  e05   ESTADO_ATUAL.md;
  e08   seções, portas, README pinado, read-brief, llms.txt, head da camada de texto (o laço até o ponto fixo);
  e14   aplicar o selo ao index.html (porta-texto e JSON-LD);
  e15   cartão de estado, llms-full.txt, index.md;
  e09   as verificações do espelho;
  guardas   as duas travas da c1 sobre o espelho e o site, e a varredura das frases do estado anterior.
Nenhum ato para fora (nem commit, nem push, nem subida). Uso: python -X utf8 <este> <fase> [<fase> ...]"""
import json, re, sys

sys.path.insert(0, r"C:\IALD\Central de Patentes\tools")
from custodia_g1 import espelho, h0dn, motor, site, textos, util  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site",
                ordem=r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov\OPERADOR_13nov_a_vitrine_defende_o_resultado_com_evidencia_verbatim.txt",
                coautor="Claude <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None,
                anterior=None, ator="claude-site-custodia", trabalho=r"C:\IALD\Central de Patentes\work\vitrine_postura_13nov")
c = ctx.c
falhas = []


def fase_e04():
    h = ctx.handoff
    if h.problemas:
        raise SystemExit("o handoff (com a vitrine ratificada) tem problemas: %s" % h.problemas)
    rat = [k for k, v in h.fontes_textos.items() if "VITRINE_RATIFICADA" in str(v)]
    print("   textos vindos do arquivo ratificado: %d (ex.: %s)" % (len(rat), ", ".join(sorted(rat)[:3])))
    if not rat:
        raise SystemExit("o arquivo ratificado não entrou nos corpos do handoff - PARAR")
    T = textos.construir(ctx)
    if T.violacoes:
        raise SystemExit("o portão de texto reprovou: %s" % T.violacoes[:5])
    core = textos._core_da_versao(ctx)
    ab = h0dn.registro_aberto(core)
    saidas = h0dn.estatuto_e04(c.TB, h.corpos, ctx.versao, ab[0], h0dn.valores(ab[1]), T.conhecidos, util.carimbo(), acervo=h0dn.acervo(core), reg=ab[1])
    print("   E04 (estatuto):", saidas)
    if not h0dn.estatuto_marca_ok(c.TB, ctx.versao):
        falhas.append("a marca do E04 v2 não confere depois do passo")
    d = json.loads((c.TB / "tools" / "estatuto_h0dn.json").read_text(encoding="utf-8"))
    print("   estatuto_h0dn.json: schema %s | %d textos | %d trocas | superfícies %s" % (d["schema"], len(d["textos"]), len(d["trocas"]), sorted(d["superficies"])))


def chamar(nome, ap, conf):
    r = ap(ctx)
    f = conf(ctx) if conf else []
    print("   %s aplicado: %s | conferência: %s" % (nome, str(r)[:200], "ok" if not f else f))
    falhas.extend("%s: %s" % (nome, x) for x in f)


VELHAS = [r"decisive open factor", r"decisive factor still open", r"fator decisivo aberto", r"fator decisivo que segue aberto", r"is the open step", r"O elo pendente, dito",
          r"current reading \(Unique Word Test", r"current: the Unique Word Test", r"\*\*current: the Unique", r"Nature: z_disc = 4\.44", r"What is NOT proved · o que NÃO está provado",
          r"free Cepheids give 4\.38σ, below 5", r"Cefeidas livres dão 4,38σ, abaixo de 5", r"free Cepheids 4\.38 sigma, below 5", r"Inconclusive \(systematics\)</div>",
          r"external empirical validation remains open", r"would still not discriminate"]


def fase_guardas():
    sup_e, sup_s = h0dn.superficies_de_texto(c.TB), h0dn.superficies_de_texto(c.SITE, "site/")
    g = h0dn.guarda_do_elo(sup_e) + h0dn.guarda_do_elo(sup_s) + h0dn.guarda_do_rotulo(sup_s.get("site/index.html", ""), sup_s.get("site/i18n.js", ""))
    print("   as duas travas: %s" % ("ok (0 achados)" if not g else g))
    falhas.extend(g)
    com_elo = sorted(n for n, t in {**sup_e, **sup_s}.items() if h0dn._RX_ELO.search(t))
    print("   superfícies com a frase do elo (%d): %s" % (len(com_elo), ", ".join(com_elo)))
    print("   frases do estado anterior que restam (por superfície; registros datados contam e são listados):")
    for n, t in sorted({**sup_e, **sup_s}.items()):
        ach = {rx: len(re.findall(rx, t)) for rx in VELHAS if re.search(rx, t)}
        if ach:
            print("     %-46s %s" % (n, ach))
    f67 = {n: [r for r, _ in h0dn.f67(t)] for n, t in {**sup_e, **sup_s}.items()}
    ruins = {n: v[:3] for n, v in f67.items() if v}
    print("   F67 (a da G1, com o gatilho novo) por superfície: %s" % ("0 achados" if not ruins else ruins))


FASES = {"e04": fase_e04, "e05": lambda: chamar("E05", espelho._ap_e05, espelho._conf_e05), "e08": lambda: chamar("E08", espelho._ap_e08, espelho._conf_e08),
         "e14": lambda: chamar("E14", site._ap_e14, None), "e15": lambda: chamar("E15", site._ap_e15, site._conf_e15),
         "e09": lambda: print("   E09:", espelho._ap_e09(ctx)), "guardas": fase_guardas}
for f in sys.argv[1:]:
    print("== %s" % f)
    FASES[f]()
print("FALHAS: %d" % len(falhas))
for x in falhas:
    print("  -", x[:400])
sys.exit(1 if falhas else 0)
