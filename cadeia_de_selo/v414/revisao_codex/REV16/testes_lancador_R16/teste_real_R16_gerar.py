# -*- coding: utf-8 -*-
"""c1: the R16 real test from the R15 one: the console cases run as the detached launcher does (the environment marker set);
a new case calls a copy of the launcher as from a session and checks that the caller exits with 30 at once while the detached
launcher goes on by itself (its own log line); pid_alive with a name and an executable on this test's own process."""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, "teste_real_R15.py"), encoding="utf-8").read()


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a))
    t = t.replace(a, b)


once('"""c1: the R15 helpers on the real machine', '"""c1: the R16 helpers on the real machine')
once('L = types.ModuleType("lanc_real15")\nL.__file__ = os.path.join(HERE, "lanc_real15.py")',
     'L = types.ModuleType("lanc_real16")\nL.__file__ = os.path.join(HERE, "lanc_real16.py")')
once('d = tempfile.mkdtemp(prefix="emjob_teste15_", dir=HERE)', 'd = tempfile.mkdtemp(prefix="emjob_teste16_", dir=HERE)')
once('c = tempfile.mkdtemp(prefix="saida15_", dir=HERE)', 'c = tempfile.mkdtemp(prefix="saida16_", dir=HERE)')
once('''q = subprocess.Popen([sys.executable, "-X", "utf8", os.path.join(c, "rodada_v414.py"), "--revisao", os.path.join(c, "nao_existe.json")],
                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=c)''',
     '''ENV_D = dict(os.environ, RODADA_V414_DESPRENDIDA="1")       # the detached launcher itself
q = subprocess.Popen([sys.executable, "-X", "utf8", os.path.join(c, "rodada_v414.py"), "--revisao", os.path.join(c, "nao_existe.json")],
                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=c, env=ENV_D)''')
once('''q = subprocess.run([sys.executable, "-X", "utf8", os.path.join(c, "rodada_v414.py"), "--revisao", os.path.join(c, "nao_existe.json")],
                   capture_output=True, cwd=c, timeout=300)''',
     '''q = subprocess.run([sys.executable, "-X", "utf8", os.path.join(c, "rodada_v414.py"), "--revisao", os.path.join(c, "nao_existe.json")],
                   capture_output=True, cwd=c, timeout=300, env=ENV_D)''')
once('''print("falhas:", bad)''', '''# F1: called as from a session, the launcher relaunches itself detached and the caller exits with 30 at once
e2 = tempfile.mkdtemp(prefix="desprende16_", dir=HERE)
for n in ("CANDIDATO_v414.json", "MANIFESTO_DADO_DA_RODADA_v414.json"):
    shutil.copyfile(os.path.join(V, n), os.path.join(e2, n))
open(os.path.join(e2, "rodada_v414.py"), "w", encoding="utf-8").write(SRC.replace('RUN = r"C:\\\\t\\\\k414c\\\\rodada"', 'RUN = r"%s"' % os.path.join(e2, "rodada")))
env_s = {k: v for k, v in os.environ.items() if k != "RODADA_V414_DESPRENDIDA"}
t0 = time.time()
q = subprocess.run([sys.executable, "-X", "utf8", os.path.join(e2, "rodada_v414.py"), "--revisao", os.path.join(e2, "nao_existe.json")],
                   capture_output=True, cwd=e2, timeout=120, env=env_s)
dt = time.time() - t0
logp = os.path.join(e2, "rodada_v414_lancador.log")
seen = ""
for _ in range(60):
    seen = open(logp, encoding="utf-8").read() if os.path.exists(logp) else ""
    if "launcher failed before the run record" in seen:
        break
    time.sleep(1)
cons = [f for f in os.listdir(e2) if f.startswith("rodada_v414_lancador_console_")]
ok("chamado da sessao, o lancador se relanca desprendido e o chamador sai na hora com 30", q.returncode == 30 and dt < 30
   and "relaunched detached" in seen, (q.returncode, round(dt, 1)))
ok("o lancador desprendido segue sozinho: a sua propria linha no log e o seu console em arquivo",
   "launcher failed before the run record" in seen and len(cons) == 1, cons)
# F2: pid_alive with a name and an executable, on this test's own process
me = os.getpid()
ok("pid_alive com o nome e o executavel deste processo: vivo", L.pid_alive(me, 60, "python", sys.executable) is True)
ok("pid_alive com outro nome: o mesmo PID conta como saido (PID reaproveitado)", L.pid_alive(me, 60, "llama-server", sys.executable) is False)
print("falhas:", bad)''')
open(os.path.join(HERE, "teste_real_R16.py"), "w", encoding="utf-8").write(t)
print("teste real R16 pronto")
