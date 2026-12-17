# -*- coding: utf-8 -*-
r"""ERRATA da custódia v417 (14/12/2026, claude-site-custodia, em nome próprio): a frase «partes de até 80.000 bytes» vale para o CONTEÚDO de
cada parte da LEITURA/, não para o arquivo (medido: 151 dos 293 arquivos parte_*.md passam de 80.000 bytes; o maior tem 81.215; cada parte leva
um cabeçalho). Achado da revisão independente de 14/12 (fluxo revisao-ferramentas-custodia-v417), sustentado pelo cético. Troca exata nos três
geradores (cada padrão uma vez; fim de linha respeitado; backup de bytes); sem --aplicar, só confere. NÃO aplicar enquanto o C18 roda."""
import ast
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
G1 = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1")
BANC = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools")

TROCAS = [
    (G1 / "leitura_ia.py",
     '"(every part ≤ %s bytes): the **modules**',
     '"(every part carries ≤ %s bytes of content, after a short header): the **modules**'),
    (G1 / "leitura_ia.py",
     '"≤ %s bytes, cut at line breaks, with its byte range and the sha256 of the source) or given its **route**.',
     '"carries ≤ %s bytes of content, cut at line breaks, after a short header with its byte range and the sha256 of the source) or given its **route**.'),
    (G1 / "leitura_ia.py",
     '        "parte_max_bytes": PARTE_MAX,\n',
     '        "parte_max_bytes": PARTE_MAX,\n'
     '        "parte_max_bytes_conta": "o conteúdo da parte, sem o cabeçalho: nas partes cortadas de uma fonte, os bytes da fonte; nas listas geradas, a soma dos blocos (content only, header excluded)",   # errata de 14/12/2026 (custódia v417)\n'),
    (BANC / "gerar_llms_site.py",
     "em partes de ate 80.000 bytes cortadas nas quebras de linha (a concatenacao e' a fonte, byte a byte)",
     "em partes de ate 80.000 bytes de conteudo, cortadas nas quebras de linha (cada parte traz um cabecalho curto; a concatenacao dos conteudos e' a fonte, byte a byte)"),
    (BANC / "gerar_read_brief.py",
     "every large file whole or in parts of at most 80,000 bytes, cut at line breaks",
     "every large file whole or in parts of at most 80,000 bytes of content, cut at line breaks (each part starts with a short header; the contents, concatenated, are the source byte for byte)"),
    (BANC / "gerar_read_brief.py",
     "in material written before the factorization are the OLD NAME of the same coupling",
     "in material written before the factorization (and in old variable names kept in code) are the OLD NAME of the same coupling"),
]

textos, brutos, eols, falhas = {}, {}, {}, []
for p, velho, novo in TROCAS:
    if p not in textos:
        brutos[p] = p.read_bytes()
        eols[p] = "\r\n" if brutos[p].count(b"\r\n") > brutos[p].count(b"\n") // 2 else "\n"
        textos[p] = brutos[p].decode("utf-8").replace("\r\n", "\n")
    t = textos[p]
    if novo in t:
        print("já aplicado: %s · %r" % (p.name, velho.strip()[:60]))
        continue
    n = t.count(velho)
    if n != 1:
        falhas.append("%s: o padrão aparece %d vez(es): %r" % (p.name, n, velho.strip()[:90]))
        continue
    textos[p] = t.replace(velho, novo)
    print("pode trocar: %s · %r" % (p.name, velho.strip()[:60]))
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
    bak = p.with_name(p.name + ".bak_%s_errata_partes_80000" % ts)
    bak.write_bytes(brutos[p])
    assert bak.read_bytes() == brutos[p]
    tmp = p.with_name(p.name + ".tmp_remendo")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    print("escrito: %s (%d bytes; backup %s)" % (p.name, len(b), bak.name))
print("APLICADO")
