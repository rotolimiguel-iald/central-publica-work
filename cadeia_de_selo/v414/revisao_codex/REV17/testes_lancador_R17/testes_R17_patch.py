# -*- coding: utf-8 -*-
"""c1: launcher tests of round R17, applied to testes_R16.py, written to testes_R17.py: the reader still draining after the
program and its job are gone is not held output, and output really held outside the job is 19 after the quiet interval (Z50);
the relaunch keeps the caller's directory, makes the request absolute and never writes to the caller's console (Z47, Z48)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R16.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R16 (no relaunch in the doubles, PID with name and executable, atomic write retry; from R15)',
     '"""c1: launcher tests of round R17 (draining reader, held outside, relaunch directory and console; from R16)')
# Proc modes: the program gone, the job empty; the reader drains lines for 3 s (drain) or gets nothing for 3 s (outside)
once('''    def readline(self):
        if getattr(self, "external", False) and self.sent:''', '''    def readline(self):
        mode = getattr(self, "mode", None)
        if mode == "drain" and self.sent:
            self.drained = getattr(self, "drained", 0) + 1
            if self.drained <= 10:
                REAL_SLEEP(0.3)
                return b"linha\\n"
            self.ended = True
            return b""
        if mode == "outside" and self.sent:
            REAL_SLEEP(3)
            self.ended = True
            return b""
        if getattr(self, "external", False) and self.sent:''')
once("""          raise_count_once=False, pid_reused=False, stop_raises=False):""",
     """          raise_count_once=False, pid_reused=False, stop_raises=False, mode=None):""")
once('''        if external_holder:
            p.external = True
        return p''', '''        if external_holder:
            p.external = True
        if mode:
            p.mode, p.held, p.block = mode, True, False
        return p''')
once('''        if pr.held:
            return 0 if pr.killed.is_set() else 1''', '''        if getattr(pr, "mode", None):
            return 0                     # nothing of the job is alive
        if pr.held:
            return 0 if pr.killed.is_set() else 1''')
once('''    if grace_now:
        L.PARENT_GRACE_S = -1
        L.HELD_AFTER_END_S = -1''', '''    if grace_now:
        L.PARENT_GRACE_S = -1
        L.HELD_AFTER_END_S = -1
        L.HELD_OUTSIDE_QUIET_S = 1''')
once('''    ("Z43_script_de_parada_interrompido_fica_pendente_e_nao_religa", dict(stop_raises=True), (19, 1, None, 19, None)),''',
     '''    ("Z43_script_de_parada_interrompido_fica_pendente_e_nao_religa", dict(stop_raises=True), (19, 1, None, 19, None)),
    ("Z50_leitor_ainda_drenando_depois_do_programa_nao_e_saida_presa", dict(mode="drain", grace_now=True), (0, 1, OK0, 0, True)),
    ("Z50_saida_presa_fora_do_job_e_19_depois_do_intervalo_quieto", dict(mode="outside", grace_now=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),''')
once('''# F3: a passing sharing violation on the final rename is retried; a lasting one still fails''',
     '''# Z47 + Z48: the relaunch, with a double for Popen: the caller's directory, an absolute request path, and no console write
L = mod("z47")
seen = {}
L.subprocess = types.SimpleNamespace(Popen=lambda args, **k: seen.update(args=args, cwd=k.get("cwd")) or types.SimpleNamespace(pid=999),
                                     DEVNULL=None, STDOUT=None)
class _NoWrite:
    wrote = []
    def write(self, s):
        _NoWrite.wrote.append(s)
        raise OSError("console bloqueado (simulado)")
    def flush(self):
        _NoWrite.wrote.append("flush")
        raise OSError("console bloqueado (simulado)")
argv0, out0 = sys.argv, sys.stdout
sys.argv, sys.stdout = ["rodada_v414.py", "--revisao", "pedido_relativo.json"], _NoWrite()
try:
    r = L.relaunch_detached()
finally:
    sys.argv, sys.stdout = argv0, out0
req = seen.get("args", [])
unit("Z47_relancamento_mantem_a_pasta_do_chamador_e_o_pedido_absoluto",
     seen.get("cwd") == os.getcwd() and req[-2:] == ["--revisao", os.path.abspath("pedido_relativo.json")], (seen.get("cwd"), req[-2:]))
unit("Z48_o_chamador_nao_escreve_no_console_herdado", r == 30 and _NoWrite.wrote == [], (r, _NoWrite.wrote))
# F3: a passing sharing violation on the final rename is retried; a lasting one still fails''')
open(os.path.join(HERE, "testes_R17.py"), "w", encoding="utf-8").write(t)
print("testes R17 prontos")
