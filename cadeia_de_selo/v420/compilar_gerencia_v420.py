# -*- coding: utf-8 -*-
"""compilar_gerencia_v420.py -- (by hand; mold v419\\compilar_gerencia_v419.py) the compilation receipts of the modules of the manager's
channel of the v420 (gerencia_v420\\TGLExt\\...), against the built sandbox C:\\t\\k420\\final, read only (lean called directly, with the
search path `lake env` prints; nothing is written under C:\\t). For each module, in the order of MODULOS, a scratch file is composed in
gerencia_v420\\compilacao\\: the module's bytes, preceded (without their import lines) by the earlier modules of the channel it reaches
through its imports (directly or through another module of the channel), and followed by a `#print axioms` for every theorem of the
module that the file does not already print. Lean resolves a package root by the first search-path entry that holds its folder, so a
scratch `TGLExt` folder cannot sit beside the sandbox's: hence the composition in one file. The log is the compiler output followed by
«rc=<rc> em <s> s»; the scratch file and its sha256 are named in the log head.
The one difference from the mold: every module of the channel reached through imports is inlined (the mold listed by hand the modules
inlined when reached only through another one).
usage: python -I -B -X utf8 compilar_gerencia_v420.py [--so <Modulo> [<Modulo> ...]]"""
import hashlib
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "gerencia_v420")
C = os.path.join(G, "compilacao")
SB = r"C:\t\k420\final"
LAKE = os.path.expanduser(r"~\.elan\bin\lake.EXE")
LEAN = os.path.expanduser(r"~\.elan\bin\lean.exe")
# dependency order: the operator of the frontier; the bridge of the Legendre conjugate and the clock of the floor (it imports the first);
# the stone of the sentence «the frontier is the existential cost of the referential beam of the Name» (it imports the second)
MODULOS = ["TGLExt/Fronteira418/OOperadorDaFronteira.lean",
           "TGLExt/Fronteira418/APonteDaLegendreEORelogioDoPiso.lean",
           "TGLExt/AFronteiraEOCustoExistencialDoFeixe.lean"]
SO = sys.argv[sys.argv.index("--so") + 1:] if "--so" in sys.argv else []
rd = lambda p: open(p, "rb").read()  # noqa: E731
nome = lambda rel: rel[7:-5].replace("/", ".")  # noqa: E731


def main():
    os.makedirs(C, exist_ok=True)
    lp = subprocess.run([LAKE, "env", "printenv", "LEAN_PATH"], cwd=SB, capture_output=True, timeout=600)
    assert lp.returncode == 0, lp.stderr.decode("utf-8", "replace")
    lean_path = lp.stdout.decode("utf-8").strip()
    assert lean_path and SB.lower() in lean_path.lower(), "the search path does not name the sandbox"
    env = dict(os.environ, LEAN_PATH=lean_path)
    srcs = {}
    for rel in MODULOS:
        b = rd(os.path.join(G, *rel.split("/")))
        assert b"\r" not in b, rel
        srcs[rel] = b.decode("utf-8")
    nomes_ = [nome(r) for r in MODULOS]
    assert all(s in nomes_ for s in SO), ("--so names a module that is not in MODULOS", [s for s in SO if s not in nomes_])
    de_nome = {"TGLExt." + nome(r): r for r in MODULOS}
    rc_total = 0
    for i, rel in enumerate(MODULOS):
        name = nome(rel)
        if SO and name not in SO:
            continue
        src = srcs[rel]
        # the earlier modules of the channel this one reaches through imports, in the order of MODULOS
        alcanca, fila = set(), [rel]
        while fila:
            r = fila.pop()
            for x in re.findall(r"(?m)^import\s+(\S+)", srcs[r]):
                t = de_nome.get(x)
                if t is not None and t not in alcanca:
                    assert MODULOS.index(t) < MODULOS.index(r), ("MODULOS is not in dependency order", r, t)
                    alcanca.add(t)
                    fila.append(t)
        antes = [r for r in MODULOS[:i] if r in alcanca]
        inlinados = {"import TGLExt." + nome(r) for r in antes}   # never asked of the sandbox
        cab_imps, corpo = [], []
        for r in antes:   # inlined; their own imports go to the head
            cab_imps += re.findall(r"(?m)^import\s+\S+", srcs[r])
            corpo.append(re.sub(r"(?m)^import\s+\S+[ \t]*\n", "", srcs[r]))
        cab_imps += re.findall(r"(?m)^import\s+\S+", src)
        vistos, cab = set(), []
        for x in cab_imps:
            if x not in vistos and x not in inlinados:
                vistos.add(x)
                cab.append(x)
        corpo.append(re.sub(r"(?m)^import\s+\S+[ \t]*\n", "", src))
        ns = re.search(r"(?m)^namespace\s+(\S+)", src).group(1)
        thms = re.findall(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:theorem|lemma)\s+(\S+)", src)   # also «@[simp] theorem …»
        impressos = set(re.findall(r"(?m)^#print\s+axioms\s+(\S+)", src))
        extra = ["#print axioms %s.%s" % (ns, t) for t in thms if "%s.%s" % (ns, t) not in impressos and t not in impressos]
        texto = "\n".join(cab) + "\n\n" + "\n\n".join(corpo).rstrip("\n") + "\n" + ("\n".join(extra) + "\n" if extra else "")
        tb = texto.encode("utf-8")
        nome_arq = name.replace(".", "_")
        n = 1
        while os.path.exists(os.path.join(C, "%s_compilar_%d.log" % (nome_arq, n))):
            n += 1
        scratch = os.path.join(C, "%s_compilar_%d.lean" % (nome_arq, n))
        open(scratch, "wb").write(tb)
        assert rd(scratch) == tb
        t0 = time.time()
        r = subprocess.run([LEAN, scratch], cwd=SB, env=env, capture_output=True, timeout=3600)
        dt = int(round(time.time() - t0))
        saida = (r.stdout + r.stderr).decode("utf-8", "replace")
        log = ("# compilar_gerencia_v420.py | modulo %s | arquivo composto %s | sha256 %s | inline: %s | prints acrescentados: %d\n"
               % (name, os.path.basename(scratch), hashlib.sha256(tb).hexdigest(), [nome(r_) for r_ in antes], len(extra))
               + saida.rstrip("\n") + "\n" + "rc=%d em %d s\n" % (r.returncode, dt))
        lp_ = os.path.join(C, "%s_compilar_%d.log" % (nome_arq, n))
        open(lp_, "wb").write(log.encode("utf-8"))
        rc_total |= r.returncode
        print("%s | rc=%d em %d s | %s" % (name, r.returncode, dt, os.path.basename(lp_)))
    return 0 if rc_total == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
