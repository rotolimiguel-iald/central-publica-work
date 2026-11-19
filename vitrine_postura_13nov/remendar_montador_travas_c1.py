# -*- coding: utf-8 -*-
"""Remenda o montador (montar_vitrine_ratificada_v411.py) com as duas TRAVAS da c1 de 13/11 (fim da tarde). Backup de bytes antes; cada
troca é contada (uma vez); idempotente pela marca. Uso: python -X utf8 <este>"""
import io, sys, time
from pathlib import Path

P = Path(__file__).resolve().parent / "montar_vitrine_ratificada_v411.py"
b = P.read_bytes()
s = b.decode("utf-8")
MARCA = "as duas TRAVAS da c1 sobre a 2ª montagem"
if MARCA in s:
    print("já aplicado")
    sys.exit(0)


def troca(a, n):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, n)


# 1. cabeçalho: as duas travas
troca('Sem --gravar: só confere e mostra.',
      'AO LADO (13/11/2026, fim da tarde; ' + MARCA + ', sha16 2006febecd4483ac):\n'
      '  (f) trava 2: a frase do elo perdeu «by the result above, read there with both lines»; por isso cada superfície em que ela entra tem de\n'
      '      trazer um item com as duas linhas e o caminho para as sete ressalvas. Os textos compactos passam a levar a oração do caminho do\n'
      '      próprio v3 (X5/Y5: «The seven reservations written before the opening: <URL>»), e os encaixes CURTO_EN e CURTO_PT_ASCII também\n'
      '      (são os que alimentam o llms.txt dos dois lados e o JSON-LD do site). Nas partes 01 a 05, 07 e 08 das seções e no cartão do selo não\n'
      '      há item com as duas linhas: ali NÃO entra a frase do elo; entra o ponteiro «what nature answered in the Hubble ratio: the status line\n'
      '      of part 06» (C1 + a frase que o gerar_secoes.py já escreve);\n'
      '  (g) trava 1: o rótulo do cartão de Hubble só vale junto do texto do cartão (a guarda confere os dois como um bloco; o controle dos dois\n'
      '      lados roda aqui).\n'
      'Sem --gravar: só confere e mostra.')
# 2. as origens novas
troca('        "12nov:README_RITOS": M["README_RITOS"], "publicado:nucleo.md": NUC, "gerador:readme_pinado.b_status": B_STATUS}',
      '        "12nov:README_RITOS": M["README_RITOS"], "publicado:nucleo.md": NUC, "gerador:readme_pinado.b_status": B_STATUS,\n'
      '        "gerador:gerar_secoes.py": (Path("C:/IALD/Site/tgl/v3.0_bancada/tools") / "gerar_secoes.py").read_text(encoding="utf-8")}\n'
      '# a URL do ESTADO_ATUAL que o v3 traz tem de ser a do TUNEL.json do espelho (URL nunca digitada: conferida por script)\n'
      'URL_ESTADO = {x["path"]: x for x in json.loads((TB / "TUNEL.json").read_text(encoding="utf-8"))["arquivos"]}["ESTADO_ATUAL.md"]["url"]\n'
      'assert B["X_TEXTO_EN"].endswith(": " + URL_ESTADO) and B["X_TEXTO_PT"].endswith(": " + URL_ESTADO), "a URL do v3 não é a do TUNEL - PARAR"')
troca('    "X4": ("v3:X_TEXTO_EN", "A retrodiction with nothing fitted, declared not blind"),\n',
      '    "X4": ("v3:X_TEXTO_EN", "A retrodiction with nothing fitted, declared not blind"),\n'
      '    "X5": ("v3:X_TEXTO_EN", "The seven reservations written before the opening: " + URL_ESTADO),\n'
      '    "Z1": ("gerador:gerar_secoes.py", "the status line of part 06"),\n')
troca('    "Y4": ("v3:X_TEXTO_PT", "Retrodição sem nada ajustado, declarada não cega"),\n',
      '    "Y4": ("v3:X_TEXTO_PT", "Retrodição sem nada ajustado, declarada não cega"),\n'
      '    "Y5": ("v3:X_TEXTO_PT", "As sete ressalvas escritas antes da abertura: " + URL_ESTADO),\n')
# 3. os dois encaixes curtos levam o caminho
troca('    "ESTATUTO_CURTO_EN": [o("C1"), c(": "), o("A1"), c(". ")] + NUCLEO_EN + [o("B1"), c(".")],',
      '    "ESTATUTO_CURTO_EN": [o("C1"), c(": "), o("A1"), c(". ")] + NUCLEO_EN + [o("X5"), c(". "), o("B1"), c(".")],')
troca('    "ESTATUTO_CURTO_PT_ASCII": [o("P1"), c(". ")] + NUCLEO_PT + [o("Q1", "alta"), c(".")],',
      '    "ESTATUTO_CURTO_PT_ASCII": [o("P1"), c(". ")] + NUCLEO_PT + [o("Y5"), c(". "), o("Q1", "alta"), c(".")],')
troca('FORMA = {"ESTATUTO_CURTO_EN": "ascii_en", "ESTATUTO_CURTO_PT_ASCII": "ascii_pt"}',
      'FORMA = {"ESTATUTO_CURTO_EN": "url<>+ascii_en", "ESTATUTO_CURTO_PT_ASCII": "url<>+ascii_pt"}')
