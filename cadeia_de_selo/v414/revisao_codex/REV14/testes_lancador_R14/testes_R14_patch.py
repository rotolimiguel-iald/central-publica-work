# -*- coding: utf-8 -*-
"""c1: launcher tests of round R14, applied to testes_R13.py (after testes_R13_patch.py and testes_R13b_patch.py), written to
testes_R14.py: the server control between the watch and the closing (Z27), one retry state for an exception in the watch
(Z29), an unreadable count read again (Z32), nvidia-smi's return code (Z33), the parecer strictly after the manifest (Z31),
the v413 seal pinned by the frozen manifest (Z34); the doubles take the time limits the queries now pass."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "testes_R13.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


once('"""c1: launcher tests of round R13 (exit apart from EOF, confirmed log line, lock, atomic marker, pinned TeX; from R12)',
     '"""c1: launcher tests of round R14 (server control, watch retry, recount, nvidia-smi, parecer order, pinned seal; from R13)')
# the doubles take the time limits
once('''    def owners():
        ph = s["phase"]''', '''    def owners(*a, **k):
        ph = s["phase"]''')
once('''    def listening():
        ph = s["phase"]''', '''    def listening(*a, **k):
        ph = s["phase"]''')
once('''    def listening2():''', '''    def listening2(*a, **k):''')
once('''    L.servers = lambda: 1 if (s["on"] and s["phase"] in ("pre", "start")) else 0''',
     '''    L.servers = lambda *a, **k: 1 if (s["on"] and s["phase"] in ("pre", "start")) else 0''')
once("""          terminate_fail_count=0, old_stdout=False, no_newline=False):""",
     """          terminate_fail_count=0, old_stdout=False, no_newline=False, slow_restop=False, count_none_once=False, nvsmi_rc=0,
          same_mtime=False, no_seal_pin=False):""")
# the frozen manifest pins the v413 seal
once('''    json.dump({"candidato_sha256": sh(b"x"), "arquivos": dict({n: shf(os.path.join(d, n)) for n in L.CHAIN}, **pages)}, open(mrev, "w"))''',
     '''    json.dump(dict({"candidato_sha256": sh(b"x"), "arquivos": dict({n: shf(os.path.join(d, n)) for n in L.CHAIN}, **pages)},
                   **({} if no_seal_pin else {"selo_v413_sha256": "a" * 64})), open(mrev, "w"))''')
# the parecer strictly after the manifest (or at the same instant, for the refusal case)
once('''    if parecer != "absent":
        open(par_p, "w", encoding="utf-8").write(first + "  \\n" + cand_line + "\\n\\ntexto\\n")''',
     '''    if parecer != "absent":
        open(par_p, "w", encoding="utf-8").write(first + "  \\n" + cand_line + "\\n\\ntexto\\n")
        mt = os.path.getmtime(mrev)
        os.utime(par_p, (mt if same_mtime else mt + 1, mt if same_mtime else mt + 1))''')
# nvidia-smi's return code
once('''        return types.SimpleNamespace(returncode=0, stdout=b"30000\\n")''',
     '''        if isinstance(cmd, list) and cmd and cmd[0] == "nvidia-smi":
            return types.SimpleNamespace(returncode=nvsmi_rc, stdout=b"30000\\n")
        return types.SimpleNamespace(returncode=0, stdout=b"30000\\n")''')
# Z27: the restop holds the server control while the program ends; the closing must wait for it before restarting
once('''    def stop_script():
        s["script"] += 1''', '''    s["events"] = []

    def stop_script():
        s["script"] += 1
        if slow_restop and s["phase"] == "run":
            s["events"].append("restop_started")
            s["proc"].release.set()       # the program ends while the restop is in progress
            REAL_SLEEP(2)
            s["events"].append("restop_ended")''')
once('''        if "Start-ScheduledTask" in c:
            s["phase"] = "start"
            return 0, ""''', '''        if "Start-ScheduledTask" in c:
            s["phase"] = "start"
            s["events"].append("restart")
            return 0, ""''')
once('''    def readline(self):
        if not self.sent:''', '''    def readline(self):
        if getattr(self, "release", None) is not None and self.sent:
            self.release.wait(10)
            self.ended = True
            return b""
        if not self.sent:''')
once('''    def popen2(*a, **k):
        p = popen(*a, **k)
        p.wait = wait_then_linger
        return p''', '''    def popen2(*a, **k):
        p = popen(*a, **k)
        p.wait = wait_then_linger
        if slow_restop:
            p.release, p.block = threading.Event(), False
        return p''')
# Z32: the first count after the program is unreadable, the second reads 0
once('''    def j_active(job):
        pr = s["proc"]
        if pr is None:
            return 0''', '''    s["none_once"] = count_none_once

    def j_active(job):
        pr = s["proc"]
        if pr is None:
            return 0
        if s["none_once"] and pr.poll() is not None:
            s["none_once"] = False
            return None''')
