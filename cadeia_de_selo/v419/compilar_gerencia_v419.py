# -*- coding: utf-8 -*-
"""compilar_gerencia_v419.py -- (gerencia c1, 20/12/2026, 22h4x; by hand) the compilation receipts of the modules of the manager's channel
of the v419 (gerencia_v419\\TGLExt\\...), against the built sandbox C:\\t\\k419\\final, read only (lean called directly, with the search
path `lake env` prints; nothing is written under C:\\t). For each module, in the order of MODULOS, a scratch file is composed in
gerencia_v419\\compilacao\\: the module's bytes, preceded (without their import lines) by the earlier modules of the channel it imports,
and followed by a `#print axioms` for every theorem of the module that the file does not already print. Lean resolves a package root by
the first search-path entry that holds its folder, so a scratch `TGLExt` folder cannot sit beside the sandbox's: hence the composition
in one file. The log is the compiler output followed by «rc=<rc> em <s> s»; the scratch file and its sha256 are named in the log head.
usage: python -I -B -X utf8 compilar_gerencia_v419.py [--so <Modulo> [<Modulo> ...]]"""
import hashlib
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "gerencia_v419")
C = os.path.join(G, "compilacao")
SB = r"C:\t\k419\final"
LAKE = os.path.expanduser(r"~\.elan\bin\lake.EXE")
LEAN = os.path.expanduser(r"~\.elan\bin\lean.exe")
MODULOS = ["TGLExt/Fronteira418/NCompleto.lean", "TGLExt/Fronteira418/EquivalenciaDaRodada.lean",
           # (21/12, 08h3x) the two Lorentz modules written by the manager (order of the operator of 21/12, pinned in registrar_gerencia_v419.py)
           "TGLExt/AAssinaturaEOGrupoDasCunhas.lean", "TGLExt/ACinematicaDoAtlasCurvo.lean",
           # (21/12, 10h2x) the stone of the machine written by the manager (order of the operator of 21/12, pinned in registrar_gerencia_v419.py)
           "TGLExt/APedraDaMaquina.lean",
           # (21/12, 16h2x) the code and the reading machine, written by the manager from the reading of the operator of 21/12
           # (pinned in registrar_gerencia_v419.py); it imports the stone of the machine
           "TGLExt/OCodigoEAMaquinaDeLeitura.lean",
           # (21/12, 22h) two modules of the pull request 11 of the public repository, at the commit pinned beside the channel
           # (origem_pr11\PROCEDENCIA.json, read by registrar_gerencia_v419.py): the wall of the machine of the deaths in the pigeons
           # (the bytes of the commit) and the mirror on the tape (composed by the manager; it imports OCodigoEAMaquinaDeLeitura)
           "TGLExt/PombosNaFita418/AParedeDaMaquinaDasMortes.lean",
           "TGLExt/Fronteira418/OEspelhoNaFita.lean",
           # (22/12, 09h4x) four modules of the pull request 11 read at a later commit, pinned beside the channel
           # (origem_pr11_22dez/PROCEDENCIA.json, read by registrar_gerencia_v419.py). First the house outside the logarithmic
           # bucket (the bytes of the commit): the steps module below cites its lemma os_buracos_cabem
           "TGLExt/PombosNaFita418/ACasaForaDoBalde.lean",
           # (21/12, 23h5x) the steps of the machine of the deaths, WRITTEN BY THE MANAGER under the general order of 20/12 (pinned in
           # registrar_gerencia_v419.py): the wall of the lists taken to the steps of the machine; it imports the house outside the bucket, which imports the wall module
           "TGLExt/PombosNaFita418/OsPassosDaMaquinaDasMortes.lean",
           # (22/12, 09h4x) the other three of the same reading: the arrows with the Names (composed by the manager: it imports the
           # stone of the machine instead of repeating its definitions), the three folds (the bytes of the commit) and the optimum
           # and the perfect (composed: one option line before the last theorem)
           "TGLExt/Fronteira418/AsSetasComOsNomes.lean", "TGLExt/Fronteira418/AsTresDobras.lean",
           "TGLExt/Fronteira418/OOtimoEOPerfeito.lean",
           # (22/12, 12h2x) five modules read by bytes from the working folder of the Kimi (origem_kimi_22dez/PROCEDENCIA.json, read
           # by registrar_gerencia_v419.py): the bound of the chain in the shadow of the deaths (three modules, each importing the
           # one before), the deaths that do not keep three sides, and the wall of the Names on the tape (it imports the arrows with
           # the Names). Then the cost and the order of the deaths, WRITTEN BY THE MANAGER: it imports the third module of the chain
           # and the steps module
           "TGLExt/Fronteira418/ChainMortesS.lean", "TGLExt/Fronteira418/ChainMortesSCanonico.lean",
           "TGLExt/Fronteira418/ChainMortesSNaMaquina.lean", "TGLExt/Fronteira418/MortesEmTresLados.lean",
           "TGLExt/Fronteira418/AsSetasComOsNomesNaFita.lean",
           "TGLExt/Fronteira418/OCustoEAOrdemDasMortes.lean",
           # (22/12, 21h5x) four modules WRITTEN BY THE MANAGER from two speeches of the operator of 22/12 (pinned in
           # registrar_gerencia_v419.py), taken from the derivation benches to the channel by his order of 22/12 to close the
           # version: the flow of the Lagrangian and the Lindblad of the frontier; the formula and the parity of the pair; the
           # proper name and the adjusted board; the reader of the proper name (it imports the one before it)
           "TGLExt/Fronteira418/OFluxoEOLindblad.lean", "TGLExt/AFormulaEAParidadeDoPar.lean",
           "TGLExt/ONomeProprioEAPlacaAjustada.lean", "TGLExt/OLeitorDoNomeProprio.lean"]   # dependency order