# 4. os compactos levam o caminho; o ponteiro da régua
troca('    "VITRINE_ELO_EN_BAIXA": ([o("B1", "baixa")], None, "depois de «;» em inglês: cartao_en, regua_curta_en (as 8 partes), porta-texto do index.html, a regra abaixo dos filmes"),',
      '    "VITRINE_ELO_EN_BAIXA": ([o("B1", "baixa")], None, "depois de «;» em inglês: porta-texto do index.html e a regra abaixo dos filmes (a mesma página traz o cartão de Hubble, com as duas linhas e o caminho)"),\n'
      '    "VITRINE_REGUA_PONTEIRO_EN": ([o("C1", "baixa"), c(": "), o("Z1")], None, "regua_curta_en (o cabeçalho das 8 partes das seções) e cartao_en (selo-cartao.md, index.md), no lugar de «what nature decides is not proved»: ponteiro para o item que tem as duas linhas e o caminho (trava 2 da c1)"),')
troca('    "VITRINE_TLDR_NATURE_EN": ([o("X3", "baixa"), c(". "), o("X4"), c(". "), o("X1"), c(".")], None,',
      '    "VITRINE_TLDR_NATURE_EN": ([o("X3", "baixa"), c(". "), o("X4"), c(". "), o("X1"), c(". "), o("X5")], None,')
troca('    "VITRINE_ESTADO_TXT_EN": ([o("X3", "baixa"), c(". "), o("X4"), c(". "), o("X1"), c(".")], "ascii_en",',
      '    "VITRINE_ESTADO_TXT_EN": ([o("X3", "baixa"), c(". "), o("X4"), c(". "), o("X1"), c(". "), o("X5")], "ascii_en",')
troca('o("X3"), c(". "), o("X4"), c(".")], "html", "o texto do cartão «Hubble Constant» (no lugar de «Seal v391 · Phase 9 …»)"),',
      'o("X3"), c(". "), o("X4"), c(". "), o("X5"), c(".")], "html", "o texto do cartão «Hubble Constant» (no lugar de «Seal v391 · Phase 9 …»); a URL vira link"),')
troca('o("Y3"), c(". "), o("Y4"), c(".")], "html", "idem, PT"),',
      'o("Y3"), c(". "), o("Y4"), c(". "), o("Y5"), c(".")], "html", "idem, PT"),')
# 5. as formas mecânicas
troca('def html_mec(t):\n    assert "<" not in t and "&" not in t\n    return t.replace("β_TGL", "β<sub>TGL</sub>")\n',
      'def html_mec(t):\n    assert "<" not in t and "&" not in t\n'
      '    return t.replace("β_TGL", "β<sub>TGL</sub>").replace(URL_ESTADO, \'<a href="%s">ESTADO_ATUAL.md</a>\' % URL_ESTADO)\n')
troca('def formar(t, forma, tab):\n    if forma in ("ascii_en", "ascii_pt"):\n        t = ascii_mec(t, forma == "ascii_pt")\n',
      'def formar(t, forma, tab):\n'
      '    if forma and forma.startswith("url<>+"):   # a URL entre < > (autolink): o ponto final da frase não gruda nela\n'
      '        assert t.count(URL_ESTADO) == 1\n'
      '        t, forma = t.replace(URL_ESTADO, "<%s>" % URL_ESTADO), forma[len("url<>+"):]\n'
      '        tab.append({"tipo": "mapa_mecanico", "texto": "a URL entre < >"})\n'
      '    if forma in ("ascii_en", "ascii_pt"):\n        t = ascii_mec(t, forma == "ascii_pt")\n')
troca('        tab.append({"tipo": "mapa_mecanico", "texto": "HTML: β_TGL -> β<sub>TGL</sub>"})',
      '        tab.append({"tipo": "mapa_mecanico", "texto": "HTML: β_TGL -> β<sub>TGL</sub>; a URL do ESTADO_ATUAL -> link"})')
# 6. o controle dos dois lados do rótulo do cartão (trava 1), antes de gravar
troca('doc = {"schema": "iald.custodia.vitrine_ratificada/v1",',
      '# ---------------------------------------------------------------- trava 1 da c1: o rótulo do cartão só vale junto do texto (controle dos dois lados)\n'
      'sys.path.insert(0, str(CEN / "tools"))\n'
      'from custodia_g1 import h0dn as _H  # noqa: E402\n'
      'for _l in ("EN", "PT"):\n'
      '    _rot, _txt = textos["VITRINE_SITE_CARTAO_ROTULO_" + _l]["texto"], textos["VITRINE_SITE_CARTAO_TEXTO_" + _l]["texto"]\n'
      '    _sem = re.sub(r"<[^>]+>", "", _rot)\n'
      '    assert _H.f67("Hubble: " + _sem), "controle: o rótulo %s sozinho tinha de reprovar na F67 - PARAR" % _l\n'
      '    assert not _H.f67(_sem + " " + re.sub(r"<[^>]+>", "", _txt)), "o rótulo %s com o texto do cartão tinha de passar na F67 - PARAR" % _l\n'
      '    textos["VITRINE_SITE_CARTAO_ROTULO_" + _l]["so_vale_com"] = "VITRINE_SITE_CARTAO_TEXTO_" + _l\n'
      'print("trava 1: o rótulo sozinho reprova na F67; com o texto do cartão passa (EN e PT)")\n'
      'doc = {"schema": "iald.custodia.vitrine_ratificada/v1",')
bak = P.with_name(P.name + ".bak_%s_antes_das_travas_c1" % time.strftime("%Y%m%d_%H%M%S"))
bak.write_bytes(b)
assert bak.read_bytes() == b
n = s.encode("utf-8")
tmp = P.with_name(P.name + ".tmp")
tmp.write_bytes(n)
assert tmp.read_bytes() == n and len(n) > len(b)
tmp.replace(P)
compile(s, str(P), "exec")
print("aplicado: %d -> %d B | backup %s" % (len(b), len(n), bak.name))
