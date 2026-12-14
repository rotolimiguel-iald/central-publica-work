# -*- coding: utf-8 -*-
"""Regenera, no espelho the_boundary, a LEITURA/ e o README como índice singular (13/12/2026, claude-site-custodia; ordem do operador por bytes,
sha16 ce16443033c56c9c), pelo mesmo laço do E08 da G1, restrito ao espelho (os geradores do site ficam para a custódia seguinte), e roda as
verificações do E09 (verificar_portas, guarda_do_selo) e as do README e da LEITURA. Não faz commit nem push."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
G1 = CEN / "tools" / "custodia_g1"
TPL = TB / "tools" / "readme_pinado" / "readme_template.md"


def rodar(cmd, cwd, rotulo, exigir=True):
    r = subprocess.run(cmd, cwd=str(cwd), capture_output=True)
    out = (r.stdout + r.stderr).decode("utf-8", "replace")
    if exigir and r.returncode != 0:
        raise SystemExit("PARAR em %s (rc %s):\n%s" % (rotulo, r.returncode, "\n".join(out.strip().splitlines()[-12:])))
    return r.returncode, out


def sha16(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


def git_add():
    rodar(["git", "-c", "core.quotepath=off", "-C", str(TB), "add", "-A"], TB, "git add -A")


def portas(rot="gerar_portas.py"):
    rodar([PY, "-X", "utf8", "tools/gerar_portas.py"], TB, rot)


def readme():
    rodar([PY, "-X", "utf8", str(G1 / "primordial.py"), "--saida", str(TB), "--nos", str(NOS), "--espelho", str(TB)], CEN, "primordial.py")
    rodar([PY, "-X", "utf8", str(G1 / "readme_pinado.py"), "--gerar", "--primordial", str(TB / "PRIMORDIAL.json"), "--template", str(TPL),
           "--partes", str(TPL.parent / "readme_partes"), "--saida", str(TB), "--nos", str(NOS), "--espelho", str(TB)], CEN, "readme_pinado.py --gerar")


def assinatura():
    h = hashlib.sha256()
    for p in [TB / "README.md", TB / "llms.txt", TB / "TUNEL.json", TB / "PORTA.json", TB / "PORTA.md", TB / "LEITURA" / "LEITURA.json"]:
        t = p.read_bytes().decode("utf-8", "replace")
        t = re.sub(r"\d{4}-\d\d-\d\d(T[\d:]+Z)?", "<D>", t)
        h.update(p.name.encode("utf-8") + b"\0" + t.encode("utf-8"))
    return h.hexdigest()[:16]


ant = None
for i in range(1, 5):
    rodar([PY, "-X", "utf8", str(G1 / "leitura_ia.py"), "--espelho", str(TB)], CEN, "leitura_ia.py")
    git_add()
    portas()
    for _ in range(3):
        antes = sha16(TB / "README.md")
        readme()
        git_add()
        portas()
        if sha16(TB / "README.md") == antes:
            break
    git_add()
    portas("gerar_portas.py (hash final)")
    git_add()
    s = assinatura()
    print("passada %d: assinatura %s · README %s (%d B)" % (i, s, sha16(TB / "README.md"), (TB / "README.md").stat().st_size))
    if s == ant:
        break
    ant = s
else:
    raise SystemExit("PARAR: o laço não convergiu em 4 passadas")

f = []
rc, out = rodar([PY, "-X", "utf8", "tools/verificar_portas.py"], TB, "verificar_portas.py", exigir=False)
if not (re.search(r"ERROS\s*\.+\s*0\b", out) and "TODAS AS PORTAS RESOLVEM" in out):
    f.append("verificar_portas: " + out.strip().splitlines()[-1][:160])
rc, out = rodar([PY, "-X", "utf8", "tools/guarda_do_selo.py"], TB, "guarda_do_selo.py", exigir=False)
if not (rc == 0 and re.search(r"ERROS\s*\.+\s*0\b", out) and "O QUE SE PUBLICA E O QUE O SELO DESCREVE" in out):
    f.append("guarda_do_selo (rc %s): %s" % (rc, out.strip().splitlines()[-1][:160]))
rc, out = rodar([PY, "-X", "utf8", str(G1 / "readme_pinado.py"), "--verificar", "--conferir-fontes", "--primordial", str(TB / "PRIMORDIAL.json"), "--template", str(TPL),
                 "--partes", str(TPL.parent / "readme_partes"), "--readme", str(TB / "README.md"), "--pino", str(TB / "PINO_README.json"), "--nos", str(NOS),
                 "--espelho", str(TB)], CEN, "readme_pinado --verificar", exigir=False)
if rc != 0:
    f.append("readme_pinado --verificar: " + " | ".join(out.strip().splitlines()[-3:]))
rc, out = rodar([PY, "-X", "utf8", str(G1 / "leitura_ia.py"), "--espelho", str(TB), "--verificar"], CEN, "leitura_ia --verificar", exigir=False)
if rc != 0:
    f.append("leitura_ia --verificar: " + out.strip().splitlines()[0][:160])
rc, out = rodar(["git", "-C", str(TB), "status", "--porcelain"], TB, "git status")
print("arquivos no índice do git para o commit: %d" % len([x for x in out.splitlines() if x.strip()]))
for x in f:
    print("  ✗ " + x)
print("VERIFICAÇÕES: %s" % ("TODAS PASSAM" if not f else "%d FALHA(S)" % len(f)))
sys.exit(1 if f else 0)
