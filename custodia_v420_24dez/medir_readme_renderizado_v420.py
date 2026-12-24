# -*- coding: utf-8 -*-
r"""Mede o README real da v420 depois do E08 e grava, ao lado, a cópia de bytes e o diff renderizado (v419 -> v420) para a gerência c1
(claude-site-custodia, 24/12/2026). Só lê o espelho; escreve apenas em work\custodia_v420_24dez\. Nada sobrescreve: se um arquivo de saída
já existe com outros bytes, grava o seguinte com sufixo _r2, _r3, ..."""
import hashlib
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
TB = Path(r"C:\IALD\Artigo\the_boundary")
W = Path(r"C:\IALD\Central de Patentes\work\custodia_v420_24dez")
TETO = 98304                     # tools\custodia_g1\readme_pinado.TETO e espelho.TETO_README (TETO_README_v3_23dez.json)
PARTE = TB / "tools" / "readme_pinado" / "readme_partes" / "p_igual_np.md"
FRASES = ("In v420 the kernel says what the frontier is the cost of.", "Na v420 o kernel diz de que a fronteira é o custo.",
          "`AFronteira` holds if and only if", "`AFronteira` vale se e somente se")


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
    print("README v419 (HEAD): %d B, sha16 %s" % (len(cab), sha(cab)[:16]))
    print("README v420 (árvore): %d B, %d caracteres, %d linhas, sha16 %s" % (len(rb), len(rt), rt.count("\n"), sha(rb)[:16]))
    print("teto %d B: %s (margem %d B)" % (TETO, "DENTRO" if len(rb) <= TETO else "ACIMA", TETO - len(rb)))
    print("CRLF no README:", b"\r\n" in rb)
    for marca in ("## Abstract", "## Dedication", "# The Boundary"):
        print("  %-20s %s" % (marca, "presente" if ("\n" + marca) in ("\n" + rt) else "AUSENTE"))
    print("  parte p_igual_np: %d B, sha16 %s" % (PARTE.stat().st_size, sha(PARTE.read_bytes())[:16]))
    for f in FRASES:
        print("    %-62s %s" % (f[:62], "no README (%d)" % rt.count(f) if f in rt else "ausente"))
    d = subprocess.run(["git", "-C", str(TB), "diff", "--no-color", "--no-ext-diff", "HEAD", "--", "README.md"], capture_output=True, check=True).stdout
    mais = sum(1 for l in d.splitlines() if l.startswith(b"+") and not l.startswith(b"+++"))
    menos = sum(1 for l in d.splitlines() if l.startswith(b"-") and not l.startswith(b"---"))
    print("diff v419 -> v420: %d B, sha16 %s, +%d -%d linhas" % (len(d), sha(d)[:16], mais, menos))
    p1, e1 = gravar_sem_sobrescrever("README_RENDERIZADO_v420.md", rb)
    p2, e2 = gravar_sem_sobrescrever("DIFF_README_RENDERIZADO_v419_v420.diff", d)
    print(e1 + ":", p1, sha(p1.read_bytes())[:16])
    print(e2 + ":", p2, sha(p2.read_bytes())[:16])


if __name__ == "__main__":
    main()
