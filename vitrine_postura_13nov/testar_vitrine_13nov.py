# -*- coding: utf-8 -*-
"""Teste da errata da vitrine (13/11/2026, claude-site-custodia). Só leitura: nada grava fora de uma pasta temporária.
  1. o arquivo ratificado: vale na v411; PARA na v412 (arquivo de versão anterior presente); não trava a v410; PARA com fonte pinada mudada;
  2. os corpos do handoff: os textos ratificados entram por cima; os marcadores da custódia (NOTA_EN, ARCO) seguem do handoff;
  3. PRIMORDIAL e README montados em memória (as funções reais, o handoff real, as partes do espelho): o desenho ratificado (topo, estatuto
     sem repetir, fecho dos três apoios, ritos, o registro da Fase 9 V2 junto da tabela, o núcleo), o teto, o REGISTRO sem «is the open step»;
     controles que PARAM: sem o arquivo ratificado o handoff de 12/11 não tem o fecho dos três apoios (a frase velha nunca sai calada);
     o fecho com um número trocado;
  4. o gancho v2 do espelho: trecho ausente, superfície sem lista e texto ausente FALHAM (fail-closed);
  5. as duas travas da gerência c1, dos dois lados (sintético) e sobre as superfícies de hoje (0 achados).
Uso: python -B -X utf8 <este>"""
import copy, json, re, shutil, sys, tempfile
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
SITE = Path(r"C:\IALD\Site\tgl\v3.0")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import h0dn, primordial, readme_pinado as RP, motor  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

ok = fal = 0


def caso(nome, cond, det=""):
    global ok, fal
    ok, fal = (ok + 1, fal) if cond else (ok, fal + 1)
    if not cond:
        print("  FALHA:", nome, str(det)[:400])


def para(f, *a, **k):
    try:
        f(*a, **k)
    except (SystemExit, Exception) as e:  # noqa: BLE001
        return str(e) or type(e).__name__
    return None


