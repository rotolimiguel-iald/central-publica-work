# -*- coding: utf-8 -*-
r"""Mede o README real da v419 depois do E08 e grava, ao lado, a cópia de bytes e o diff renderizado (v418 -> v419) para a gerência c1
(claude-site-custodia, 23/12/2026). Só lê o espelho; escreve apenas em work\custodia_v419_23dez\. Nada sobrescreve: se um arquivo de saída
já existe com outros bytes, grava o seguinte com sufixo _r2, _r3, ..."""
import hashlib
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\custodia_v419_23dez")
TETO = 98304                     # tools\custodia_g1\readme_pinado.TETO e espelho.TETO_README (TETO_README_v3_23dez.json)
PARTE = TB / "tools" / "readme_pinado" / "readme_partes" / "luz_e_lorentz.md"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def gravar_sem_sobrescrever(nome, b):
    base, ext = os.path.splitext(nome)
    n = 1
    while True:
        p = W / (nome if n == 1 else "%s_r%d%s" % (base, n, ext))
        if not p.exists():
            tmp = p.with_name(p.name + ".tmp")
            tmp.write_bytes(b)
            assert tmp.stat().st_size == len(b)
            os.replace(tmp, p)
            return p, "gravado"
        if p.read_bytes() == b:
            return p, "já existia, igual"
        n += 1


def main():
    rb = (TB / "README.md").read_bytes()
    rt = rb.decode("utf-8")
    cab = subprocess.run(["git", "-C", str(TB), "show", "HEAD:README.md"], capture_output=True, check=True).stdout
    print("README v418 (HEAD): %d B, sha16 %s" % (len(cab), sha(cab)[:16]))
    print("README v419 (árvore): %d B, %d caracteres, %d linhas, sha16 %s" % (len(rb), len(rt), rt.count("\n"), sha(rb)[:16]))
    print("teto %d B: %s (margem %d B)" % (TETO, "DENTRO" if len(rb) <= TETO else "ACIMA", TETO - len(rb)))
    print("CRLF no README:", b"\r\n" in rb)
    for marca in ("## Abstract", "## Dedication", "# The Boundary"):
        print("  %-20s %s" % (marca, "presente" if ("\n" + marca) in ("\n" + rt) else "AUSENTE"))
    if PARTE.is_file():
        pt = PARTE.read_text(encoding="utf-8")
        primeira = next((l for l in pt.splitlines() if l.strip()), "")
        print("  parte luz_e_lorentz: %d B, sha16 %s; primeira linha %s no README" % (
            PARTE.stat().st_size, sha(PARTE.read_bytes())[:16], "PRESENTE" if primeira and primeira in rt else "AUSENTE"))
        print("    parte inteira, byte a byte, dentro do README:", pt.strip() in rt)
    else:
        print("  parte luz_e_lorentz: AUSENTE no espelho")
    d = subprocess.run(["git", "-C", str(TB), "diff", "--no-color", "--no-ext-diff", "HEAD", "--", "README.md"], capture_output=True, check=True).stdout
    mais = sum(1 for l in d.splitlines() if l.startswith(b"+") and not l.startswith(b"+++"))
    menos = sum(1 for l in d.splitlines() if l.startswith(b"-") and not l.startswith(b"---"))
    print("diff v418 -> v419: %d B, sha16 %s, +%d -%d linhas" % (len(d), sha(d)[:16], mais, menos))
    p1, e1 = gravar_sem_sobrescrever("README_RENDERIZADO_v419.md", rb)
    p2, e2 = gravar_sem_sobrescrever("DIFF_README_RENDERIZADO_v418_v419.diff", d)
    print(e1 + ":", p1)
    print(e2 + ":", p2)


if __name__ == "__main__":
    main()
