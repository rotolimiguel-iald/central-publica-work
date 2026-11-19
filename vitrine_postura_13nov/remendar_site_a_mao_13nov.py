# -*- coding: utf-8 -*-
"""O texto fixo do site (index.html e i18n.js do disco que sobe, C:\\IALD\\Site\\tgl\\v3.0), 13/11/2026, claude-site-custodia; ordem e
ratificação do operador de 13/11; de acordo e travas da gerência c1. São as frases escritas À MÃO em 07/10 que nenhum gerador regenera.

  topo (hero.claim, HTML + EN + PT)  a frase «What nature decides is not proved: the decisive factor still open…» dá lugar à frase do elo fechado;
  hero.sub (só o HTML estático)      sai «; external empirical validation remains open» (a chave i18n já não a tinha);
  meta description e og:description  a oração «o que a natureza decide não se prova…» dá lugar à frase do elo fechado;
  cartão «Hubble Constant»           o rótulo «Inconclusive (systematics)» dá lugar à cabeça selada em prosa (chave nova pred.st.h0dn) e o texto
                                     «Seal v391 · Phase 9…» ao texto compacto ratificado, com as duas linhas e o caminho das sete ressalvas;
                                     os DOIS entram juntos (trava 1 da c1): o script PARA se a guarda não aprovar o par, e mostra que, sem o
                                     texto, a guarda reprova;
  «Open externally» (co.l2)          sai o item «physical measurement beyond order-of-magnitude consistency» (HTML + EN + PT);
  a regra abaixo dos filmes          «what nature decides is not proved» / «o que a natureza decide não se prova» dão lugar à frase do elo;
  a nota do arco da v411             o meio de 12/11 («read … above 5σ in one channel … below 5») dá lugar ao texto compacto (HTML + EN + PT).
Os textos novos são lidos do arquivo ratificado (nunca digitados aqui). As âncoras do E13 (atualizar_dados_selo_site.py) ficam intactas e são
conferidas. Sem --gravar só confere. Backup de bytes; trocas contadas; idempotente pela marca do cartão."""
import hashlib, json, re, sys, time
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
V = Path(r"C:\IALD\Site\tgl\v3.0")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import h0dn  # noqa: E402

T = {k: v["texto"] for k, v in json.loads((CEN / "work" / "custodia_G1" / "decisoes" / "VITRINE_RATIFICADA_v411.json").read_text(encoding="utf-8"))["textos"].items()}
ho = (NOS / "HANDOFF_v411_CUSTODIA.md").read_text(encoding="utf-8")
M = {n: c for n, c in re.findall(r"<!-- INICIO_([A-Z0-9_]+)_v411 -->\n?(.*?)\n?<!-- FIM_\1_v411 -->", ho, flags=re.S)}
GRAVAR = "--gravar" in sys.argv
TS = time.strftime("%Y%m%d_%H%M%S")
ELO_EN_HTML, ELO_PT_HTML = T["VITRINE_ELO_EN_HTML"], T["VITRINE_ELO_PT_HTML"]
ELO_EN_B, ELO_PT_B = T["VITRINE_ELO_EN_BAIXA"], T["VITRINE_ELO_PT_BAIXA"]
html_b = lambda t: t.replace("β_TGL", "β<sub>TGL</sub>")
# o rótulo vive numa classe de CSS em caixa alta: as letras gregas ficam fora da transformação (senão σ viraria Σ) — marcação, não texto
SEM_CAIXA = '<span style="text-transform:none">%s</span>'
rot = lambda t: t.replace("β<sub>TGL</sub>", SEM_CAIXA % "β<sub>TGL</sub>").replace("6σ", "6" + SEM_CAIXA % "σ")
ROT_EN, ROT_PT = rot(T["VITRINE_SITE_CARTAO_ROTULO_EN"]), rot(T["VITRINE_SITE_CARTAO_ROTULO_PT"])
TXT_EN, TXT_PT = T["VITRINE_SITE_CARTAO_TEXTO_EN"], T["VITRINE_SITE_CARTAO_TEXTO_PT"]
ARCO_EN, ARCO_PT = T["VITRINE_SITE_ARCO_EN"], T["VITRINE_SITE_ARCO_PT"]
for x in (ROT_EN, ROT_PT, TXT_EN, TXT_PT, ARCO_EN, ARCO_PT, ELO_EN_HTML, ELO_PT_HTML, ELO_EN_B, ELO_PT_B):
    assert "'" not in x and "\\" not in x and "\n" not in x, "texto com aspa simples, barra ou quebra de linha (o i18n.js não o aceita cru): %r" % x[:60]