# (22/12, 21h5x) «--so <Modulo> [<Modulo> ...]» compiles only the named modules (the composition still reads the whole list); the
# receipts of the other modules stay the ones they have, and registrar_gerencia_v419.py checks each against its composed file
SO = sys.argv[sys.argv.index("--so") + 1:] if "--so" in sys.argv else []
# (22/12) the modules inlined also when a later module reaches them only through a module it imports: without this the composed
# file would ask the sandbox for a module the sandbox may not hold. For the other modules the composition is the one it was: only
# the channel modules a module imports directly are inlined, and what those import is read from the sandbox
TRANSITIVOS = {"TGLExt/Fronteira418/ChainMortesS.lean", "TGLExt/Fronteira418/ChainMortesSCanonico.lean"}
rd = lambda p: open(p, "rb").read()  # noqa: E731


def main():
    os.makedirs(C, exist_ok=True)
    lp = subprocess.run([LAKE, "env", "printenv", "LEAN_PATH"], cwd=SB, capture_output=True, timeout=600)
    assert lp.returncode == 0, lp.stderr.decode("utf-8", "replace")
    lean_path = lp.stdout.decode("utf-8").strip()
    assert lean_path and SB.lower() in lean_path.lower(), lean_path
    env = dict(os.environ, LEAN_PATH=lean_path)
    srcs = {}
    for rel in MODULOS:
        b = rd(os.path.join(G, *rel.split("/")))
        assert b"\r" not in b, rel
        srcs[rel] = b.decode("utf-8")
    nomes_ = [r[7:-5].replace("/", ".") for r in MODULOS]
    assert all(s in nomes_ for s in SO), ("--so names a module that is not in MODULOS", [s for s in SO if s not in nomes_])
    for i, rel in enumerate(MODULOS):
        name = rel[7:-5].replace("/", ".")
        if SO and name not in SO:
            continue
        src = srcs[rel]
        imps = re.findall(r"(?m)^import\s+(\S+)", src)
        antes = [r for r in MODULOS[:i] if "TGLExt." + r[7:-5].replace("/", ".") in imps]
        mudou = True
        while mudou:   # a module of TRANSITIVOS that an inlined module imports is inlined too
            mudou = False
            for r in list(antes):
                for x in re.findall(r"(?m)^import\s+(\S+)", srcs[r]):
                    for t in MODULOS[:i]:
                        if t in TRANSITIVOS and "TGLExt." + t[7:-5].replace("/", ".") == x and t not in antes:
                            antes.append(t)
                            mudou = True
        antes = [r for r in MODULOS[:i] if r in antes]   # in the order of MODULOS
        inlinados = {"import TGLExt." + r[7:-5].replace("/", ".") for r in antes}   # never asked of the sandbox
        cab_imps = []
        corpo = []
        for r in antes:   # the earlier modules it imports, inlined; their own imports go to the head
            cab_imps += [x for x in re.findall(r"(?m)^import\s+\S+", srcs[r])]
            corpo.append(re.sub(r"(?m)^import\s+\S+[ \t]*\n", "", srcs[r]))
        proprios = [x for x in re.findall(r"(?m)^import\s+(\S+)", src) if x not in ["TGLExt." + r[7:-5].replace("/", ".") for r in antes]]
        cab_imps += ["import " + x for x in proprios]
        vistos, cab = set(), []
        for x in cab_imps:
            if x not in vistos and x not in inlinados:
                vistos.add(x)
                cab.append(x)
        corpo.append(re.sub(r"(?m)^import\s+\S+[ \t]*\n", "", src))
        ns = re.search(r"(?m)^namespace\s+(\S+)", src).group(1)
        thms = re.findall(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:theorem|lemma)\s+(\S+)", src)   # also «@[simp] theorem …»
        impressos = set(re.findall(r"(?m)^#print\s+axioms\s+(\S+)", src))
        extra = ["#print axioms %s.%s" % (ns, t) for t in thms if "%s.%s" % (ns, t) not in impressos]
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
        log = ("# compilar_gerencia_v419.py | modulo %s | arquivo composto %s | sha256 %s | inline: %s | prints acrescentados: %d\n"
               % (name, os.path.basename(scratch), hashlib.sha256(tb).hexdigest(), [r_[7:-5].replace("/", ".") for r_ in antes], len(extra))
               + saida.rstrip("\n") + "\n" + "rc=%d em %d s\n" % (r.returncode, dt))
        lp_ = os.path.join(C, "%s_compilar_%d.log" % (nome_arq, n))
        open(lp_, "wb").write(log.encode("utf-8"))
        print("%s | rc=%d em %d s | %s" % (name, r.returncode, dt, os.path.basename(lp_)))


if __name__ == "__main__":
    main()
