# -*- coding: utf-8 -*-
"""Draft compile (gerencia c1, 21/12/2026): run lean on one draft file against the built sandbox C:\\t\\k419\\final, read only
(lean called directly with the LEAN_PATH that `lake env` prints; cwd is the sandbox so its lean-toolchain is used). The output is
printed and saved beside the draft as <file>.log<N>. usage: python -I -B -X utf8 compilar_rascunho_v419.py <draft.lean>"""
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
SB = r"C:\t\k419\final"
LAKE = os.path.expanduser(r"~\.elan\bin\lake.EXE")
LEAN = os.path.expanduser(r"~\.elan\bin\lean.exe")


def main():
    src = os.path.abspath(sys.argv[1])
    assert os.path.isfile(src), src
    assert os.path.isfile(os.path.join(SB, "lean-toolchain")), "no lean-toolchain in the sandbox"
    lp = subprocess.run([LAKE, "env", "printenv", "LEAN_PATH"], cwd=SB, capture_output=True, timeout=600)
    assert lp.returncode == 0, lp.stderr.decode("utf-8", "replace")
    lean_path = lp.stdout.decode("utf-8").strip()
    assert lean_path and SB.lower() in lean_path.lower(), lean_path
    env = dict(os.environ, LEAN_PATH=lean_path)
    t0 = time.time()
    r = subprocess.run([LEAN, src], cwd=SB, env=env, capture_output=True, timeout=3600)
    dt = int(round(time.time() - t0))
    out = (r.stdout + r.stderr).decode("utf-8", "replace").rstrip("\n") + "\nrc=%d em %d s\n" % (r.returncode, dt)
    n = 1
    while os.path.exists("%s.log%d" % (src, n)):
        n += 1
    open("%s.log%d" % (src, n), "wb").write(out.encode("utf-8"))
    print(out)


if __name__ == "__main__":
    main()
