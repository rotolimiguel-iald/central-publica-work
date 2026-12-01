# -*- coding: utf-8 -*-
"""Testes da custodia sobre a ORDEM 010 (HEAD 2256cf2): host, formas extras de caminho, telemetria com leitor (c8ad2b8 x HEAD), custo.
So pastas descartaveis do scratchpad; caminhos protegidos so se resolvem; processos so os criados aqui."""
import ctypes
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
UI = Path(r"C:\IALD\um_interface")
AQUI = Path(__file__).resolve().parent
T = Path(tempfile.mkdtemp(prefix="t010-", dir=AQUI)).resolve()
ok, falhas = 0, []


def confere(nome, cond, det=""):
    global ok
    if cond:
        ok += 1
    else:
        falhas.append("%s :: %s" % (nome, det))


def curto(p):
    b = ctypes.create_unicode_buffer(1024)
    return b.value if ctypes.windll.kernel32.GetShortPathNameW(p, b, 1024) else p


REAIS = (r"C:\IALD\Artigo\Haja_Luz", r"C:\IALD\Artigo\the_boundary", r"C:\IALD\Site")
MAUS = [r"\\localhost\c$\IALD\Site\tgl", r"\\127.0.0.1\c$\IALD\Site\tgl", r"C:\IALD\Site.\tgl", "C:\\IALD\\Site \\tgl",
        r"\\?\C:\IALD\Site\tgl", r"\\.\C:\IALD\Site", r"c:\iald\site\novo\fundo", r"C:\IALD\um_interface\..\Site\x",
        r"C:\IALD\Site::$INDEX_ALLOCATION", r"C:relativo", r"\IALD\Site"] + [curto(p) + r"\nao_existe" for p in REAIS]

sys.path.insert(0, str(UI / "native"))
import um_host  # noqa: E402
um_host.BUNDLED = UI
for p in MAUS:
    try:
        r = um_host.safe_work_directory(Path(p))
        confere("host recusa " + p, False, str(r))
    except (RuntimeError, OSError):
        confere("host recusa " + p, True)
try:
    um_host.safe_work_directory(T / "trabalho")
    confere("host aceita pasta comum", True)
except Exception as e:
    confere("host aceita pasta comum", False, repr(e))

prog = """const {physicalRunPath}=await import('file:///C:/IALD/um_interface/scripts/run-isolation.mjs');
const [bom,...maus]=process.argv.slice(1);const out={aceitos:[],bom:null,ms:[]};
for(const p of maus){try{physicalRunPath('t',p);out.aceitos.push(p)}catch{}}
try{for(let i=0;i<5;i++){const t=performance.now();physicalRunPath('t',bom);out.ms.push(Math.round(performance.now()-t))}out.bom=true}catch(e){out.bom=e.message}
console.log(JSON.stringify(out));"""
r = subprocess.run(["node", "--input-type=module", "-e", prog, "--", str(T / "trabalho"), *MAUS], capture_output=True, text=True, encoding="utf-8")
import json  # noqa: E402
d = json.loads(r.stdout) if r.stdout.strip() else {"aceitos": [r.stderr[-300:]], "bom": None, "ms": []}
confere("ponte recusa as %d formas" % len(MAUS), not d["aceitos"], d["aceitos"])
confere("ponte aceita pasta comum", d["bom"] is True, d["bom"])
print("custo de physicalRunPath (ms):", d["ms"])


def rodada(rot, scripts, rc):
    run = T / ("run_%s_%d" % (rot, rc))
    run.mkdir()
    (run / "filho.py").write_text("import time,sys\ntime.sleep(8)\nsys.exit(%d)\n" % rc, encoding="utf-8")
    py = UI / "native" / "runtime" / "python-rito-v413" / "Scripts" / "python.exe"
    p = subprocess.Popen([str(py), "-E", "-s", "-B", "-X", "utf8", str(scripts / "run-guard.py"), str(os.getpid()), str(run / "filho.py")],
                         cwd=run, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    t0 = time.time()
    while not (run / "telemetry.json").exists() and time.time() - t0 < 15 and p.poll() is None:
        time.sleep(0.1)
    if not (run / "telemetry.json").exists():
        return "sem telemetria", {}
    time.sleep(0.5)
    with open(run / "telemetry.json", "rb"):
        try:
            saida = p.wait(timeout=45)
        except subprocess.TimeoutExpired:
            p.kill()
            saida = "prazo"
    pend = run / "telemetry-pending.json"
    return saida, json.loads(pend.read_text(encoding="utf-8")) if pend.exists() else {}


velho = T / "c8ad2b8"
velho.mkdir()
for n in ("run-guard.py", "run_telemetry.py"):
    (velho / n).write_bytes(subprocess.run(["git", "-C", str(UI), "show", "c8ad2b8:scripts/" + n], capture_output=True, check=True).stdout)
rv, _ = rodada("velho", velho, 0)
confere("controle: o codigo velho troca o rc 0", rv != 0, rv)
print("controle c8ad2b8, filho rc 0 -> guarda rc", rv)
for rc in (0, 7):
    rn, reg = rodada("novo", UI / "scripts", rc)
    confere("rc %d preservado com leitor aberto" % rc, rn == rc, rn)
    confere("erro de amostragem contado (rc %d)" % rc, reg.get("sampleErrors", 0) > 0, reg)
    print("HEAD, filho rc %d -> guarda rc %s | sampleErrors %s | amostras %s | final %s" % (rc, rn, reg.get("sampleErrors"), reg.get("samples"), reg.get("finalSample")))

time.sleep(1)
shutil.rmtree(T, ignore_errors=True)
print("%d passaram | %d falharam" % (ok, len(falhas)))
for f in falhas:
    print("  FALHA", f)
sys.exit(1 if falhas else 0)
