# -*- coding: utf-8 -*-
"""Adapta os scripts do depósito Zenodo da v412 (work\\zenodo_v412_19nov) à v413, só nas constantes; cada troca tem de casar exatamente
uma vez (senão PARA). claude-site-custodia, 21/11/2026."""
import sys
from pathlib import Path

W12 = Path(r"C:\IALD\Central de Patentes\work\zenodo_v412_19nov")
W13 = Path(r"C:\IALD\Central de Patentes\work\zenodo_v413_21nov")
BS = "\\"


def adaptar(nome12, nome13, trocas):
    t = (W12 / nome12).read_text(encoding="utf-8")
    for a, b in trocas:
        n = t.count(a)
        if n != 1:
            sys.exit("%s: a troca %r casou %d vezes" % (nome12, a[:70], n))
        t = t.replace(a, b)
    (W13 / nome13).write_text(t, encoding="utf-8")
    resto = [ln.strip()[:110] for ln in t.splitlines() if ("v412" in ln or "24367035" in ln or "v411" in ln or "v409" in ln)]
    print("%s -> %s | linhas que ainda citam v409/v411/v412 (conferir à mão):" % (nome12, nome13))
    for r in resto:
        print("    ", r)


adaptar("registrar_zenodo_v412.py", "registrar_zenodo_v413.py", [
    ("depósito da v412 no Zenodo (10.5281/zenodo.24367035), feito pelo operador em 2026-11-19",
     "depósito da v413 no Zenodo (10.5281/zenodo.24417552), feito pelo operador em 2026-11-21"),
    ("work" + BS * 2 + "zenodo_v412_19nov" + BS * 2 + "OPERADOR_19nov_publicado_no_zenodo_v412_verbatim.txt",
     "work" + BS * 2 + "zenodo_v413_21nov" + BS * 2 + "OPERADOR_21nov_publicado_no_zenodo_atualize_tudo_v413_verbatim.txt"),
    ("Molde: work" + BS * 2 + "zenodo_v411_13nov" + BS * 2 + "registrar_zenodo_v411.py (commit do espelho «zenodo(v411)»), SEM a troca única do resumo que a v411 fez\n"
     "(o painel do H0DN já está no resumo desde a v411; nenhuma palavra nova). Custódia v412, claude-site-custodia.",
     "Molde: work" + BS * 2 + "zenodo_v412_19nov" + BS * 2 + "registrar_zenodo_v412.py (commit do espelho «zenodo(v412)»), só com as constantes da v413;\n"
     "nenhuma palavra nova. Custódia v413, claude-site-custodia."),
    ("(o depósito vira v412; o da v411 vira «versão anterior»; o da v409 passa a «anterior mais antiga»)",
     "(o depósito vira v413; o da v412 vira «versão anterior»; o da v411 passa a «anterior mais antiga»)"),
    ("zenodo_v412_19nov\")", "zenodo_v413_21nov\")"),
    ('REC = "24367035"\nDOI = "10.5281/zenodo.24367035"\nDATA = "2026-11-19"', 'REC = "24417552"\nDOI = "10.5281/zenodo.24417552"\nDATA = "2026-11-21"'),
    ('V, VANT = "v412", "v411"\nDOI_ANT = "10.5281/zenodo.24196546"\nDOI_ANT2, VANT2 = "10.5281/zenodo.24053883", "v409"',
     'V, VANT = "v413", "v412"\nDOI_ANT = "10.5281/zenodo.24367035"\nDOI_ANT2, VANT2 = "10.5281/zenodo.24196546", "v411"'),
    ('VERB = W / "OPERADOR_19nov_publicado_no_zenodo_v412_verbatim.txt"', 'VERB = W / "OPERADOR_21nov_publicado_no_zenodo_atualize_tudo_v413_verbatim.txt"'),
    ("# a v411 vira «versão anterior»; a v409 passa a «anterior mais antiga»", "# a v412 vira «versão anterior»; a v411 passa a «anterior mais antiga»"),
])

adaptar("regerar_superficies_v412.py", "regerar_superficies_v413.py", [
    ("depósito Zenodo da v412", "depósito Zenodo da v413"),
    ("a mesma da custódia v412). Molde: work" + BS * 2 + "zenodo_v411_13nov" + BS * 2 + "regerar_superficies_v411.py",
     "a mesma da custódia v413). Molde: work" + BS * 2 + "zenodo_v412_19nov" + BS * 2 + "regerar_superficies_v412.py"),
    ('versao="v412"', 'versao="v413"'),
    ("work" + BS + "custodia_v412_19nov", "work" + BS + "custodia_v413_preparo_20nov"),
])
