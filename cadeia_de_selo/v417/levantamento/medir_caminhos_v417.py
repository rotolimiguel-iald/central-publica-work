# -*- coding: utf-8 -*-
"""medir_caminhos_v417.py -- (READ-ONLY) the longest paths the library closure would take inside a kernel folder, under each candidate
placement, against the 260-character limit of Windows paths; whether long paths are enabled in the system; and the longest path the
sealed kernel has today in each house folder. usage: python -I -B -X utf8 medir_caminhos_v417.py"""
import os
import re
import subprocess
import sys
import winreg

sys.stdout.reconfigure(encoding="utf-8")
LIB = r"C:\IALD\Artigo\.iald_session\goal_p_np_deps\clrs_lean431\CLRSLean"
rels = []
for dp, ds, fs in os.walk(LIB):
    for f in fs:
        if f.endswith(".olean"):
            rels.append("CLRSLean/" + os.path.relpath(os.path.join(dp, f), LIB).replace(os.sep, "/")[:-6])
rels.sort(key=len, reverse=True)
print("modulos compilados da biblioteca na bancada: %d | caminho relativo mais longo (sem extensao): %d" % (len(rels), len(rels[0])))
print("   ", rels[0])
try:
    k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\FileSystem")
    print("LongPathsEnabled:", winreg.QueryValueEx(k, "LongPathsEnabled")[0])
except OSError as e:
    print("LongPathsEnabled: nao lido", e)
r = subprocess.run(["git", "config", "--system", "--get", "core.longpaths"], capture_output=True)
r2 = subprocess.run(["git", "config", "--global", "--get", "core.longpaths"], capture_output=True)
print("git core.longpaths (system/global):", r.stdout.decode().strip() or "-", "/", r2.stdout.decode().strip() or "-")
RAIZES = {"caixa C:\\t\\k417\\final": r"C:\t\k417\final", "rodada C:\\t\\k417\\rodada\\tgl_kernel": r"C:\t\k417\rodada\tgl_kernel",
          "Nos": r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\tgl_kernel"}
for dp, ds, fs in os.walk(r"C:\IALD\Artigo\the_boundary"):
    if ".git" in dp.split(os.sep):
        ds[:] = []
        continue
    if os.path.basename(dp) == "tgl_kernel":
        RAIZES["espelho " + os.path.relpath(dp, r"C:\IALD\Artigo\the_boundary")[:60]] = dp
        ds[:] = []
cofre = r"C:\IALD\Central de Patentes\patents"
for nome, raiz in RAIZES.items():
    for pref, rotulo in (("TGLExt/", "sob TGLExt"), ("", "raiz propria")):
        fonte = len(raiz) + 1 + len(pref) + len(rels[0]) + len(".lean")
        # the deepest artifact lake writes for a module: .lake\build\lib\lean\<module path>.olean.private / .ir\<...>.c.hash
        obj = len(raiz) + 1 + len(".lake/build/lib/lean/") + len(pref) + len(rels[0]) + len(".olean.private")
        ir = len(raiz) + 1 + len(".lake/build/ir/") + len(pref) + len(rels[0]) + len(".c.hash")
        print("%-58s %-12s fonte %3d | objeto %3d | ir %3d %s" % (nome[:58], rotulo, fonte, obj, ir, "  <-- passa de 259" if max(fonte, obj, ir) > 259 else ""))
maior = 0
for dp, ds, fs in os.walk(RAIZES["Nos"]):
    for f in fs:
        maior = max(maior, len(os.path.join(dp, f)))
print("caminho mais longo hoje no kernel do Nos (com .lake):", maior)
