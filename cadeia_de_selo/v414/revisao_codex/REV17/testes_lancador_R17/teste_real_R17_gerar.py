# -*- coding: utf-8 -*-
"""c1: the R17 real test from the R16 one: an interruption between the helper's creation and its entry into the job ends the
helper through its own handle and never runs the command (Z49); a relative request path from another directory is looked up
by the detached launcher in the caller's directory (Z47)."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R16.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R16 helpers on the real machine', '"""c1: the R17 helpers on the real machine')
once('L = types.ModuleType("lanc_real16")\nL.__file__ = os.path.join(HERE, "lanc_real16.py")',
     'L = types.ModuleType("lanc_real17")\nL.__file__ = os.path.join(HERE, "lanc_real17.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste16_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste17_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida16_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida17_", dir=HERE)')
once('e2 = tempfile.mkdtemp(prefix="desprende16_", dir=HERE)', 'e2 = tempfile.mkdtemp(prefix="desprende17_", dir=HERE)')
once('''print("falhas:", bad)''', '''# Z49: interrupted between the helper's creation and its entry into the job
marca2 = os.path.join(d, "marca2.txt")
escreve2 = os.path.join(d, "escreve2.py")
open(escreve2, "w").write("open(%r, 'w').write('rodou')\\n" % marca2)
made = []
real_popen = L.subprocess.Popen
def popen_capture(*a, **k):
    p_ = real_popen(*a, **k)
    made.append(p_)
    return p_
def assign_interrupted(job, proc):
    raise KeyboardInterrupt("simulado entre a criacao e a entrada no job")
L.subprocess = types.SimpleNamespace(**{k: getattr(subprocess, k) for k in dir(subprocess) if not k.startswith("_")})
L.subprocess.Popen = popen_capture
real_assign = L.job_assign
L.job_assign = assign_interrupted
raised = False
try:
    L.run_in_job([sys.executable, escreve2], d, 60)
except KeyboardInterrupt:
    raised = True
finally:
    L.job_assign, L.subprocess = real_assign, subprocess
time.sleep(1)
ok("interrompido antes de entrar no job: a interrupcao segue, o auxiliar saiu pelo proprio handle e o comando nao rodou",
   raised and len(made) == 1 and made[0].poll() is not None and not os.path.exists(marca2),
   (raised, made[0].poll() if made else None, os.path.exists(marca2)))
# Z47: a relative request path from another directory, looked up by the detached launcher in the caller's directory
sub = os.path.join(e2, "outra_pasta")
os.makedirs(sub, exist_ok=True)
open(os.path.join(sub, "pedido_relativo.json"), "w").write("{")   # malformed: found in the caller's directory -> a JSON error, not a missing file
q = subprocess.run([sys.executable, "-X", "utf8", os.path.join(e2, "rodada_v414.py"), "--revisao", "pedido_relativo.json"],
                   capture_output=True, cwd=sub, timeout=120, env=env_s)
want = os.path.join(sub, "pedido_relativo.json")
seen2 = ""
for _ in range(60):
    seen2 = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
    if seen2.count("launcher failed before the run record") >= 2:
        break
    time.sleep(1)
last_fail = [x for x in seen2.splitlines() if "launcher failed before the run record" in x][-1:]
ok("pedido relativo de outra pasta: o lancador desprendido o procura na pasta do chamador",
   q.returncode == 30 and bool(last_fail) and "JSONDecodeError" in last_fail[0], (q.returncode, last_fail[0][-160:] if last_fail else None))
print("falhas:", bad)''')
open(os.path.join(HERE, "teste_real_R17.py"), "w", encoding="utf-8").write(t)
print("teste real R17 pronto")
