# -*- coding: utf-8 -*-
"""testar_lemas_r8_v419.py -- (gerencia c1, 21/12/2026, 02h5x; by hand) compiles apart, against the built box C:\\t\\k419\\final and read
only, the CODE changes of table r8 before they enter the table, on the clean forms (limpas\\, which carry the earlier changes):
  ConexaoKMSGKLS        the three lemmas of the generator (`gerador_anula_so_os_nomes`, `os_autovalores_do_gerador`, `a_base_e_autovetor`);
  MapaDeBloqueios       the three strings (`contagemBloqueios` still decides);
  AMorteNoPocoComoSinal the renamed theorem `o_custo_morto_zera_onde_zera_o_minimo`;
  APrimitivaNaFita      `legendreDaLetra`, `o_minimo_e_menos_o_legendre_em_zero` and `a_morte_zera_onde_zera_o_legendre_em_zero`.
Two adaptations, only in the scratch copies, said here so that nothing is hidden: (1) in the clean form of APrimitivaNaFita the docstring
that anchors the insertion was already rewritten by table r7, so the block is inserted before the rewritten docstring (the anchor of the
table is the frozen line, as the assembler applies code before comments); (2) the box was built before the renaming, so the scratch copy of
APrimitivaNaFita calls the dead-cost theorem by its box name `o_custo_morto_e_o_minimo` (same statement, same proof); the wiring of the new
name is checked by the box build of the next assembly. A `#print axioms` of each new declaration is appended. Scratch files go to the
folder of argument 1; lean is called directly with the search path of the box (argument 2, a file with LEAN_PATH); nothing is written
under C:\\t. Each log is the compiler output followed by “rc=<rc> em <s> s”.
usage: python -I -B -X utf8 testar_lemas_r8_v419.py <scratch folder> <file with LEAN_PATH>"""
import hashlib
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import trocas_dos_novos_v419_r8 as R8   # noqa: E402  (the same texts the table will carry; importing writes nothing)

LEAN = os.path.expanduser(r"~\.elan\bin\lean.exe")
VER = {
    "Fronteira418.QWEN.ConexaoKMSGKLS": ["Fronteira418.QWEN.gerador_anula_so_os_nomes", "Fronteira418.QWEN.os_autovalores_do_gerador",
                                         "Fronteira418.QWEN.a_base_e_autovetor"],
    "Fronteira418.QWEN.MapaDeBloqueios": ["Fronteira418.QWEN.contagemBloqueios"],
    "AMorteNoPocoComoSinal": ["TGLExt.AMorteNoPocoComoSinal.o_custo_morto_zera_onde_zera_o_minimo"],
    "APrimitivaNaFita": ["TGLExt.APrimitivaNaFita.o_minimo_e_menos_o_legendre_em_zero",
                         "TGLExt.APrimitivaNaFita.a_morte_zera_onde_zera_o_legendre_em_zero"],
}
ANCORA_LIMPA = {"/-- ★ A primitiva aplicada à letra é a morte":
                "/-- ★ A morte da letra zera o custo exatamente onde zera o mínimo do custo nas duas faces"}
out_dir, lp_file = sys.argv[1], sys.argv[2]
lean_path = open(lp_file, encoding="utf-8").read().strip()
assert lean_path and r"c:\t\k419\final" in lean_path.lower(), "not the search path of the box"
env = dict(os.environ, LEAN_PATH=lean_path)
os.makedirs(out_dir, exist_ok=True)
rc_total = 0
for mod, vers in VER.items():
    src = os.path.join(HERE, "limpas", "TGLExt", *mod.split(".")) + ".lean"
    s = open(src, "rb").read().decode("utf-8")
    assert "\r" not in s
    for de, para, _porque in R8.CODIGO[mod]:
        if de in ANCORA_LIMPA:                       # adaptation (1)
            assert para.endswith(de)
            de2 = ANCORA_LIMPA[de]
            para = para[:-len(de)] + de2
            de = de2
        n = len(re.findall(r"(?m)^" + re.escape(de), s))
        assert n == 1, (mod, de[:60], n)
        s = re.sub(r"(?m)^" + re.escape(de), lambda m, para=para: para, s, count=1)
    if mod == "APrimitivaNaFita":                    # adaptation (2)
        assert s.count("o_custo_morto_zera_onde_zera_o_minimo i φ x") == 1
        s = s.replace("o_custo_morto_zera_onde_zera_o_minimo i φ x", "o_custo_morto_e_o_minimo i φ x")
    s = s.rstrip("\n") + "\n\n" + "".join("#print axioms %s\n" % v for v in vers)
    fp = os.path.join(out_dir, mod.split(".")[-1] + "_r8.lean")
    open(fp, "wb").write(s.encode("utf-8"))
    t0 = time.time()
    r = subprocess.run([LEAN, fp], cwd=r"C:\t\k419\final", env=env, capture_output=True, timeout=1800)   # the box folder: elan reads its lean-toolchain
    dt = round(time.time() - t0)
    log = os.path.join(out_dir, mod.split(".")[-1] + "_r8_compilar.log")
    txt = ("# %s sha256 %s\n" % (fp, hashlib.sha256(s.encode("utf-8")).hexdigest()) + r.stdout.decode("utf-8", "replace")
           + r.stderr.decode("utf-8", "replace") + "rc=%d em %d s\n" % (r.returncode, dt))
    open(log, "wb").write(txt.encode("utf-8"))
    print("==", mod)
    print(txt[-1500:])
    rc_total |= r.returncode
sys.exit(rc_total)