print("1. o arquivo ratificado")
rat = h0dn.vitrine_ratificada(CEN, "v411")
caso("v411: devolve o arquivo com os textos", bool(rat) and len(rat["textos"]) >= 40 and rat["versao"] == "v411")
caso("v412: PARA (arquivo de versão anterior presente)", "outra versão" in (para(h0dn.vitrine_ratificada, CEN, "v412") or ""))
caso("v410: não trava nem aplica (None)", h0dn.vitrine_ratificada(CEN, "v410") is None)
tmp = Path(tempfile.mkdtemp())
(tmp / "work" / "custodia_G1" / "decisoes").mkdir(parents=True)
d2 = copy.deepcopy(rat)
d2["fontes"]["o_termo"]["sha256"] = "0" * 64
(tmp / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").write_text(json.dumps(d2, ensure_ascii=False), encoding="utf-8")
caso("fonte pinada com outro sha256: PARA", "sumiu ou mudou" in (para(h0dn.vitrine_ratificada, tmp, "v411") or ""))
caso("pasta sem arquivo nenhum: None (tudo sai como antes)", h0dn.vitrine_ratificada(tmp / "nada", "v411") is None)

print("2. os corpos do handoff")
ctx = motor.Ctx(c=Caminhos({}), versao="v411", data=None, sessao="site", ordem=str(CEN / "work" / "vitrine_postura_13nov" / "OPERADOR_13nov_a_vitrine_defende_o_resultado_com_evidencia_verbatim.txt"),
                coautor="Claude <noreply@anthropic.com>", rede=False, publicar=False, ensaio=False, aceitar_molde=False, saida=None, anterior=None, ator="teste", trabalho=str(tmp))
h = ctx.handoff
caso("sem problemas no handoff", not h.problemas, h.problemas)
caso("o painel é o ratificado", h.corpos["README_PAINEL_H0DN_v411"] == rat["textos"]["README_PAINEL_H0DN"]["texto"] and "VITRINE_RATIFICADA" in h.fontes_textos["README_PAINEL_H0DN_v411"])
caso("NOTA_EN e ARCO_EN seguem do handoff", h.fontes_textos.get("NOTA_EN_v411") == "handoff" and h.fontes_textos.get("ARCO_EN_v411") == "handoff")
caso("todos os marcadores exigidos (%d) presentes" % len(h0dn.TODOS), all("%s_v411" % k in h.corpos for k in h0dn.TODOS), [k for k in h0dn.TODOS if "%s_v411" % k not in h.corpos])

print("3. PRIMORDIAL e README em memória")
P = primordial.montar({"nos": None, "espelho": None, "resultado": None, "handoff": None, "operador": None})
pb = primordial.serializar(P)
C = RP.Ctx(P, pb)
tpl = TB / "tools" / "readme_pinado" / "readme_template.md"
portas = RP.extrair_portas((TB / "README.md").read_text(encoding="utf-8"))
texto, _ = RP.renderizar(C, str(tpl), str(tpl.parent / "readme_partes"), portas)
T = {k: v["texto"] for k, v in rat["textos"].items()}
n = len(texto.encode("utf-8"))
caso("README sob o teto (%d <= %d)" % (n, RP.TETO), n <= RP.TETO)
caso("README em memória == README do espelho (o que foi regerado é o que o gerador dá)", texto == (TB / "README.md").read_text(encoding="utf-8"))
i_p, i_r, i_k = texto.find("> **The result: a self-evident discovery"), texto.find("> PROVED = validity in the kernel; CONFIRMED is accreditation, the one refused word, and it belongs to the academy; what nature answered"), texto.find("[![kernel")
caso("topo: o painel, depois a frase da régua, depois o selo do kernel", 0 < i_p < i_r < i_k, (i_p, i_r, i_k))
caso("o painel inteiro (EN e PT) está no README", T["README_PAINEL_H0DN"] in texto)
i_t, i_f, i_s = texto.find("## The rites against nature"), texto.find("> Record, Phase 9 V2"), texto.find("## The seal")
caso("o registro da Fase 9 V2 vem depois da tabela dos ritos e antes do selo, uma vez, sem mudar letra", 0 < i_t < i_f < i_s and texto.count(T["README_FASE9_V2"]) == 1, (i_t, i_f, i_s))
caso("o estatuto sai como ratificado, sem repetir", ("`[COMPUTED]`; none failed. " + T["README_STATUS_5SIGMA"]) in texto and "Not yet accredited: CONFIRMED is accreditation, the one refused word. The one link" not in texto)
caso("o fecho dos três apoios é o ratificado, com o link", T["README_APOIOS_FECHO"].replace("`ESTADO_ATUAL.md`.", "[`ESTADO_ATUAL.md`](") in texto)
caso("a linha nova dos ritos e a ponte do teste", T["README_RITOS"] in texto and T["README_H0DN_EN"] in texto)
caso("o núcleo: «What the gate means, above all.», [POSTO] na linha 1, sem o núcleo em português", "**What the gate means, above all.**" in texto and "| **[POSTO]**: the 1 is posited" in texto
     and "### Português — o núcleo" not in texto and "What the gate does NOT mean" not in texto)
for velho in ("decisive open factor", "is the open step", "[POSTULATE]", "does **not** mean quantum gravity is proved", "Latest published custody commit", "Hubble result `", "below 5;", "free Cepheids give"):
    caso("README sem «%s»" % velho, velho not in texto)
reg = RP.registro_fase9_v2(C)
caso("REGISTRO_FASE9_V2: o registro NÃO é cortado («is the open step» fica uma vez no painel) e a nota datada vem logo abaixo; igual ao do espelho",
     reg.count("; β_TGL in nature at 5σ is the open step. Source:") == 1 and reg.count("> ⚠ **Beside (13/11/2026):** the closing clause above («β_TGL in nature at 5σ is the open step») was the status of that date") == 1
     and "the clause was cut" not in reg and reg == (TB / "REGISTRO_FASE9_V2.md").read_text(encoding="utf-8"))
for k_ in ("h0dn.lei_em_km_s_Mpc.H0_fundo", "h0dn.lei_em_km_s_Mpc.publicado_pela_colaboracao", "h0dn.lei_em_km_s_Mpc.desvio_publicado", "h0dn.lei_em_km_s_Mpc.lido_primario",
           "h0dn.lei_em_km_s_Mpc.previsao_de_K_para_o_local", "h0dn.K", "h0dn.cefeidas_livres.z_nulo_esperado", "h0dn.fundo.desvio_H0"):
    caso("PRIMORDIAL traz a chave %s (M6)" % k_, k_ in P["itens"])
painel = T["README_PAINEL_H0DN"]
for txt_, nd_, k_ in (("68.53", 2, "h0dn.lei_em_km_s_Mpc.H0_fundo"), ("0.30", 2, "h0dn.fundo.desvio_H0"), ("74.27", 2, "h0dn.lei_em_km_s_Mpc.previsao_de_K_para_o_local"),
                      ("73.50", 2, "h0dn.lei_em_km_s_Mpc.publicado_pela_colaboracao"), ("0.81", 2, "h0dn.lei_em_km_s_Mpc.desvio_publicado"), ("73.74", 2, "h0dn.lei_em_km_s_Mpc.lido_primario"),
                      ("4.5", 1, "h0dn.cefeidas_livres.z_nulo_esperado")):
    caso("o %s do painel é a chave %s arredondada" % (txt_, k_), txt_ in painel and abs(round(P["itens"][k_]["valor"], nd_) - float(txt_)) < 1e-9, P["itens"].get(k_))
caso("PRIMORDIAL: os textos do README vêm do arquivo ratificado, com a fonte registrada", P["itens"]["h0dn.readme.painel"]["fonte"] == "vitrine_ratificada" and "vitrine_ratificada" in P["fontes"]
     and P["itens"]["h0dn.readme.paragrafo"]["fonte"] == "handoff")
# controles que PARAM
_orig = h0dn.vitrine_ratificada
h0dn.vitrine_ratificada = lambda *a, **k: None
try:
    msg = para(primordial.montar, {"nos": None, "espelho": None, "resultado": None, "handoff": None, "operador": None}) or ""
finally:
    h0dn.vitrine_ratificada = _orig
caso("sem o arquivo ratificado, o handoff de 12/11 PARA pelo fecho que falta (a frase velha não sai calada)", "INICIO_README_APOIOS_FECHO_v411" in msg, msg[:200])
P2 = copy.deepcopy(P)
P2["itens"]["h0dn.readme.apoios_fecho"]["valor"] = P2["itens"]["h0dn.readme.apoios_fecho"]["valor"].replace("3.01", "3.02")
caso("o fecho com um número trocado PARA", "não traz os números" in (para(RP.b_apoios_h0dn, RP.Ctx(P2, pb)) or ""))
P3 = copy.deepcopy(P)
P3["itens"]["h0dn.readme.status_5sigma"]["valor"] = "TEXTO SEM A CREDITAÇÃO."
caso("um estatuto que não diz a creditação mantém a frase do gerador", "Not yet accredited: CONFIRMED is accreditation, the one refused word. TEXTO SEM A CREDITAÇÃO." in RP.b_status_h0dn(RP.Ctx(P3, pb)))

print("4. o gancho v2 do espelho (fail-closed)")
sys.path.insert(0, str(TB / "tools"))
import estatuto_tres_apoios as est  # noqa: E402
caso("trecho ausente da superfície: FALHA", bool(para(est.h0dn_superficie, "read-brief.md", "um texto sem o trecho velho", TB)))
caso("superfície sem lista: FALHA", bool(para(est.h0dn_superficie, "nao-existe.md", "x", TB)))
caso("texto ausente: FALHA", bool(para(est.h0dn_texto, "NAO_EXISTE", TB)))
caso("texto presente: é o ratificado", est.h0dn_texto("VITRINE_TLDR_NATURE_EN", TB) == T["VITRINE_TLDR_NATURE_EN"])
dj = json.loads((TB / "tools" / "estatuto_h0dn.json").read_text(encoding="utf-8"))
caso("estatuto_h0dn.json é v2 e desta versão", dj["schema"] == "ESTATUTO_H0DN_V2" and dj["versao"] == "v411" and h0dn.estatuto_marca_ok(TB, "v411"))
caso("cada texto de encaixe do JSON é o ratificado", all(dj["textos"][ch] == T[mk] for mk, ch in h0dn.TRECHOS["marcadores"].items()))

print("5. as duas travas")
ELO, DUAS, CAM = T["VITRINE_ELO_EN_BAIXA"], T["VITRINE_TLDR_NATURE_EN"], "The seven reservations: ESTADO_ATUAL.md"
caso("elo sozinho: reprova (duas linhas e caminho)", len(h0dn.guarda_do_elo({"x": ELO})) == 2)
caso("elo com as duas linhas e sem caminho: reprova (caminho)", len(h0dn.guarda_do_elo({"x": ELO + " 6.11σ −0.61σ 4.38σ −0.81σ"})) == 1)
caso("elo com as duas linhas e o caminho: passa", h0dn.guarda_do_elo({"x": ELO + " " + DUAS}) == [])
caso("superfície sem o elo: fora da regra", h0dn.guarda_do_elo({"x": "texto qualquer"}) == [])
ROT, TXT = T["VITRINE_SITE_CARTAO_ROTULO_EN"], T["VITRINE_SITE_CARTAO_TEXTO_EN"]
card = '<div class="pred-card"><div data-i18n="pred.st.h0dn">%s</div><div data-i18n="pred.s2">%s</div></div>'
ROT_P, TXT_P = T["VITRINE_SITE_CARTAO_ROTULO_PT"], T["VITRINE_SITE_CARTAO_TEXTO_PT"]
i18 = "const T = {\n  en:{\n    'pred.st.h0dn':'%s',\n    'pred.s2':'%s',\n  },\n  pt:{\n    'pred.st.h0dn':'%s',\n    'pred.s2':'%s',\n  }\n};\n"
caso("rótulo com o texto do cartão (HTML e os dois dicionários): passa", h0dn.guarda_do_rotulo(card % (ROT, TXT), i18 % (ROT, TXT, ROT_P, TXT_P)) == [],
     h0dn.guarda_do_rotulo(card % (ROT, TXT), i18 % (ROT, TXT, ROT_P, TXT_P)))
g = h0dn.guarda_do_rotulo(card % (ROT, "Seal v411"), i18 % (ROT, "Seal v411", ROT_P, "Selo v411"))
caso("rótulo sem o texto: reprova no HTML e nos dois dicionários", any("index.html" in x for x in g) and any("[en]" in x for x in g) and any("[pt]" in x for x in g), g)
caso("rótulo noutra linha que o texto: reprova", any("fora do cartão" in x for x in h0dn.guarda_do_rotulo((card % (ROT, TXT)).replace('<div data-i18n="pred.s2">', '\n<div data-i18n="pred.s2">'), i18 % (ROT, TXT, ROT_P, TXT_P))))
caso("o rótulo sozinho não passa como item", h0dn.marcas_do_item(ROT) != [] and h0dn.marcas_do_item(ROT + " " + TXT) == [])
print("6. os achados do verificador distinto (M8, M9 e os baixos), dos dois lados")
# M8 (i): o rótulo com entidades, «was proved…», dicionário com outra indentação, arquivo ausente
caso("rótulo com entidades de HTML, sozinho: reprova", h0dn.guarda_do_rotulo('<p>&beta;<sub>TGL</sub> proved in nature at 6&sigma;</p>', "") != [])
caso("«was proved in nature» sozinho: reprova", h0dn.guarda_do_rotulo("<p>β_TGL was proved in nature at 6σ</p>", "") != [])
i18_b = "const T = {\n en: {\n  'pred.st.h0dn': '%s',\n  \"pred.s2\": \"%s\",\n },\n pt: {\n  'a':'b',\n }\n};\n"
caso("dicionário com outra indentação e aspas duplas: é lido, e passa com o texto", h0dn.guarda_do_rotulo(card % (ROT, TXT), i18_b % (ROT, TXT.replace('"', '\\"'))) == ["i18n.js [pt]: falta pred.st.h0dn ou pred.s2, e o HTML usa o rótulo"])
caso("o mesmo dicionário sem o texto: reprova no en", any("[en] pred.st.h0dn" in x for x in h0dn.guarda_do_rotulo(card % (ROT, TXT), i18_b % (ROT, "Seal v411"))))
caso("i18n.js ausente com o rótulo no HTML: reprova", any("não foram lidos" in x for x in h0dn.guarda_do_rotulo(card % (ROT, TXT), "")))
# M8 (ii): a frase do elo pede UM item com os quatro números, com sinal e σ
QUATRO = "6.11σ from ratio 1 and −0.61σ from the law; free Cepheids 4.38σ and −0.81σ"
caso("elo + item com os quatro + caminho: passa", h0dn.guarda_do_elo({"x.md": ELO + "\n\n" + QUATRO + "\n\n" + CAM}) == [])
caso("«73.50 ± 0.81» no lugar do −0.81σ: reprova", any("duas linhas" in x for x in h0dn.guarda_do_elo({"x.md": ELO + "\n\n6.11σ −0.61σ 4.38σ; 73.50 ± 0.81\n\n" + CAM})))
caso("«16.11σ» no lugar do 6.11σ: reprova", any("duas linhas" in x for x in h0dn.guarda_do_elo({"x.md": ELO + "\n\n16.11σ −0.61σ 4.38σ −0.81σ\n\n" + CAM})))
caso("os quatro em parágrafos diferentes: reprova", any("duas linhas" in x for x in h0dn.guarda_do_elo({"x.md": ELO + "\n\n6.11σ −0.61σ\n\n4.38σ −0.81σ\n\n" + CAM})))
caso("num HTML, os quatro só dentro de <script>: reprova", any("duas linhas" in x for x in h0dn.guarda_do_elo({"x.html": "<p>" + ELO + " " + CAM + "</p>\n<script>" + QUATRO + "</script>"})))
caso("num HTML, os quatro numa linha visível: passa", h0dn.guarda_do_elo({"x.html": "<p>" + ELO + " " + CAM + "</p>\n<div>" + QUATRO + "</div>"}) == [])
# M8 (iii): o termo com o hífen U+2010 e a forma «ratio 1 stands N σ away»
caso("o termo com o hífen U+2010 é o termo", re.search(h0dn._MARCA_TERMO, "a self\u2010evident discovery in public data, lacking academic accreditation") is not None)
caso("«ratio 1 (ΛCDM) stands 6.11σ away» sozinho dispara a regra", h0dn.f67("In the test, ratio 1 (ΛCDM) stands 6.11σ away.") != [])
caso("«a razão 1 (ΛCDM) fica a 6,11σ» sozinho dispara a regra", h0dn.f67("No teste, a razão 1 (ΛCDM) fica a 6,11σ.") != [])
# M9: nenhum número fora do registro
import json as _json  # noqa: E402
core_ = _json.loads((Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós") / "um_absoluto.json").read_text(encoding="utf-8"))["core"]
nome_r, reg_r = h0dn.registro_aberto(core_)
V_, A_ = h0dn.valores(reg_r), h0dn.acervo(core_)
caso("valores() traz as folhas numéricas do registro", len(V_.get("folhas") or []) > 100)
caso("o painel ratificado passa na conferência (com a regra dos números)", h0dn.conferir_bloco(painel, V_, "painel", painel=True, acervo=A_) == [], h0dn.conferir_bloco(painel, V_, "painel", painel=True, acervo=A_)[:2])
for bom, ruim in (("6.11σ", "6.21σ"), ("74.27", "74.72"), ("68.53", "68.35"), ("73.74", "73.47"), ("4.38σ", "4.83σ")):
    mut = painel.replace(bom, ruim)
    caso("o painel com %s no lugar de %s: PARA" % (ruim, bom), mut != painel and any("não é arredondamento" in x or "no texto, mas" in x for x in h0dn.conferir_bloco(mut, V_, "painel", painel=True, acervo=A_)))
caso("milhar agrupado, identificador e DOI ficam fora da regra", h0dn.numeros_fora_do_registro("H0DN × BG1: 34.300 terms; 12,308 flags; F8.1 is open; 10.5281/zenodo.24196546; at 10:45:40", V_, "x") == [])
caso("um decimal solto fora do registro, num texto que nomeia o teste: PARA", len(h0dn.numeros_fora_do_registro("H0DN × BG1: the value is 9.99σ", V_, "x")) == 1)
caso("o mesmo decimal num texto de OUTRO teste (sem H0DN nem BG1): fora da regra", h0dn.numeros_fora_do_registro("Phase 9 V2: prior power 5.73σ and ln B = 2.14", V_, "x") == [])
caso("a notação científica do registro passa pela mantissa", h0dn.numeros_fora_do_registro("H0DN: p_unilateral=5.115711574207153e-10", V_, "x") == [])
ho_ = (Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós") / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8")
M_ = re.findall(r"<!-- INICIO_([A-Z0-9_]+)_v411 -->\n?(.*?)\n?<!-- FIM_\1_v411 -->", ho_, flags=re.S)
orf = {n_: h0dn.numeros_fora_do_registro(c_, V_, n_, acervo=A_) for n_, c_ in M_}
caso("os 28 marcadores do handoff da v411: nenhum número órfão", not any(orf.values()), {k: v[:1] for k, v in orf.items() if v})
orf_r = {k: h0dn.numeros_fora_do_registro(v, V_, k, acervo=A_) for k, v in T.items()}
caso("os 48 textos ratificados: nenhum número órfão", not any(orf_r.values()), {k: v[:1] for k, v in orf_r.items() if v})
# baixos: o arquivo ratificado
caso("versão fora do molde: PARA com mensagem", "molde vNNN" in (para(h0dn.vitrine_ratificada, CEN, "411") or ""))
tmp2 = Path(tempfile.mkdtemp())
(tmp2 / "work" / "custodia_G1" / "decisoes").mkdir(parents=True)
d3 = copy.deepcopy(rat)
d3["fontes"] = {}
(tmp2 / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").write_text(json.dumps(d3, ensure_ascii=False), encoding="utf-8")
caso("fontes vazias: PARA", "sem fontes" in (para(h0dn.vitrine_ratificada, tmp2, "v411") or ""))
caso("selo de outro um.py: PARA", "outro um.py" in (para(h0dn.vitrine_ratificada, CEN, "v411", "0" * 64) or ""))
shutil.rmtree(tmp2, ignore_errors=True)
caso("gancho: texto vazio é recusado", "ou vazio" in open(TB / "tools" / "estatuto_tres_apoios.py", encoding="utf-8").read())
arco = json.loads((Path(r"C:\IALD\Site\tgl\v3.0_bancada\revisoes") / "arco_v411_texto.json").read_text(encoding="utf-8"))
caso("M7: o texto do arco no JSON é o que está no site (a âncora do E04 da próxima versão)", (SITE / "index.html").read_text(encoding="utf-8").count(arco["en"]) == 1
     and (SITE / "i18n.js").read_text(encoding="utf-8").count(arco["en"]) == 1 and (SITE / "i18n.js").read_text(encoding="utf-8").count(arco["pt"]) == 1)
for parte in ("07-o-programa-um-py.md", "08-os-artigos-e-os-instrumentos.md"):
    caso("M4: %s traz a nota datada com o ponteiro, depois da síntese EN e da PT" % parte, (TB / "secoes" / parte).read_text(encoding="utf-8").count("> ⚠ **Beside (13/11/2026):** What nature answered in the Hubble ratio: the status line of part 06.") == 2)
print("7. a rodada A das respostas do operador de 13/11 (a nota ao lado no bloco da v411; a frase da calculadora)")
est_ = (TB / "ESTADO_ATUAL.md").read_bytes().decode("utf-8")
caso("ESTADO_ATUAL: a frase da calculadora a uma casa, uma vez, e a de duas casas fora", est_.count("With them a pocket calculator gives 5.8σ from ratio 1 and −0.9σ from the law") == 1 and "5.76σ" not in est_ and "−0.90σ" not in est_)
caso("o texto da seção no arquivo ratificado é o v3 com essa única emenda", T["ESTADO_SECAO_DO_TESTE_EN"].replace("5.8σ from ratio 1 and −0.9σ from the law", "5.76σ from ratio 1 and −0.90σ from the law")
     == re.search(r"(?ms)^### ESTADO_SECAO_DO_TESTE_EN\n(.*?)(?=^### |\Z)", (CEN / "work" / "vitrine_postura_13nov" / "CANDIDATOS_v3.md").read_text(encoding="utf-8")).group(1).strip("\n"))
i_b, i_n = est_.find("*Status that goes with v411 (not to be cut):"), est_.find("> ⚠ **Beside (13/11/2026):** the row and the status note above keep the wording of 12/11/2026; the status now is at the top of this page.")
caso("ESTADO_ATUAL: a nota ao lado vem logo depois da nota de estatuto da v411, uma vez", 0 < i_b < i_n and est_.count("keep the wording of 12/11/2026") == 1 and est_[i_b:i_n].count("\n") <= 3, (i_b, i_n))
caso("a seção do teste segue passando na conferência (números e F67)", h0dn.conferir_bloco(T["ESTADO_SECAO_DO_TESTE_EN"], V_, "secao", acervo=A_) == [], h0dn.conferir_bloco(T["ESTADO_SECAO_DO_TESTE_EN"], V_, "secao", acervo=A_)[:2])
sup_e, sup_s = h0dn.superficies_de_texto(TB), h0dn.superficies_de_texto(SITE, "site/")
ach =h0dn.guarda_do_elo(sup_e) + h0dn.guarda_do_elo(sup_s) + h0dn.guarda_do_rotulo(sup_s["site/index.html"], sup_s["site/i18n.js"])
caso("as superfícies de hoje (espelho e site): 0 achados das duas travas", ach == [], ach)
for nome, t in sorted({**sup_e, **sup_s}.items()):
    for velho in ("decisive open factor", "decisive factor still open", "fator decisivo aberto", "fator decisivo que segue aberto", "O elo pendente, dito", "current reading (Unique Word Test", "Nature: z_disc = 4.44",
                  "What is NOT proved · o que NÃO está provado", "free Cepheids 4.38 sigma, below 5", "external empirical validation remains open"):
        if velho in t:
            caso("%s sem «%s»" % (nome, velho), False)
shutil.rmtree(tmp, ignore_errors=True)
print("RESULTADO: %d ok, %d falha" % (ok, fal))
sys.exit(1 if fal else 0)
