# -*- coding: utf-8 -*-
r"""14/12/2026 (claude-site-custodia, custódia v417): os consertos dos achados MÉDIOS da revisão independente (fluxo
revisao-ferramentas-custodia-v417, três revisores e céticos) no pacote custodia_g1. Troca exata (cada padrão uma vez), fim de linha do arquivo
respeitado, backup de bytes antes; sem --aplicar, só confere.
  textos.py   — os moldes (ENTROU_EN, NOTA, ARCO_EN, ARCO_PT) deixam de despejar a lista inteira e de contar a biblioteca de terceiros como
                módulo da casa; o plural de «1 arquivo».
  central.py  — _ja_c4: a medição prévia reprovada não vale como marca, MAS se a pedra já está no runner (C6) quem mede é a pedra: versões
                históricas com medição prévia reprovada no disco não voltam a FALTA.
  site.py     — o recibo do E18 passa a dizer quantos arquivos não foram reenviados (iguais no docroot), com aviso no fim da execução.
  memorias.py — a frase «SITE no ar: SUBIDA VERIFICADA» leva a ressalva quando a subida teve arquivo não reenviado."""
import ast
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
G = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1")
APLICAR = "--aplicar" in sys.argv

TROCAS = [
    # ------------------------------------------------------------------ textos.py
    ("textos.py",
     '        partes.append(("%d arquivos da biblioteca de terceiros %s" if pt else "%d files of the third-party library %s") % (n, nome))\n',
     '        partes.append(("%d arquivo%s da biblioteca de terceiros %s" if pt else "%d file%s of the third-party library %s") % (n, "" if n == 1 else "s", nome))\n'),
    ("textos.py",
     '    mods = [_base(m) for m in F["kernel"]["modulos_novos"]]\n    nmod = len(mods)\n',
     '    # AO LADO (14/12/2026, revisão independente da custódia v417): `mods` e `nmod` contam só os módulos DA CASA; os moldes escrevem a lista com\n'
     '    # teto (lista_de_modulos), e a biblioteca de terceiros entra contada à parte. Era: mods = [_base(m) for m in F["kernel"]["modulos_novos"]]\n'
     '    mods = [_base(m) for m in modulos_da_casa_e_de_terceiros(F["kernel"]["modulos_novos"])[0]]\n    nmod = len(mods)\n'),
    ("textos.py",
     '% ((tit_en or v.upper()), nmod, _plural(nmod, "", "s"), ", ".join("`%s`" % x for x in mods), nb, _plural(nb, "", "s"), grupos or "-",',
     '% ((tit_en or v.upper()), nmod, _plural(nmod, "", "s"), lista_de_modulos(F["kernel"]["modulos_novos"], fmt="`%s`", lingua="en"), nb, _plural(nb, "", "s"), grupos or "-",'),
    ("textos.py",
     'fontes_desc = "the new stones (%s), the KH-N1 coverage of %s%s" % (", ".join(mods) or "none", v,',
     'fontes_desc = "the new stones (%s), the KH-N1 coverage of %s%s" % (lista_de_modulos(F["kernel"]["modulos_novos"], lingua="en") or "none", v,'),
    ("textos.py",
     '              % (nmod, _plural(nmod, "", "s"), ", ".join(mods), nb, teor, termos))\n',
     '              % (nmod, _plural(nmod, "", "s"), lista_de_modulos(F["kernel"]["modulos_novos"], lingua="en"), nb, teor, termos))\n'),
    ("textos.py",
     '          % (nmod, _plural(nmod, "", "s"), _plural(nmod, "", "s"), ", ".join(mods), nb, teor, termos))\n',
     '          % (nmod, _plural(nmod, "", "s"), _plural(nmod, "", "s"), lista_de_modulos(F["kernel"]["modulos_novos"], lingua="pt"), nb, teor, termos))\n'),
    # ------------------------------------------------------------------ central.py
    ("central.py",
     '''    pm = ctx.trabalho_da_versao("medicao_%s_contra_%s.json" % (ctx.versao, ctx.anterior_cofre))
    if pm:
        try:
            passou = util.ler_json(pm).get("pass") is True
        except (OSError, FalhaLeitura):
            return falta("a medição gravada não se lê: medir de novo")
        if not passou:
            return falta("a medição gravada reprovou (pass != True): medir de novo")
        return aplicado("medição gravada")
''',
     '''    # AO LADO do ao lado (14/12/2026, achado da revisão independente): com a pedra já no runner (C6), quem mede é a pedra (C7), e a medição prévia
    # reprovada que ficou no disco não devolve FALTA: sem isto, as versões históricas com medição prévia reprovada (v400, v406, v410, v411, v412,
    # v415, v416) deixavam de ter o plano completo.
    pm = ctx.trabalho_da_versao("medicao_%s_contra_%s.json" % (ctx.versao, ctx.anterior_cofre))
    if pm:
        try:
            d = util.ler_json(pm)
            passou = isinstance(d, dict) and d.get("pass") is True
        except (OSError, FalhaLeitura):
            passou = None
        if passou:
            return aplicado("medição gravada")
        if _runner_tem_pedra(ctx):
            return aplicado("a pedra do runner já lê o cofre (C6); a medição prévia gravada %s, e quem mede é a pedra" % ("reprovou" if passou is False else "não se lê"))
        return falta("a medição gravada %s: medir de novo" % ("reprovou (pass != True)" if passou is False else "não se lê"))
'''),
    # ------------------------------------------------------------------ site.py
    ("site.py",
     '''    return dict({"veredito": "SUBIDA VERIFICADA" if verificada else "NADA A SUBIR: o ar já era igual ao manifesto (comparado por HTTP, sha256 de cada arquivo)",
                 "ensaio_da_guarda": ens.name, "ensaio_refeito_no_e18": refeito}, **guarda)
''',
     '''    # AO LADO (14/12/2026, achado da revisão independente da custódia v417): quando o subir_site.py não reenvia arquivos (HEAD 200 com o tamanho
    # local, GET caído por transporte, bytes do docroot iguais), o aviso ficava só no RELATORIO.md; o recibo e o fim da execução passam a dizê-lo.
    mnr = RE_NAO_REENVIADOS.search(r["saida"])
    nao_reenviados = int(mnr.group(1)) if mnr else 0
    if nao_reenviados:
        ctx.aviso("E18: %d arquivo(s) não foram reenviados nem relidos por HTTP nesta subida (iguais no docroot; o GET caiu por transporte): ver a seção 2 do relatório da subida" % nao_reenviados)
    return dict({"veredito": "SUBIDA VERIFICADA" if verificada else "NADA A SUBIR: o ar já era igual ao manifesto (comparado por HTTP, sha256 de cada arquivo)",
                 "ensaio_da_guarda": ens.name, "ensaio_refeito_no_e18": refeito, "nao_reenviados_iguais_no_docroot": nao_reenviados}, **guarda)
'''),
    ("site.py",
     'MAX_ENSAIOS = 8          # quantos ensaios (do mais novo) se examinam na versão corrente\n',
     'MAX_ENSAIOS = 8          # quantos ensaios (do mais novo) se examinam na versão corrente\n'
     '# AO LADO (14/12/2026): o aviso que o subir_site.py escreve no veredito quando não reenvia arquivos iguais no docroot (o texto é o dele)\n'
     'RE_NAO_REENVIADOS = re.compile(r"AVISO MEDIDO \\(14/12/2026\\): (\\d+) arquivo\\(s\\) NAO reenviado\\(s\\)")\n'),
    # ------------------------------------------------------------------ memorias.py
    ("memorias.py",
     '''        return "SITE no ar: SUBIDA VERIFICADA (%s); leitor de IA R1 passa (%s)." % (
            ("subida %s" % ms.group(1)) if ms else a.detalhe[:80], ("%s, %s" % (ml.group(1), ml.group(2))) if ml else b.detalhe[:80])
''',
     '''        # AO LADO (14/12/2026, achado da revisão independente da custódia v417): a ressalva dos arquivos não reenviados acompanha a frase
        ressalva = ""
        if ms:
            from .site import RE_NAO_REENVIADOS
            try:
                mnr = RE_NAO_REENVIADOS.search(util.ler_texto(ctx.c.BANC / "subidas" / ms.group(1) / "RELATORIO.md", "replace"))
            except (OSError, FalhaLeitura):
                mnr = None
            if mnr:
                ressalva = (" Ressalva: %s arquivo(s) não foram reenviados nem relidos por HTTP nessa subida (o HEAD respondeu 200 com o tamanho local, o GET "
                            "caiu por transporte, e os bytes do docroot são iguais aos locais)." % mnr.group(1))
        return "SITE no ar: SUBIDA VERIFICADA (%s); leitor de IA R1 passa (%s).%s" % (
            ("subida %s" % ms.group(1)) if ms else a.detalhe[:80], ("%s, %s" % (ml.group(1), ml.group(2))) if ml else b.detalhe[:80], ressalva)
'''),
]

