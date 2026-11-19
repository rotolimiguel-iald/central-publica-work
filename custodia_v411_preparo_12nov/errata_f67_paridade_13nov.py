# -*- coding: utf-8 -*-
"""Errata pós-auditoria da v411 (13/11/2026, claude-site-custodia; autorizada pela gerência c1: «a paridade F67 só depois de um auditar limpo»).

A F67 da G1 (`tools/custodia_g1/h0dn.py`, `_GATILHO`) foi copiada da `runtime_h0dn_v411.py` do construtor na leitura de 12/11 (sha16
cfb06122e4568f05). A cadeia acrescentou depois (r1fix de 12/11 19:22; hoje sha16 f9dab163f5d5b7fe) o `\\$?` nos dois ramos do Z, para
casar o «$Z$ contra o nulo» do LaTeX (frases 27 e 28 do controle congelado GUARDA_FRASES_v411.json). A G1 não casava: a cópia ficou
mais frouxa que a cadeia. Esta errata copia o gatilho de hoje, com nota AO LADO no docstring; nada mais muda.

Backup de bytes; temporário; conferência byte a byte. Idempotente (se já aplicada, só confere). Uso: python -X utf8 <este>"""
import hashlib, os, re, sys, time
from pathlib import Path

ALVO = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\h0dn.py")
CADEIA = Path(r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v411\runtime_h0dn_v411.py")
STAMP = time.strftime("%Y%m%d_%H%M%S")

VELHO = ('_GATILHO = (r"prova(?:do|da)\\s+na\\s+natureza|proved\\s+in\\s+nature|PROVED_IN_NATURE|BETA_TGL_PRO|\\bprim[áa]rio\\b[^\\n]{0,160}?contra\\s+o\\s+nulo|"\n'
         '            r"\\bprimary\\b[^\\n]{0,160}?against\\s+the\\s+null|Z\\s+(?:do\\s+prim[áa]rio\\s+)?contra\\s+o\\s+nulo|Z\\s+(?:of\\s+the\\s+primary\\s+)?against\\s+the\\s+null")\n')
NOVO = ('# AO LADO (13/11/2026, claude-site-custodia, errata pós-auditoria da v411): os dois ramos do Z ganham o `\\$?` da cadeia de hoje\n'
        '# (runtime_h0dn_v411.py, sha16 f9dab163f5d5b7fe, r1fix de 12/11 19:22), para casar «$Z$ contra o nulo»; a cópia de 12/11 era da sha16\n'
        '# cfb06122e4568f05, sem ele. Antes: `Z\\s+` nos dois ramos (backup .bak_<data>_f67_paridade).\n'
        '_GATILHO = (r"prova(?:do|da)\\s+na\\s+natureza|proved\\s+in\\s+nature|PROVED_IN_NATURE|BETA_TGL_PRO|\\bprim[áa]rio\\b[^\\n]{0,160}?contra\\s+o\\s+nulo|"\n'
        '            r"\\bprimary\\b[^\\n]{0,160}?against\\s+the\\s+null|Z\\$?\\s+(?:do\\s+prim[áa]rio\\s+)?contra\\s+o\\s+nulo|Z\\$?\\s+(?:of\\s+the\\s+primary\\s+)?against\\s+the\\s+null")\n')
DOC_VELHO = "(sha16 cfb06122e4568f05\n    na leitura de 12/11), só a parte da F67:"
DOC_NOVO = ("(sha16 cfb06122e4568f05\n    na leitura de 12/11; AO LADO, 13/11: o gatilho foi recopiado da sha16 f9dab163f5d5b7fe, com o `\\$?` do Z), só a parte da F67:")


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


# o gatilho da cadeia de hoje, lido do arquivo (nunca de memória)
cad = CADEIA.read_text(encoding="utf-8")
m = re.search(r'gat_ = _re\.search\(r"(.*?)", seg_, _re\.I\)', cad)
assert m, "não achei o gatilho da F67 na cadeia - PARAR"
gat_cadeia = m.group(1)
print("cadeia:", CADEIA.name, "sha16", sha16(CADEIA.read_bytes()))

b = ALVO.read_bytes()
assert b"\r\n" not in b, "h0dn.py tinha LF; achei CRLF - PARAR"
t = b.decode("utf-8")
if NOVO in t and (DOC_NOVO in t or "com o cifrão opcional depois do Z), só a parte da F67:" in t):   # (o docstring foi consertado por errata_f67_docstring_13nov.py)
    print("já aplicada; só confiro")
else:
    assert t.count(VELHO) == 1, "o gatilho antigo não está exatamente uma vez - PARAR"
    assert t.count(DOC_VELHO) == 1, "a citação do docstring não está exatamente uma vez - PARAR"
    bak = ALVO.with_name(ALVO.name + ".bak_%s_f67_paridade" % STAMP)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    n = t.replace(VELHO, NOVO, 1).replace(DOC_VELHO, DOC_NOVO, 1).encode("utf-8")
    tmp = ALVO.with_name(ALVO.name + ".tmp_f67")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n
    os.replace(tmp, ALVO)
    assert ALVO.read_bytes() == n and len(n) > len(b)
    print("aplicada: %d -> %d B | backup %s (sha16 %s)" % (len(b), len(n), bak.name, sha16(b)))

# a paridade: o gatilho da G1, compilado, é a MESMA string da cadeia
sys.path.insert(0, str(ALVO.parent.parent))
import importlib
import custodia_g1.h0dn as h0dn
importlib.reload(h0dn)
assert h0dn._GATILHO == gat_cadeia, "o gatilho da G1 != o da cadeia - PARAR"
print("ok: _GATILHO da G1 == o da cadeia (%d caracteres) | h0dn.py sha16 %s" % (len(gat_cadeia), sha16(ALVO.read_bytes())))