MARCA = 'data-i18n="pred.st.h0dn"'


def trocar(s, pares, nome):
    for velho, novo in pares:
        assert s.count(velho) == 1, "%s: trecho %d vez(es): %r" % (nome, s.count(velho), velho[:90])
        s = s.replace(velho, novo)
    return s


# ------------------------------------------------------------------ index.html
ph = V / "index.html"
hb = ph.read_bytes()
assert b"\r\n" not in hb
h = hb.decode("utf-8")
pi = V / "i18n.js"
ib = pi.read_bytes()
assert b"\r\n" not in ib
i18 = ib.decode("utf-8")
if MARCA in h:
    print("index.html / i18n.js: já remendados")
    h2, i2 = h, i18
else:
    m = re.search(r'<div class="pred-lbl predicted" data-i18n="pred\.st\.inconclusive">Inconclusive \(systematics\)</div>(<h4 data-i18n="pred\.h2">Hubble Constant</h4><div class="pred-val">[^<]*</div>)'
                  r'<div class="pred-src" data-i18n="pred\.s2">(.*?)</div></div>', h)
    assert m and h.count(m.group(0)) == 1, "o cartão de Hubble não foi achado uma vez no index.html"
    cartao_novo = ('<div class="pred-lbl proved" data-i18n="pred.st.h0dn">%s</div>%s<div class="pred-src" data-i18n="pred.s2">%s</div></div>' % (ROT_EN, m.group(1), TXT_EN))
    p = h.index('<p id="video-um-rule">')
    q = h.index("</p>", p) + 4
    regra = h[p:q]
    regra2 = trocar(regra, [("· what nature decides is not proved.</strong>", "· " + html_b(ELO_EN_B) + ".</strong>"),
                            ("· o que a natureza decide não se prova.</em></p>", "· " + html_b(ELO_PT_B) + ".</em></p>")], "a regra abaixo dos filmes")
    h2 = trocar(h, [
        ("What nature decides is not proved: the decisive factor still open is β<sub>TGL</sub> itself at ≥ 5σ.", ELO_EN_HTML),
        ("and sealed internal checks; external empirical validation remains open.", "and sealed internal checks."),
        ("o que a natureza decide não se prova: o fator decisivo aberto é β_TGL a 5σ.", ELO_PT_B + "."),
        ("o que a natureza decide não se prova — os falsificadores estão publicados.", ELO_PT_B + " — os falsificadores estão publicados."),
        (m.group(0), cartao_novo),
        ("Empirical replication · physical measurement beyond order-of-magnitude consistency · independent review", "Empirical replication · independent review"),
        (regra, regra2),
        (M["ARCO_EN"], ARCO_EN),
    ], "index.html")
    # ------------------------------------------------------------------ i18n.js
    me = re.search(r"'pred\.s2':'(Seal v391(?:\\.|[^'\\])*)'", i18)
    mp = re.search(r"'pred\.s2':'(Selo v391(?:\\.|[^'\\])*)'", i18)
    assert me and mp
    i2 = trocar(i18, [
        ("What nature decides is not proved: the decisive factor still open is β<sub>TGL</sub> itself at ≥ 5σ.", ELO_EN_HTML),
        ("O que a natureza decide não se prova: o fator decisivo que segue aberto é o próprio β<sub>TGL</sub> a 5σ.", ELO_PT_HTML),
        ("'pred.st.inconclusive':'Inconclusive (systematics)',", "'pred.st.inconclusive':'Inconclusive (systematics)',\n    'pred.st.h0dn':'%s'," % ROT_EN),
        ("'pred.st.inconclusive':'Inconclusiva (sistemáticas)',", "'pred.st.inconclusive':'Inconclusiva (sistemáticas)',\n    'pred.st.h0dn':'%s'," % ROT_PT),
        (me.group(0), "'pred.s2':'%s'" % TXT_EN),
        (mp.group(0), "'pred.s2':'%s'" % TXT_PT),
        (" · physical measurement beyond order-of-magnitude consistency", ""),
        (" · medida física além da consistência de ordem de grandeza", ""),
        (M["ARCO_EN"], ARCO_EN),
        (M["ARCO_PT"], ARCO_PT),
    ], "i18n.js")

