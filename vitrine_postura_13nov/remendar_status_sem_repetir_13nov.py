# -*- coding: utf-8 -*-
"""readme_pinado.py, b_status_h0dn (13/11/2026, claude-site-custodia): a linha do estatuto que o operador ratificou (CANDIDATOS_v3, bloco
README_ESTATUTO_TOPO) vai de «none failed.» direto a «The one link that was pending…» e diz a creditação no fim. O gerador mantinha, antes do
encaixe, «Not yet accredited: CONFIRMED is accreditation, the one refused word.», que passaria a sair duas vezes. Quando o texto que entra já
diz «CONFIRMED is accreditation», a frase do gerador sai junto com o trecho velho. Backup de bytes; troca contada. Uso: python -X utf8 <este>"""
import hashlib, time
from pathlib import Path

P = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\readme_pinado.py")
b = P.read_bytes()
s = b.decode("utf-8")
MARCA = "(13/11/2026, o estatuto sem repetir)"
if MARCA in s:
    print("já aplicado")
else:
    a = '    return _trocar(s, velho, C.v("h0dn.readme.status_5sigma"), "b_status")\n'
    n = ('    novo = C.v("h0dn.readme.status_5sigma")\n'
         '    # ' + MARCA + ': o texto ratificado em 13/11 já diz a creditação («Creditation is not ours to give: CONFIRMED is accreditation…»);\n'
         '    # a frase do gerador que a dizia logo antes sai junto, e a linha sai como o operador a ratificou. Um texto que não a diga mantém a frase do gerador.\n'
         '    if "CONFIRMED is accreditation" in novo:\n'
         '        velho = "Not yet accredited: CONFIRMED is accreditation, the one refused word. " + velho\n'
         '    return _trocar(s, velho, novo, "b_status")\n')
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, n)
    compile(s, str(P), "exec")
    nb = s.encode("utf-8")
    bak = P.with_name(P.name + ".bak_%s_status" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = P.with_name(P.name + ".tmp_st")
    tmp.write_bytes(nb)
    assert tmp.read_bytes() == nb and len(nb) > len(b)
    tmp.replace(P)
    print("readme_pinado.py %d -> %d B | novo sha16 %s" % (len(b), len(nb), hashlib.sha256(nb).hexdigest()[:16]))