textos, brutos, eols, falhas = {}, {}, {}, []
for nome, velho, novo in TROCAS:
    p = G / nome
    if p not in textos:
        brutos[p] = p.read_bytes()
        eols[p] = "\r\n" if brutos[p].count(b"\r\n") > brutos[p].count(b"\n") // 2 else "\n"
        textos[p] = brutos[p].decode("utf-8").replace("\r\n", "\n")
    t = textos[p]
    if novo in t:
        print("já aplicado: %s · %r" % (nome, velho.strip()[:60]))
        continue
    n = t.count(velho)
    if n != 1:
        falhas.append("%s: o padrão aparece %d vez(es): %r" % (nome, n, velho.strip()[:90]))
        continue
    textos[p] = t.replace(velho, novo)
    print("pode trocar: %s · %r" % (nome, velho.strip()[:60]))
for p, t in textos.items():
    try:
        ast.parse(t)
    except SyntaxError as e:
        falhas.append("%s: o resultado não é Python válido: %s" % (p.name, e))
if falhas:
    raise SystemExit("PARAR, nada foi escrito:\n  " + "\n  ".join(falhas))
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
ts = time.strftime("%Y%m%d_%H%M%S")
for p, t in textos.items():
    b = t.replace("\n", eols[p]).encode("utf-8")
    if brutos[p] == b:
        continue
    bak = p.with_name(p.name + ".bak_%s_achados_da_revisao_v417" % ts)
    bak.write_bytes(brutos[p])
    assert bak.read_bytes() == brutos[p]
    tmp = p.with_name(p.name + ".tmp_remendo")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    print("escrito: %s (%d bytes; backup %s)" % (p.name, len(b), bak.name))
print("APLICADO")
