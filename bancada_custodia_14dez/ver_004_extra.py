# -*- coding: utf-8 -*-
r"""Complemento, SÓ DE LEITURA, da revisão 004 (claude-site-custodia, 15/12/2026): onde mora o relatório de axiomas no core, de onde sai o
672/672 do pilar, os três trechos do «tgl video v1.py», as duas linhas do stdout, os pinos locais e as linhas do um.py citadas. Só imprime."""
import hashlib
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
TB = Path(r"C:\IALD\Artigo\the_boundary")
P = Path(r"C:\IALD\um_interface\filmes\handoff-20261215")
UMDIR = "Um (absoluto) \u2014 Grande Atrator"
COM = "677ffa1c2bd98ba4ce57c351f9caffdb42746128"


def git(*a):
    return subprocess.run(["git", "--no-optional-locks", "-c", "core.quotepath=off", "-C", str(TB)] + list(a), capture_output=True, timeout=600).stdout


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


core = json.loads(git("show", "%s:%s/um_absoluto.json" % (COM, UMDIR)))
print("chaves do topo do arquivo do core:", list(core.keys())[:12])
TEO = "ChatgptAudit.SelectionAngle.miguel_boundary_reconstructed_from_its_selected_face"


def onde(o, cam="", out=None):
    out = [] if out is None else out
    if len(out) >= 6:
        return out
    if isinstance(o, dict):
        if TEO in o:
            out.append((cam, o[TEO]))
        for k, v in o.items():
            if isinstance(v, (dict, list)):
                onde(v, cam + "/" + str(k), out)
    elif isinstance(o, list):
        for j, v in enumerate(o[:200]):
            if isinstance(v, (dict, list)):
                onde(v, cam + "[%d]" % j, out)
            elif v == TEO and len(out) < 6:
                out.append((cam + "[%d]" % j, "(item de lista)"))
    return out


print("1. o termo no arquivo do core:")
for cam, v in onde(core):
    print("   ", cam, "->", v)
c = core.get("core", {})
print("   chaves do core com 'axiom':", [k for k in c if "axiom" in k.lower()][:12])
kf = c.get("kernel_formalization", {})
print("   chaves de kernel_formalization:", list(kf.keys())[:40] if isinstance(kf, dict) else type(kf))

pil = json.loads(git("show", "%s:%s/um_absoluto_pilar_quantico.json" % (COM, UMDIR)))
t2 = pil.get("T2", {})
print("2. pilar T2: chaves", list(t2.keys())[:20])
cfg = t2.get("configs", [])
print("   configs:", len(cfg), "| chaves da primeira:", list(cfg[0].keys())[:30] if cfg else None)
for k, v in t2.items():
    if k != "configs":
        print("   T2.%s = %s" % (k, json.dumps(v, ensure_ascii=False)[:300]))
if cfg:
    print("   primeira config:", json.dumps(cfg[0], ensure_ascii=False)[:900])
    soma = {}
    for x in cfg:
        for k, v in x.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                soma[k] = soma.get(k, 0) + v
            elif isinstance(v, list):
                soma["len(" + k + ")"] = soma.get("len(" + k + ")", 0) + len(v)
    print("   somas sobre as 12 configs:", {k: v for k, v in soma.items() if v in (672, 672.0) or "len(" in k or "n_" in k or "pass" in k.lower() or "ok" in k.lower()})
print("   verdict do pilar:", json.dumps(pil.get("verdict"), ensure_ascii=False)[:400])
print("   status_statement:", json.dumps(pil.get("status_statement"), ensure_ascii=False)[:500])

sci = json.loads((P / "codigo" / "science.json").read_bytes())
v1 = git("show", "%s:A Ponte-Einstein_Cartan_Miguel/tgl video v1.py" % COM)
print("3. tgl video v1.py no commit: %d bytes, sha256 confere com o pino local: %s" % (len(v1), sha_b(v1) == json.loads((P / "codigo" / "local.json").read_bytes())["v1"]))
l1 = [x.rstrip("\r") for x in v1.decode("utf-8", "replace").split("\n")]
for s in sci["sources"]:
    if s["source"] != "um.py":
        a, b = s["lines"]
        print("   L%d-%d confere: %s | %s" % (a, b, sha_b(textwrap.dedent("\n".join(l1[a - 1:b])).encode()) == s["sha256"], re.sub(r"\s+", " ", " ".join(l1[a - 1:min(b, a + 2)]))[:150]))

so = git("show", "%s:%s/rodadas/rodada_v417_stdout.txt" % (COM, UMDIR))
st = so.decode("utf-8", "replace")
print("4. stdout no commit: %d bytes, sha16 %s" % (len(so), sha_b(so)[:16]))
for ln in sci.get("log", []):
    print("   linha %r no stdout: %s" % (ln, ln.strip() in st))
loc = json.loads((P / "codigo" / "local.json").read_bytes())
nomes = git("ls-tree", "-r", "-l", COM).decode("utf-8", "replace").splitlines()
alvos = {v: k for k, v in loc.items()}
achou = {}
for ln in nomes:
    m = re.match(r"\d+ blob ([0-9a-f]{40})\s+(\d+)\t(.+)$", ln)
    if not m:
        continue
    tam, nome = int(m.group(2)), m.group(3)
    if tam > 60_000_000 or not re.search(r"(stdout|log|report|relat|axiom|audit)", nome, re.I):
        continue
    h = sha_b(git("cat-file", "blob", m.group(1)))
    if h in alvos:
        achou[alvos[h]] = nome
print("   pinos locais achados no commit do espelho:", achou, "| pinos:", list(loc))

um = git("show", "%s:%s/um.py" % (COM, UMDIR)).decode("utf-8", "replace").split("\n")
um = [x.rstrip("\r") for x in um]
print("5. as linhas do um.py citadas pelos capítulos:")
cap = json.loads((P / "codigo" / "chapters.json").read_bytes())
for f in ("A", "B"):
    for ch in cap[f]:
        for mm in re.finditer(r"um\.py\s*·\s*L(\d+)(?:[–-](\d+))?", str(ch.get("source", ""))):
            a, b = int(mm.group(1)), int(mm.group(2) or mm.group(1))
            print("   %s %s [%s] L%d-%d: %s" % (ch["id"], ch["title"][0], ch["status"], a, b, re.sub(r"\s+", " ", " | ".join(um[a - 1:min(b, a + 5)]))[:330]))
