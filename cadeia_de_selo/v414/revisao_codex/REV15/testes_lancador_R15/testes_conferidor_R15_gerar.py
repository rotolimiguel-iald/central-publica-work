# -*- coding: utf-8 -*-
"""c1: the R15 checker tests (Z42): the base seal must be the one pinned at the launch (the run record carries its sha256)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_conferidor_R14_gerar_final.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('''                "processos_vivos_no_job_ao_fim_do_programa": alive, "servidor_religado": religado}''',
     '''                "processos_vivos_no_job_ao_fim_do_programa": alive, "servidor_religado": religado,
                "selo_v413_sha256": sh(open(os.path.join(nos, "um_absoluto_selo.json"), "rb").read()) if seal_pin_ok else "0" * 64}''')
once('''crlf=False, rc_rec=0, prog_rc=0, forced=(), alive=0, religado=True):''',
     '''crlf=False, rc_rec=0, prog_rc=0, forced=(), alive=0, religado=True, seal_pin_ok=True):''')
once('''    r[R] = next(v for k, v in r.items() if k.startswith("registro desta rodada"))''',
     '''    r[R] = next(v for k, v in r.items() if k.startswith("registro desta rodada"))
    SP = next((v for k, v in r.items() if k.startswith("selo-base e' o pinado no lancamento")), None)
    if name.startswith("Z42"):
        print("OK   " if SP is False else "FALHA", "conferidor", name, SP)
        continue
    if SP is not True and kw.get("recs", "ok") != "only_old_0" and kw.get("rc_line", 0) is not None:
        print("FALHA", "conferidor", name, "selo-base", SP)   # with this run's record present, the base seal must check
        continue''')
once('''        ("Z35 contagem de vivos 0.0 recusada", dict(alive=0.0), True, False),''',
     '''        ("Z35 contagem de vivos 0.0 recusada", dict(alive=0.0), True, False),
        ("Z42 selo-base diferente do pinado no lancamento recusado", dict(seal_pin_ok=False), True, True),''')
once('"testes_conferidor_R14.py"', '"testes_conferidor_R15.py"')
once('print("testes do conferidor R14 prontos")', 'print("testes do conferidor R15 prontos")')
open(os.path.join(HERE, "testes_conferidor_R15_gerar_final.py"), "w", encoding="utf-8").write(t)
print("gerador R15 escrito")
