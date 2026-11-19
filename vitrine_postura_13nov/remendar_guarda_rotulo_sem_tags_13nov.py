# -*- coding: utf-8 -*-
"""h0dn.py, a guarda do rótulo (13/11/2026): o rótulo do cartão leva marcação de HTML em volta das letras gregas (a classe do rótulo é em caixa
alta, e σ viraria Σ); a cabeça em prosa passa a ser procurada no texto SEM as marcas. Backup de bytes; trocas contadas."""
import hashlib, time
from pathlib import Path

P = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\h0dn.py")
b = P.read_bytes()
s = b.decode("utf-8")
MARCA = "sobre o texto SEM as marcas de HTML"
if MARCA in s:
    print("já aplicado")
else:
    pares = [
        ('_RX_CABECA_PROSA = re.compile(r"(?:β|beta)(?:<sub>|_)TGL(?:</sub>)?\\s+(?:proved\\s+in\\s+nature|provad[oa]\\s+na\\s+natureza)", re.I)\n',
         '_RX_CABECA_PROSA = re.compile(r"(?:β|beta)_?\\s?TGL\\s+(?:proved\\s+in\\s+nature|provad[oa]\\s+na\\s+natureza)", re.I)   # ' + MARCA + '\n'
         '_sem_tags = lambda t: re.sub(r"<[^>]+>", "", t)\n'),
        ('        if _RX_CABECA_PROSA.search(ln):\n', '        if _RX_CABECA_PROSA.search(_sem_tags(ln)):\n'),
        ('            if not _RX_CABECA_PROSA.search(val):\n', '            if not _RX_CABECA_PROSA.search(_sem_tags(val)):\n'),
    ]
    for velho, novo in pares:
        assert s.count(velho) == 1, (s.count(velho), velho[:80])
        s = s.replace(velho, novo)
    compile(s, str(P), "exec")
    n = s.encode("utf-8")
    bak = P.with_name(P.name + ".bak_%s_guarda_tags" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = P.with_name(P.name + ".tmp_gt")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n and len(n) > len(b)
    tmp.replace(P)
    print("h0dn.py %d -> %d B | novo sha16 %s" % (len(b), len(n), hashlib.sha256(n).hexdigest()[:16]))