# ------------------------------------------------------------------ conferências (valem também no modo «já remendado»)
falhas = []
# as âncoras do E13 (atualizar_dados_selo_site.py, linhas 93 a 96): cada uma segue presente uma vez onde estava
for nome, texto, rx in (("index.html", h2, r"the Lean kernel \([0-9,.]+ audited terms, zero sorry\)"), ("index.html", h2, r"kernel Lean 4 \([0-9.,]+ termos auditados, zero sorry\), ritos"),
                        ("index.html", h2, r'<meta property="og:description" content="[0-9.,]+ termos auditados'), ("i18n.js", i2, r"the Lean kernel \([0-9,.]+ audited terms, zero sorry\)"),
                        ("i18n.js", i2, r"o kernel Lean \([0-9.,]+ termos auditados, zero sorry\)")):
    if len(re.findall(rx, texto)) != 1:
        falhas.append("âncora do E13 %r em %s: %d vez(es)" % (rx[:40], nome, len(re.findall(rx, texto))))
# a trava 1: o rótulo só com o texto (os dois lados)
g = h0dn.guarda_do_rotulo(h2, i2)
falhas += ["guarda do rótulo: " + x for x in g]
sem_texto_h = h2.replace(TXT_EN, "Seal v411")
sem_texto_i = i2.replace("'pred.s2':'%s'" % TXT_EN, "'pred.s2':'Seal v411'").replace("'pred.s2':'%s'" % TXT_PT, "'pred.s2':'Selo v411'")
ctrl = h0dn.guarda_do_rotulo(sem_texto_h, sem_texto_i)
if not (any("index.html" in x for x in ctrl) and any("[en]" in x for x in ctrl) and any("[pt]" in x for x in ctrl)):
    falhas.append("CONTROLE: sem o texto do cartão a guarda tinha de reprovar no HTML e nos dois dicionários; devolveu %s" % ctrl)
fora_h = h2.replace('<div class="pred-src" data-i18n="pred.s2">', '</div>\n<div class="pred-src" data-i18n="pred.s2">', 1)
if not any("fora do cartão" in x for x in h0dn.guarda_do_rotulo(fora_h, i2)):
    falhas.append("CONTROLE: o rótulo separado do texto (outra linha) tinha de reprovar")
# a trava 2: a frase do elo só com as duas linhas e o caminho das sete ressalvas na mesma superfície
falhas += ["guarda do elo: " + x for x in h0dn.guarda_do_elo({"site/index.html": h2, "site/i18n.js": i2})]
# o estado anterior não fica em frase corrente
for nome, texto in (("index.html", h2), ("i18n.js", i2)):
    for velho in ("decisive factor still open", "fator decisivo que segue aberto", "fator decisivo aberto", "external empirical validation remains open", "Inconclusive (systematics)</div>",
                  "physical measurement beyond order-of-magnitude", "medida física além da consistência", "below 5; it is a retrodiction", "abaixo de 5; é retrodição"):
        if velho in texto:
            falhas.append("%s ainda traz «%s»" % (nome, velho))
for x in falhas:
    print("  FALHA:", x)
print("index.html: %d -> %d B | i18n.js: %d -> %d B | guarda do rótulo %d | controle sem o texto: %d achado(s)" % (len(hb), len(h2.encode("utf-8")), len(ib), len(i2.encode("utf-8")), len(g), len(ctrl)))
if falhas:
    sys.exit("há falha: nada gravado")
if GRAVAR and MARCA not in h:
    for p_, velho, novo in ((ph, hb, h2.encode("utf-8")), (pi, ib, i2.encode("utf-8"))):
        bak = p_.with_name(p_.name + ".bak_%s_vitrine" % TS)
        bak.write_bytes(velho)
        assert bak.read_bytes() == velho
        tmp = p_.with_name(p_.name + ".tmp_vit")
        tmp.write_bytes(novo)
        assert tmp.read_bytes() == novo
        tmp.replace(p_)
        print("gravado %s: antes sha16 %s | depois sha16 %s | backup %s" % (p_.name, hashlib.sha256(velho).hexdigest()[:16], hashlib.sha256(novo).hexdigest()[:16], bak.name))
elif not GRAVAR:
    print("(sem --gravar: nada foi escrito)")