once('''    LAST.update({"d": d, "run": run, "rec": rr})''', '''    LAST.update({"d": d, "run": run, "rec": rr, "events": s["events"]})''')
once('''    ("F11_ultima_saida_sem_quebra_de_linha", dict(no_newline=True), (0, 1, OK0, 0, True)),''',
     '''    ("F11_ultima_saida_sem_quebra_de_linha", dict(no_newline=True), (0, 1, OK0, 0, True)),
    ("Z27_fechamento_espera_a_vigilancia_antes_de_religar", dict(watch="came_back", slow_restop=True), (0, 2, OK0, 0, True)),
    ("Z29_excecao_na_vigilancia_tenta_de_novo_ate_confirmar", dict(watch="exception", terminate_fail_count=2), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("Z32_contagem_ilegivel_uma_vez_e_relida", dict(count_none_once=True), (0, 1, OK0, 0, True)),
    ("Z33_nvidia_smi_com_retorno_de_erro", dict(nvsmi_rc=1), (16, 1, None, 16, None)),
    ("Z31_parecer_com_a_mesma_hora_do_manifesto", dict(same_mtime=True), (6, 0, None, None, None)),
    ("Z34_manifesto_sem_o_selo_v413", dict(no_seal_pin=True), (6, 0, None, None, None)),''')
once('''    if ok and name.startswith("F3_"):''', '''    if ok and name.startswith("Z27_"):
        ev = LAST["events"]
        ok = "restop_ended" in ev and "restart" in ev and ev.index("restop_ended") < ev.index("restart")
        extra = ev
    if ok and name.startswith("Z29_"):
        extra = LAST["rec"].get("encerramentos_forcados")
        ok = len(extra) >= 2 and extra[0].get("confirmado") is False and extra[-1].get("confirmado") is True
    if ok and name.startswith("Z32_"):
        extra = (LAST["rec"].get("encerramentos_forcados"), LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa"))
        ok = extra == ([], 0)
    if ok and name.startswith("F3_"):''')
# Z26/Z34 unit: the seal must be the pinned v413 seal of the reviewed base
once('''json.dump({"sha256": {"um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))''',
     '''json.dump({"um_version": "v413", "sha256": {"um.py": "b" * 64, "um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
L.SEAL.update({"sha256": shf(os.path.join(dz, "um_absoluto_selo.json")), "base": "b" * 64})''')
once('''unit("Z26_tex_igual_ao_pino_aceito", L.pinned_bytes("um_absoluto_pt.tex") == b"A")''',
     '''unit("Z26_tex_igual_ao_pino_aceito", L.pinned_bytes("um_absoluto_pt.tex") == b"A")
L.SEAL["sha256"] = "0" * 64
unit("Z34_selo_diferente_do_pinado_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None)
json.dump({"um_version": "v412", "sha256": {"um.py": "b" * 64, "um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
L.SEAL["sha256"] = shf(os.path.join(dz, "um_absoluto_selo.json"))
unit("Z34_selo_de_outra_versao_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None)
json.dump({"um_version": "v413", "sha256": {"um.py": "c" * 64, "um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
L.SEAL["sha256"] = shf(os.path.join(dz, "um_absoluto_selo.json"))
unit("Z34_selo_de_outra_base_recusado", L.pinned_bytes("um_absoluto_pt.tex") is None)
json.dump({"um_version": "v413", "sha256": {"um.py": "b" * 64, "um_absoluto_pt.tex": sh(b"A")}}, open(os.path.join(dz, "um_absoluto_selo.json"), "w"))
L.SEAL["sha256"] = shf(os.path.join(dz, "um_absoluto_selo.json"))''')
once('''    json.dump({"sha256": sh(b"x"), "lake_manifest_sha256": MANIFEST_SHA if manifest_ok else "0" * 64}, open(os.path.join(d, "CANDIDATO_v414.json"), "w"))''',
     '''    json.dump({"sha256": sh(b"x"), "base_sha256": "b" * 64, "lake_manifest_sha256": MANIFEST_SHA if manifest_ok else "0" * 64},
              open(os.path.join(d, "CANDIDATO_v414.json"), "w"))''')
# F2 (second pre-review): a console host counted in the job just after the program ends is given a moment, not forced
once("""          same_mtime=False, no_seal_pin=False):""", """          same_mtime=False, no_seal_pin=False, host_reads=0):""")
once('''    s["none_once"] = count_none_once
''', '''    s["none_once"] = count_none_once
    s["host_reads"] = host_reads
''')
once('''        if s["none_once"] and pr.poll() is not None:
            s["none_once"] = False
            return None''', '''        if s["none_once"] and pr.poll() is not None:
            s["none_once"] = False
            return None
        if s["host_reads"] > 0 and pr.poll() is not None and not pr.held:
            s["host_reads"] -= 1
            return 1''')
once('''    ("Z34_manifesto_sem_o_selo_v413", dict(no_seal_pin=True), (6, 0, None, None, None)),''',
     '''    ("Z34_manifesto_sem_o_selo_v413", dict(no_seal_pin=True), (6, 0, None, None, None)),
    ("F2b_hospedeiro_de_console_no_job_logo_depois_do_fim_nao_e_forcado", dict(host_reads=2), (0, 1, OK0, 0, True)),''')
once('''    if ok and name.startswith("Z32_"):''', '''    if ok and name.startswith("F2b_"):
        extra = (LAST["rec"].get("encerramentos_forcados"), LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa"))
        ok = extra == ([], 0)
    if ok and name.startswith("Z32_"):''')
once('''    L.threading = types.SimpleNamespace(Event=Ev, Thread=threading.Thread)''',
     '''    L.threading = types.SimpleNamespace(Event=Ev, Thread=threading.Thread, Lock=threading.Lock)''')
open(os.path.join(HERE, "testes_R14.py"), "w", encoding="utf-8").write(t)
print("testes R14 prontos")
