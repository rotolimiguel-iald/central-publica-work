# -*- coding: utf-8 -*-
"""A ABA «Interface Um.py» na barra de navegação principal do site da TGL, por ordem do operador (26/11/2026, verbatim por bytes em
work\\cunhagens_13out\\OPERADOR_26nov_ja_mandei_a_bancada_e_o_app_para_o_codex_a_interface_pronta_vai_a_irma_o_site_tera_aba_interface_um_py_verbatim.txt,
sha256 b7a959d7d8fa7e41…): «o site precisa ter uma aba específica para Interface Um.py e a sessão irmã pode subir quando vc terminar».
O rótulo é dele, igual em todas as línguas (é nome: translate="no"); o destino é /um/, onde a edição web da Interface mora desde 22/11.
A barra não é gerada por script (os geradores remendam só as seções entre marcadores), então a entrada fica.

SEM --aplicar (o padrão): não toca o site; grava em work\\interface_aba_site_v415\\previa\\ as cópias remendadas de index.html e styles.css
e os diffs, para a revisão. COM --aplicar: backup de bytes dos dois arquivos do site e a troca (temporário -> conferir -> substituir).
A subida é à parte (E16 a E19), junto com a edição v415 da Interface, depois do de acordo da gerência c1. claude-site-custodia, 26/11/2026."""
import difflib
import hashlib
import os
import sys
import time
from pathlib import Path

SITE = Path(r"C:\IALD\Site\tgl\v3.0")
W = Path(r"C:\IALD\Central de Patentes\work\interface_aba_site_v415")
FALA = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out"
            r"\OPERADOR_26nov_ja_mandei_a_bancada_e_o_app_para_o_codex_a_interface_pronta_vai_a_irma_o_site_tera_aba_interface_um_py_verbatim.txt")
APLICAR = "--aplicar" in sys.argv

ANCORA_NAV = '<a href="#protocols" data-i18n="nav.protocols">Protocols</a>'
ABA = '<a href="um/" class="nav-interface" translate="no">Interface Um.py</a>'
# AO LADO (26/11/2026): o estilo vai DENTRO do index.html (um <style> antes de </head>), não no styles.css: o index.html está no conjunto
# esperado do ensaio (site.ESPERADOS) e o styles.css não; assim a guarda L10 do E17 não se alarga.
ANCORA_CSS = "</head>"
CSS = ("<style>/* AO LADO (26/11/2026, claude-site-custodia; ordem do operador): a aba «Interface Um.py» leva a uma página-programa (/um/), não "
       "a uma âncora: borda dourada fina para distinguir */\n"
       ".nav-links a.nav-interface{color:var(--gold);border:1px solid var(--gold);border-radius:999px;padding:.2rem .7rem;letter-spacing:.04em;"
       "text-transform:none}\n"
       ".nav-links a.nav-interface::after{display:none}\n"
       ".nav-links a.nav-interface:hover{background:rgba(200,168,78,.12)}</style>\n")


def sha(b):
    return hashlib.sha256(b).hexdigest()


if not sha(FALA.read_bytes()).startswith("b7a959d7d8fa7e41"):
    sys.exit("PARAR: a fala do operador não é a de 26/11 (sha256 diferente)")
saidas = {}
p = SITE / "index.html"
b = p.read_bytes()
eol = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8")
if ABA in s or ".nav-interface" in s:
    sys.exit("PARAR: o index.html já tem a aba")
for ancora in (ANCORA_NAV, ANCORA_CSS):
    if s.count(ancora) != 1:
        sys.exit("PARAR: a âncora %r não está uma vez no index.html (%d)" % (ancora, s.count(ancora)))
s2 = s.replace(ANCORA_NAV, ANCORA_NAV + ABA, 1).replace(ANCORA_CSS, CSS.replace("\n", eol) + ANCORA_CSS, 1)
saidas["index.html"] = (p, b, s2.encode("utf-8"))
(W / "previa").mkdir(parents=True, exist_ok=True)
for nome, (p, b, b2) in saidas.items():
    (W / "previa" / nome).write_bytes(b2)
    d = "".join(difflib.unified_diff(b.decode("utf-8").splitlines(True), b2.decode("utf-8").splitlines(True), "a/" + nome, "b/" + nome, n=0))
    (W / "previa" / (nome + ".diff")).write_text(d, encoding="utf-8")
    print(nome, len(b), "->", len(b2), "B | sha16", sha(b)[:16], "->", sha(b2)[:16])
if not APLICAR:
    print("MODO SECO: o site não foi tocado; prévia em", W / "previa")
    sys.exit(0)
ts = time.strftime("%Y%m%d_%H%M%S")
for nome, (p, b, b2) in saidas.items():
    bak = p.with_name(p.name + ".bak_aba_interface_" + ts)
    assert not bak.exists()
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b2)
    assert tmp.read_bytes() == b2
    os.replace(tmp, p)
    assert p.read_bytes() == b2
    print("aplicado:", p, "| backup", bak.name)
