# -*- coding: utf-8 -*-
"""c1: the second half of the R13 launcher tests (the pre-review's findings): the third party's parecer bound to the approval
(F13), the program's own input check (F5), unreadable command lines (F10), one failed reading in the watch (F2), the end of
the tree confirmed only on a later attempt (F3), the earlier output put aside (F8), the last output without a line end (F11),
null job handles (F9). Applied to testes_R13.py after testes_R13_patch.py."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "testes_R13.py")
t = open(P, encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


# the run double: optionally a last line without a line end
once('''    def __init__(self, block, held=False):''', '''    NO_NL = False

    def __init__(self, block, held=False):''')
once('''        if not self.sent:
            self.sent = True
            return b"ok\\n"''', '''        if not self.sent:
            self.sent = True
            return b"ok" if Proc.NO_NL else b"ok\\n"''')
once("""          marker_fails=False, page_frozen_wrong=False):""",
     """          marker_fails=False, page_frozen_wrong=False, parecer="ok", probe="ok", cmdline_null=False, listen_fail_once=False,
          terminate_fail_count=0, old_stdout=False, no_newline=False):""")
# the frozen review folder, its manifest and the third party's parecer, with the names the launcher requires
once('''    mrev = os.path.join(d, "MANIFESTO_REV.json")''', '''    os.makedirs(os.path.join(d, "REVX"))
    mrev = os.path.join(d, "REVX", "MANIFESTO_REVX.json")''')
once('''    rev = {"aprovado": True, "candidato_sha256": sh(b"x"), "manifesto_rev": mrev, "manifesto_rev_sha256": shf(mrev),''',
     '''    par_p = os.path.join(d, "PARECER_CODEX_REVX.md" if parecer != "wrong_name" else "PARECER_CODEX_OUTRA.md")
    first = {"ok": "VEREDITO: APROVADO", "ressalvas": "VEREDITO: APROVADO_COM_RESSALVAS", "reprovado": "VEREDITO: REPROVADO"}.get(parecer, "VEREDITO: APROVADO")
    cand_line = "CANDIDATO: %s" % (sh(b"x") if parecer != "other_candidate" else "0" * 64)
    if parecer != "absent":
        open(par_p, "w", encoding="utf-8").write(first + "  \\n" + cand_line + "\\n\\ntexto\\n")
    rev = {"aprovado": True, "candidato_sha256": sh(b"x"), "manifesto_rev": mrev, "manifesto_rev_sha256": shf(mrev),
           "parecer": par_p, "parecer_sha256": shf(par_p) if os.path.exists(par_p) else None,''')
once('''        if "Win32_Process" in c:
            return (1, "ERRO") if win32_fails else (0, "#0")''', '''        if "Win32_Process" in c:
            return (1, "ERRO") if win32_fails else (0, "#0/1" if cmdline_null else "#0/0")''')
# the stop script goes through run_stop_script now; the GPU probe through run_in_job; the input check through inputs_probe
once('''    L.owners, L.ps, L.healthy, L.listening = owners, ps, (lambda: True), listening''', '''    def stop_script():
        s["script"] += 1
        if script_timeout:
            return None
        if s["phase"] == "run":
            s["respawn_stopped"] = True
        elif not pid_alive:
            s["on"] = False
        return 0

    s["listen_failed"] = False

    def listening2():
        if listen_fail_once and s["phase"] == "run" and not s["listen_failed"]:
            s["listen_failed"] = True
            return None
        return listening()

    L.run_stop_script = stop_script
    L.run_in_job = lambda cmd, cwd, timeout: 0
    L.inputs_probe = lambda: {"ok": (941, []), "differs": (941, ["casa:x"]), "none": None, "few": (0, [])}[probe]
    Proc.NO_NL = no_newline
    if old_stdout:
        open(os.path.join(run, "rodada_v414_stdout.txt"), "wb").write(b"antigo\\n")
    L.owners, L.ps, L.healthy, L.listening = owners, ps, (lambda: True), listening2''')
once('''    def j_terminate(job):
        if terminate_raises:
            raise OSError("simulado")
        if terminate_fails:''', '''    s["term_fails_left"] = terminate_fail_count

    def j_terminate(job):
        if terminate_raises:
            raise OSError("simulado")
        if s["term_fails_left"] > 0:
            s["term_fails_left"] -= 1
            s["linger"] = True
            return False
        if terminate_fails:''')
once('''    return rc, s["script"], tail, rcf, bound''', '''    LAST.update({"d": d, "run": run, "rec": rr})
    return rc, s["script"], tail, rcf, bound''')
once('''OK0 = ["RITO_RC=0", "LANCADOR_RC=0"]''', '''OK0 = ["RITO_RC=0", "LANCADOR_RC=0"]
LAST = {}''')
once('''    ("Z26_pagina_diferente_da_congelada_na_revisao", dict(page_frozen_wrong=True), (6, 0, None, None, None)),''',
     '''    ("Z26_pagina_diferente_da_congelada_na_revisao", dict(page_frozen_wrong=True), (6, 0, None, None, None)),
    ("F13_parecer_ausente", dict(parecer="absent"), (6, 0, None, None, None)),
    ("F13_parecer_reprovado", dict(parecer="reprovado"), (6, 0, None, None, None)),
    ("F13_parecer_de_outro_candidato", dict(parecer="other_candidate"), (6, 0, None, None, None)),
    ("F13_parecer_de_outra_revisao", dict(parecer="wrong_name"), (6, 0, None, None, None)),
    ("F13_parecer_aprovado_com_ressalvas_aceito", dict(parecer="ressalvas"), (0, 1, OK0, 0, True)),
    ("F5_sonda_das_entradas_acusa_diferenca", dict(probe="differs"), (9, 0, None, None, None)),
    ("F5_sonda_das_entradas_ilegivel", dict(probe="none"), (9, 0, None, None, None)),
    ("F5_sonda_conta_menos_que_o_manifesto", dict(probe="few"), (9, 0, None, None, None)),
    ("F10_linha_de_comando_de_python_ilegivel", dict(cmdline_null=True), (10, 0, None, None, None)),
    ("F2_uma_leitura_falha_na_vigilancia_e_lida_de_novo", dict(listen_fail_once=True, watch="none"), (0, 1, OK0, 0, True)),
    ("F3_fim_confirmado_na_segunda_tentativa", dict(watch="inconclusive", terminate_fail_count=1), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("F3_fim_confirmado_so_no_ciclo_seguinte_da_vigilancia", dict(watch="inconclusive", terminate_fail_count=2), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),
    ("F8_saida_anterior_posta_de_lado", dict(old_stdout=True), (0, 1, OK0, 0, True)),
    ("F11_ultima_saida_sem_quebra_de_linha", dict(no_newline=True), (0, 1, OK0, 0, True)),''')
once('''bad = 0
for name, kw, want in CASES:
    got = lcase(**kw)
    ok = got == want
    bad += not ok
    print("OK   " if ok else "FALHA", "lancador", name, got if ok else (got, "esperado", want))''',
     '''bad = 0
for name, kw, want in CASES:
    got = lcase(**kw)
    ok = got == want
    extra = ""
    if ok and name == "F8_saida_anterior_posta_de_lado":
        aside = [f for f in os.listdir(LAST["run"]) if f.startswith("rodada_v414_stdout.txt.anterior_")]
        ok = len(aside) == 1 and open(os.path.join(LAST["run"], aside[0]), "rb").read() == b"antigo\\n"
        extra = aside
    if ok and name == "F11_ultima_saida_sem_quebra_de_linha":
        b = open(os.path.join(LAST["run"], "rodada_v414_stdout.txt"), "rb").read()
        ok = b.startswith(b"ok\\nRITO_RC=0\\n")
        extra = b[:20]
    if ok and name.startswith("F3_"):
        extra = LAST["rec"].get("encerramentos_forcados")
        ok = bool(extra) and extra[-1].get("confirmado") is True
    if ok and name == "caminho_bom":
        ok = LAST["rec"].get("encerramentos_forcados") == [] and LAST["rec"].get("processos_vivos_no_job_ao_fim_do_programa") == 0
    bad += not ok
    print("OK   " if ok else "FALHA", "lancador", name, (got, extra) if ok else (got, "esperado", want, extra))''')
once('''# Z21 and Z20 directly''', '''# F9: a null job handle is refused before any call (it would read the caller's own job)
L = mod("f9")
unit("F9_job_nulo_le_None", L.job_active(None) is None and L.job_active(0) is None and L.job_terminate(0) is False and L.job_close(None) is False)
# F2: ps() turns a timeout or an OS error into a failed reading
L = mod("f2")
def _raise_timeout(*a, **k):
    raise __import__("subprocess").TimeoutExpired("powershell", 120)
L.subprocess = types.SimpleNamespace(run=_raise_timeout, TimeoutExpired=__import__("subprocess").TimeoutExpired)
unit("F2_ps_com_prazo_estourado_e_leitura_falha", L.ps("x") == (1, "ERRO") and L.listening() is None and L.owners() is None)
# Z21 and Z20 directly''')
# F3: when the job's end is not confirmed, the second attempt ends the program through its own handle: its code is then 1
once('''    ("Z17_estagnacao_com_terminate_falho_e_terminal", dict(stall=True, terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),''',
     '''    ("Z17_estagnacao_com_terminate_falho_e_terminal", dict(stall=True, terminate_fails=True), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),''')
once('''    ("Z17_terminate_falho_na_vigilancia", dict(watch="inconclusive", terminate_fails=True), (19, 1, ["RITO_RC=0", "LANCADOR_RC=19"], 19, True)),''',
     '''    ("Z17_terminate_falho_na_vigilancia", dict(watch="inconclusive", terminate_fails=True), (19, 1, ["RITO_RC=1", "LANCADOR_RC=19"], 19, True)),''')
open(P, "w", encoding="utf-8").write(t)
print("testes R13 (segunda metade) aplicados")
