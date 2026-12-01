# -*- coding: utf-8 -*-
"""c1: the R13 checker tests: the record also says no forced end, no live process, the program's code 0; 18 accepted only with
the native server not restored; the line and the record must carry the same code."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_conferidor_R13_gerar.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('''    good_rec = {"rodada_id": rid, "candidato_sha256": sh(me), "rc_final_do_lancador": 0, "falha_terminal": [], "falha_interna": [],
                "stdout_sha256_sem_linha_do_lancador": sh(body_b)}''',
     '''    forced = list(forced)
    good_rec = {"rodada_id": rid, "candidato_sha256": sh(me), "rc_final_do_lancador": rc_rec, "falha_terminal": [], "falha_interna": [],
                "stdout_sha256_sem_linha_do_lancador": sh(body_b), "rc": prog_rc, "encerramentos_forcados": forced,
                "processos_vivos_no_job_ao_fim_do_programa": alive, "servidor_religado": religado}''')
once('''crlf=False):\'''', '''crlf=False, rc_rec=0, prog_rc=0, forced=(), alive=0, religado=True):\'''')
once('''        ("Z16 lancador 18 recusado", dict(rc_line=18), False, True),''',
     '''        ("F4 lancador 18 com servidor nao religado aceito", dict(rc_line=18, rc_rec=18, religado=False), True, True),
        ("F4 lancador 18 com servidor religado recusado", dict(rc_line=18, rc_rec=18, religado=True), True, False),
        ("F4 linha 18 e registro 0 recusado", dict(rc_line=18, rc_rec=0), True, False),
        ("F1 encerramento forcado recusado", dict(forced=[{"motivo": "x", "confirmado": True}]), True, False),
        ("F1 processo vivo ao fim do programa recusado", dict(alive=1), True, False),
        ("F1 codigo do programa 1 no registro recusado", dict(prog_rc=1), True, False),''')
once('''    r = ck(good, base, **kw)
    print(''', '''    r = ck(good, base, **kw)
    r[T] = next(v for k, v in r.items() if k.startswith("RITO_RC=0 e LANCADOR_RC=0"))
    r[R] = next(v for k, v in r.items() if k.startswith("registro desta rodada"))
    print(''')
once('''        ("Z16 lancador 19 recusado", dict(rc_line=19), False, True),''',
     '''        ("Z16 lancador 19 recusado (linha e registro tambem divergem)", dict(rc_line=19), False, False),''')
once('"testes_conferidor_R13.py"', '"testes_conferidor_R13b.py"')
once('print("testes do conferidor R13 prontos")', 'print("testes do conferidor R13b prontos")')
open(os.path.join(HERE, "testes_conferidor_R13b_gerar_final.py"), "w", encoding="utf-8").write(t)
print("gerador R13b escrito")
