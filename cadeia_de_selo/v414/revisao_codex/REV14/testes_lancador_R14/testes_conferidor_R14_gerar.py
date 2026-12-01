# -*- coding: utf-8 -*-
"""c1: the R14 checker tests (Z35): False is not 0 for the program's code and the counts."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_conferidor_R13b_gerar_final.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('''        ("F1 codigo do programa 1 no registro recusado", dict(prog_rc=1), True, False),''',
     '''        ("F1 codigo do programa 1 no registro recusado", dict(prog_rc=1), True, False),
        ("Z35 codigo do programa False recusado", dict(prog_rc=False), True, False),
        ("Z35 contagem de vivos False recusada", dict(alive=False), True, False),
        ("Z35 contagem de vivos 0.0 recusada", dict(alive=0.0), True, False),''')
once('"testes_conferidor_R13b.py"', '"testes_conferidor_R14.py"')
once('''open(os.path.join(HERE, "testes_conferidor_R14.py"), "w", encoding="utf-8")''',
     '''CKL = 'CK = rd(os.path.join(V, "conferir_pos_rodada_v414.py")).decode("utf-8").replace("\\\\r\\\\n", "\\\\n")'
assert part.count(CKL) == 1, part.count(CKL)
part = part.replace(CKL, CKL + '\\nprint("fonte testada:", os.path.join(V, "conferir_pos_rodada_v414.py"), "sha256", '
                    'hashlib.sha256(rd(os.path.join(V, "conferir_pos_rodada_v414.py"))).hexdigest())')
open(os.path.join(HERE, "testes_conferidor_R14.py"), "w", encoding="utf-8")''')
once('print("testes do conferidor R13b prontos")', 'print("testes do conferidor R14 prontos")')
open(os.path.join(HERE, "testes_conferidor_R14_gerar_final.py"), "w", encoding="utf-8").write(t)
print("gerador R14 escrito")
