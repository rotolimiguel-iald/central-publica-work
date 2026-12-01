# -*- coding: utf-8 -*-
"""c1: build the R13 checker tests from the R4 checker part: the launcher's line carries the run id; the record is selected
by it and pins the stdout without that line (Z19)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "testes_R4.py"), encoding="utf-8").read()
head = src[:src.index("# ---------------- rehearsal")]
part = src[src.index("# ---------------- checker tests"):]


def once(t, a, b):
    assert t.count(a) == 1, (a[:80], t.count(a))
    return t.replace(a, b)


part = once(part, "def ck(core_run, core_base, verify_ok=True):", 'def ck(core_run, core_base, verify_ok=True, rc_line=0, rid="a" * 32, recs="ok", body="ok\\nRITO_RC=0\\n", crlf=False):')
part = once(part, '    open(os.path.join(run, "rodada_v414_stdout.txt"), "w").write("RITO_RC=0")',
            '''    body_b = (body.replace("\\n", "\\r\\n") if crlf else body).encode()
    last_b = ("LANCADOR_RC=%s RODADA_ID=%s\\n" % (rc_line, rid)).encode() if rc_line is not None else b""
    open(os.path.join(run, "rodada_v414_stdout.txt"), "wb").write(body_b + last_b)''')
part = once(part, '''    lines = CK.split("\\n")''', '''    good_rec = {"rodada_id": rid, "candidato_sha256": sh(me), "rc_final_do_lancador": 0, "falha_terminal": [], "falha_interna": [],
                "stdout_sha256_sem_linha_do_lancador": sh(body_b)}
    if recs == "ok":
        json.dump(good_rec, open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "later_19_other_run":     # an old record of another run, with a later-sorting name and code 19
        json.dump(good_rec, open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
        json.dump(dict(good_rec, rodada_id="f" * 32, rc_final_do_lancador=19), open(os.path.join(w, "RODADA_v414_%s.json" % ("f" * 32)), "w"))
    elif recs == "only_old_0":            # only another run's record, with 0: it must not satisfy this run
        json.dump(dict(good_rec, rodada_id="b" * 32), open(os.path.join(w, "RODADA_v414_%s.json" % ("b" * 32)), "w"))
    elif recs == "string_rc":
        json.dump(dict(good_rec, rc_final_do_lancador="0"), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "bool_rc":
        json.dump(dict(good_rec, rc_final_do_lancador=False), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "log_changed":
        json.dump(dict(good_rec, stdout_sha256_sem_linha_do_lancador="0" * 64), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "descendants":
        json.dump(dict(good_rec, descendentes_vivos_depois_do_programa=1), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    elif recs == "internal":
        json.dump(dict(good_rec, falha_interna=["x"]), open(os.path.join(w, "RODADA_v414_%s.json" % rid), "w"))
    lines = CK.split("\\n")''')
part += '''
T = "RITO_RC=0 e LANCADOR_RC=0 nas duas ultimas linhas (o codigo efetivo, depois da vigilancia e da restauracao)"
R = "registro desta rodada (pelo ID do log): este candidato, codigo final inteiro 0, sem falha, e o hash do log sem a linha do lancador"
for name, kw, want_t, want_r in (
        ("Z19 caminho bom", dict(), True, True),
        ("Z19 quebras CRLF no corpo", dict(crlf=True), True, True),
        ("Z19 registro antigo de outra rodada, nome posterior e codigo 19, nao reprova", dict(recs="later_19_other_run"), True, True),
        ("Z19 so' registro de outra rodada com 0 nao satisfaz", dict(recs="only_old_0"), True, False),
        ("Z19 codigo como texto recusado", dict(recs="string_rc"), True, False),
        ("Z19 codigo booleano recusado", dict(recs="bool_rc"), True, False),
        ("Z19 log diferente do pinado recusado", dict(recs="log_changed"), True, False),
        ("Z19 falha interna recusada", dict(recs="internal"), True, False),
        ("Z22 descendente vivo depois do programa recusado", dict(recs="descendants"), True, False),
        ("Z16 lancador 18 recusado", dict(rc_line=18), False, True),
        ("Z16 lancador 19 recusado", dict(rc_line=19), False, True),
        ("Z16 sem a linha do lancador recusado", dict(rc_line=None), False, False),
        ("Z16 programa 1 recusado", dict(body="ok\\nRITO_RC=1\\n"), False, True)):
    r = ck(good, base, **kw)
    print("OK   " if (r[T] == want_t and r[R] == want_r) else "FALHA", "conferidor", name, (r[T], r[R]))
'''
open(os.path.join(HERE, "testes_conferidor_R13.py"), "w", encoding="utf-8").write(head + "\n" + part)
print("testes do conferidor R13 prontos")
