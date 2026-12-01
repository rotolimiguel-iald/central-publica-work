# -*- coding: utf-8 -*-
"""derivar_ferramentas_da_curta_v416.py -- derives the two hand-kept tools of the SHORT run of the v416 from the v415 ones, by
counted replacements: gerar_rodada_curta_v416.py (which in turn derives the short preparer and the short checker from the frozen
tools of the v416) and rodada_curta_v416.py (the short launcher).
What changes besides the version names:
  - the frozen preparer of the v416 already prepares in place and skips a pinned file that is in place, so the short generator
    drops those two substitutions and takes out the guard «the folder already holds a run» instead of the v415 one;
  - the short launcher may take the compiled kernel from a folder of its own (--kernel: the sandbox of this version, since no
    complete v416 run exists before the first one), the donor still giving the pillar result by key; the launcher's record names the
    base seal as the v415 one.
usage: python -X utf8 -B derivar_ferramentas_da_curta_v416.py"""
import ast
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V415 = os.path.join(os.path.dirname(HERE), "v415")


def derivar(src_name, dst_name, subs):
    raw = open(os.path.join(V415, src_name), "rb").read()
    t = raw.decode("utf-8")
    nl = "\r\n" if "\r\n" in t else "\n"
    t = t.replace(nl, "\n")
    n1, n2 = t.count("v415"), t.count("k415")
    t = t.replace("v415", "v416").replace("k415", "k416")
    for old, new, n in subs:
        c = t.count(old)
        assert c == n, (dst_name, old[:90], c, n)
        t = t.replace(old, new)
    ast.parse(t)
    out = t.replace("\n", nl).encode("utf-8")
    p = os.path.join(HERE, dst_name)
    open(p + ".tmp", "wb").write(out)
    os.replace(p + ".tmp", p)
    print("%s <- v415\\%s | v415->v416 %d, k415->k416 %d, %d trocas | %s" % (dst_name, src_name, n1, n2, len(subs), hashlib.sha256(out).hexdigest()[:16]))


derivar("gerar_rodada_curta_v415.py", "gerar_rodada_curta_v416.py", [
    ('    ("the short folder is kept between short runs: prepared again in place", \'assert not os.path.exists(RUN), "the v416 run folder already exists"\\n\', \'\'),\n',
     '    ("the short folder is kept between short runs: the guard of the sealed folder (no run in it) does not apply",\n'
     '     \'assert not any(os.path.exists(os.path.join(RUN, x)) for x in ("um.py", "um_absoluto.json", "um_absoluto_selo.json", \'\n'
     '     \'os.path.join("tgl_kernel", ".lake", "build"))), \\\\\\n    "the v416 run folder already holds a run"\\n\', \'\'),\n', 1),
    ('    ("a pinned file already in place with the pinned hash is not copied again",\n'
     '     \'    os.makedirs(os.path.dirname(dst), exist_ok=True)\\n\',\n'
     '     \'    os.makedirs(os.path.dirname(dst), exist_ok=True)\\n\'\n'
     '     \'    if os.path.isfile(dst) and os.path.getsize(dst) == r["bytes"] and sha(dst) == r["sha256"]:\\n\'\n'
     '     \'        return {"rel": name, "ok": True}\\n\'),\n', '', 1),
    ('    ("the folder may exist", \'os.makedirs(os.path.join(RUN, "cache"))\', \'os.makedirs(os.path.join(RUN, "cache"), exist_ok=True)\'),\n', '', 1),
    # measured in the first short run (30/11): the single-file register asks for the pillar COMPUTED in the run (its check u3), and
    # the short run reuses the pillar by its key; that one difference is declared in the short checker, with its own check
    ('    ("its own receipt, marked as short", ',
     open(os.path.join(HERE, "curta_diferenca_do_pilar_v416.txt"), encoding="utf-8").read() + '    ("its own receipt, marked as short", ', 1),
])
derivar("rodada_curta_v415.py", "rodada_curta_v416.py", [
    ('"selo_v413_sha256": seal0', '"selo_v415_sha256": seal0', 1),
    ('usage: python -X utf8 rodada_curta_v416.py --doador <folder of a complete run> [--recopiar-kernel]',
     'usage: python -X utf8 rodada_curta_v416.py --doador <folder of a complete run> [--kernel <folder of a compiled kernel>] [--recopiar-kernel]', 1),
    ('    ap.add_argument("--doador", required=True, help="folder of a complete run whose kernel is compiled (tgl_kernel\\\\.lake\\\\build)")\n',
     '    ap.add_argument("--doador", required=True, help="folder of a complete run: its pillar result by key is reused, and its compiled kernel "\n'
     '                                                    "(tgl_kernel\\\\.lake\\\\build) unless --kernel is given")\n'
     '    ap.add_argument("--kernel", help="folder of a compiled kernel (with .lake\\\\build) to reuse instead of the donor\'s: the sandbox of this version")\n', 1),
    ('    dk = os.path.join(donor, "tgl_kernel")\n', '    dk = os.path.abspath(a.kernel) if a.kernel else os.path.join(donor, "tgl_kernel")\n', 1),
    ('        refuse(24, "the donor has no compiled kernel (tgl_kernel\\\\.lake\\\\build), or is the short folder itself")',
     '        refuse(24, "no compiled kernel (.lake\\\\build) in %s, or the donor is the short folder itself" % dk)', 1),
    ('"pasta": RUN, "doador": donor,', '"pasta": RUN, "doador": donor, "kernel_de": dk,', 1),
])
