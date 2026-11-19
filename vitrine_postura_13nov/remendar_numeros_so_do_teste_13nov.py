# -*- coding: utf-8 -*-
"""h0dn.py, a regra dos números (M9), 13/11/2026: a primeira rodada com a regra ligada PAROU no `textos.construir` por um parágrafo de OUTRO
teste (PARAGRAFO_README_v397, da Fase 9 V2: 5,73; 2,14; 0,14), que também passa pelo `conferir_bloco`. A regra «nenhum número fora do
registro» é dos textos que APRESENTAM o teste H0DN × BG1: passa a valer só no texto que nomeia o teste (H0DN ou BG1). Medido antes de ligar:
os 28 marcadores do handoff da v411 e os 48 textos ratificados não têm órfão. Backup de bytes; troca contada."""
import hashlib, time
from pathlib import Path

P = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\h0dn.py")
b = P.read_bytes()
s = b.decode("utf-8")
MARCA = "só no texto que nomeia o teste"
if MARCA in s:
    print("já aplicado")
else:
    a = ('    import math as _math\n'
         '    refs = [r for r in (V.get("folhas") or ()) if r != 0]\n'
         '    if not refs:\n'
         '        return []\n')
    n = ('    import math as _math\n'
         '    # (13/11/2026, mais tarde) ' + MARCA + ' (H0DN ou BG1): o `conferir_bloco` também lê parágrafos de outros testes (a Fase 9 V2, o D1…),\n'
         '    # cujos números não são deste registro; a primeira rodada com a regra ligada parou num deles (PARAGRAFO_README_v397)\n'
         '    if not re.search(r"H0DN|BG1", texto):\n'
         '        return []\n'
         '    refs = [r for r in (V.get("folhas") or ()) if r != 0]\n'
         '    if not refs:\n'
         '        return []\n')
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, n)
    compile(s, str(P), "exec")
    nb = s.encode("utf-8")
    bak = P.with_name(P.name + ".bak_%s_numeros_teste" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    tmp = P.with_name(P.name + ".tmp_nt")
    tmp.write_bytes(nb)
    assert tmp.read_bytes() == nb
    tmp.replace(P)
    print("h0dn.py %d -> %d B | novo sha16 %s" % (len(b), len(nb), hashlib.sha256(nb).hexdigest()[:16]))
