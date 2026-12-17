# -*- coding: utf-8 -*-
r"""ERRATA da custódia v417 (14/12/2026, claude-site-custodia): regenera o espelho the_boundary e os textos do site depois da troca da frase
das partes (errata_partes_80000_patch.py), pelo MESMO laço do E08 da G1 (leitura_ia, gerar_secoes, portas, README até o ponto fixo, geradores
do site, portas com o hash final), seguido dos geradores do E15 (cartão de estado, llms-full, index.md), e roda as verificações do E09
(verificar_portas, guarda_do_selo), a do README pinado e a da LEITURA. Molde: work\readme_ia_13dez\regerar_espelho_leitura_13dez.py.
NÃO faz commit, push nem subida: só regenera e confere. Pré-condições (PARA se faltar): o espelho limpo e igual a origin/main; nenhuma
custódia em curso (trava da versão)."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um") / "N\u00f3s"
BANC = Path(r"C:\IALD\Site\tgl\v3.0_bancada")
SITE = Path(r"C:\IALD\Site\tgl\v3.0")
G1 = CEN / "tools" / "custodia_g1"
TPL = TB / "tools" / "readme_pinado" / "readme_template.md"
MANIFESTO = BANC / "revisoes" / "manifesto_v417.json"


def rodar(cmd, cwd, rotulo, exigir=True, timeout=1800):
    r = subprocess.run(cmd, cwd=str(cwd), capture_output=True, timeout=timeout)
    out = (r.stdout + r.stderr).decode("utf-8", "replace")
    if exigir and r.returncode != 0:
        raise SystemExit("PARAR em %s (rc %s):\n%s" % (rotulo, r.returncode, "\n".join(out.strip().splitlines()[-12:])))
    return r.returncode, out


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*a):
    return rodar(["git", "-c", "core.quotepath=off", "-C", str(TB)] + list(a), TB, "git " + a[0])[1]


def git_add():
    git("add", "-A")


def portas(rot="gerar_portas.py"):
    rodar([PY, "-X", "utf8", "tools/gerar_portas.py"], TB, rot)


def banc(script, *args):
    rodar([PY, "-X", "utf8", "tools/" + script] + list(args), BANC, script)


def readme():
    rodar([PY, "-X", "utf8", str(G1 / "primordial.py"), "--saida", str(TB), "--nos", str(NOS), "--espelho", str(TB)], CEN, "primordial.py")
    rodar([PY, "-X", "utf8", str(G1 / "readme_pinado.py"), "--gerar", "--primordial", str(TB / "PRIMORDIAL.json"), "--template", str(TPL),
           "--partes", str(TPL.parent / "readme_partes"), "--saida", str(TB), "--nos", str(NOS), "--espelho", str(TB)], CEN, "readme_pinado.py --gerar")


def assinatura():
    h = hashlib.sha256()
    for p in [TB / "README.md", TB / "llms.txt", TB / "TUNEL.json", TB / "PORTA.json", TB / "PORTA.md", TB / "LEITURA" / "LEITURA.json",
              SITE / "llms.txt", SITE / "read-brief.md"]:
        t = p.read_bytes().decode("utf-8", "replace")
        t = re.sub(r"\d{4}-\d\d-\d\d(T[\d:]+Z)?", "<D>", t)
        h.update(p.name.encode("utf-8") + b"\0" + t.encode("utf-8"))
    return h.hexdigest()[:16]


# ---- pré-condições
if (CEN / "work" / "custodia_G1" / "runs" / "v417.lock").exists():
    raise SystemExit("PARAR: há trava de custódia da v417 (work\\custodia_G1\\runs\\v417.lock): uma custódia está em curso")
if git("status", "--porcelain").strip():
    raise SystemExit("PARAR: a árvore do espelho não está limpa")
git("fetch", "-q", "origin")
if git("rev-parse", "HEAD").strip() != git("rev-parse", "origin/main").strip():
    raise SystemExit("PARAR: o espelho não está em origin/main")
print("base do espelho:", git("rev-parse", "--short", "HEAD").strip())
man_antes = {a["caminho"]: a["sha256"] for a in json.loads(MANIFESTO.read_text(encoding="utf-8"))["arquivos"]}

# ---- o laço do E08
ant = None
for i in range(1, 5):
    rodar([PY, "-X", "utf8", str(G1 / "leitura_ia.py"), "--espelho", str(TB)], CEN, "leitura_ia.py")
    banc("gerar_secoes.py")
    git_add()
    portas()
    for _ in range(3):
        antes = sha(TB / "README.md")
        readme()
        git_add()
        portas()
        if sha(TB / "README.md") == antes:
            break
    for g in ("gerar_read_brief.py", "gerar_llms_site.py", "gerar_head_camada_texto.py"):
        banc(g)
    git_add()
    portas("gerar_portas.py (hash final)")
    git_add()
    s = assinatura()
    print("passada %d: assinatura %s · README %s (%d B)" % (i, s, sha(TB / "README.md")[:16], (TB / "README.md").stat().st_size))
    if s == ant:
        break
    ant = s
else:
    raise SystemExit("PARAR: o laço não convergiu em 4 passadas")

# ---- os geradores do E15 (o cartão de estado, o llms-full e o gêmeo Markdown do index)
for g in ("gerar_cartao_estado.py", "gerar_llms_full.py", "gerar_index_md.py"):
    banc(g)

# ---- verificações (as do E09 e as do README e da LEITURA)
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

# ---- o que mudou
st = [x for x in git("status", "--porcelain").splitlines() if x.strip()]
print("ESPELHO: %d arquivo(s) no índice para o commit:" % len(st))
for x in st[:60]:
    print("   " + x[:150])
mud = []
for rel, h in sorted(man_antes.items()):
    p = SITE / rel.replace("/", "\\")
    if not p.is_file():
        mud.append((rel, "SUMIU"))
    elif sha(p) != h:
        mud.append((rel, "mudou"))
print("SITE: %d arquivo(s) do manifesto mudaram no disco:" % len(mud))
for rel, o in mud[:60]:
    print("   %s  %s" % (o, rel))
frase = "80.000 bytes de conteudo"
print("a frase nova no llms.txt do site:", frase in (SITE / "llms.txt").read_text(encoding="utf-8"),
      "| no read-brief.md:", "80,000 bytes of content" in (SITE / "read-brief.md").read_text(encoding="utf-8"),
      "| no LEIA_PRIMEIRO.md:", "bytes of content" in (TB / "LEITURA" / "LEIA_PRIMEIRO.md").read_text(encoding="utf-8"))
for x in f:
    print("  ✗ " + x)
print("VERIFICAÇÕES: %s" % ("TODAS PASSAM" if not f else "%d FALHA(S)" % len(f)))
sys.exit(1 if f else 0)
