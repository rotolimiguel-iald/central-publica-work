# -*- coding: utf-8 -*-
"""h0dn.py, docstring de `numeros_fora_do_registro` (13/11/2026): o verificador do delta notou que três limites da regra não estavam ditos
na docstring (só em comentário ou em lugar nenhum). Só texto de documentação; nenhum comportamento muda. Backup de bytes; troca contada."""
import hashlib, time
from pathlib import Path

P = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\h0dn.py")
b = P.read_bytes()
s = b.decode("utf-8")
a = ('    Limite dito: um número errado que coincida com OUTRA folha do registro passa; o quase-acerto dos oito números do teste segue pego acima."""\n')
n = ('    LIMITES DITOS (o que esta regra NÃO pega): (1) um número errado que coincida com OUTRA folha do registro passa (o quase-acerto dos oito\n'
     '    números do teste segue pego acima, no `conferir_bloco`); (2) a perda do SINAL passa («0.61» sem o menos: a regra compara o módulo, e o\n'
     '    «± 0,81» publicado tem o mesmo módulo do −0,81 das Cefeidas livres); (3) um decimal de TRÊS casas com parte inteira de 1 a 3 dígitos\n'
     '    diferente de zero é lido como milhar agrupado e não é conferido (74.372 errado passa); (4) a regra só vale no texto que NOMEIA o teste\n'
     '    (H0DN ou BG1): parágrafo de outro teste, que também passa pelo `conferir_bloco`, fica fora. Achados do verificador distinto e do\n'
     '    verificador do delta (13/11/2026)."""\n')
if n in s:
    print("já aplicado")
else:
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, n)
    compile(s, str(P), "exec")
    nb = s.encode("utf-8")
    bak = P.with_name(P.name + ".bak_%s_docstring_limites" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    tmp = P.with_name(P.name + ".tmp_dl")
    tmp.write_bytes(nb)
    assert tmp.read_bytes() == nb
    tmp.replace(P)
    print("h0dn.py %d -> %d B | novo sha16 %s" % (len(b), len(nb), hashlib.sha256(nb).hexdigest()[:16]))
