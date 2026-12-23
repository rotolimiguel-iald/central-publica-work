# -*- coding: utf-8 -*-
"""Check the hashes a text cites against the files they belong to (read-only).

usage: conferir_hashes_citados.py <text.md> <file> [<file> ...]

For each given file the tool computes the sha256 and looks, in the text, for a
backticked hexadecimal token of 12 to 64 digits that is a prefix of it.
It then lists the hexadecimal tokens of the text (12 to 64 digits, between
backticks) that are not a prefix of the sha256 of any given file.
Exit code 0 when every given file is cited and no token is left unmatched.
Nothing is written.
"""
import hashlib
import re
import sys


def sha256_de(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    with open(sys.argv[1], "rb") as f:
        texto = f.read().decode("utf-8")
    citados = set(re.findall(r"`([0-9a-f]{12,64})`", texto))
    casados = set()
    faltam = 0
    for caminho in sys.argv[2:]:
        try:
            d = sha256_de(caminho)
        except OSError as e:
            print("NAO LIDO  %s (%s)" % (caminho, e.__class__.__name__))
            faltam += 1
            continue
        achou = sorted(c for c in citados if d.startswith(c))
        nome = caminho.replace("\\", "/").rsplit("/", 1)[-1]
        if achou:
            casados.update(achou)
            print("ok        %s  %s" % (achou[0], nome))
        else:
            faltam += 1
            print("NAO CITADO %s  %s" % (d[:16], nome))
    sobram = sorted(citados - casados)
    for c in sobram:
        print("SEM ARQUIVO %s" % c)
    print("arquivos: %d | citados no texto: %d | sem citacao: %d | sem arquivo: %d"
          % (len(sys.argv) - 2, len(citados), faltam, len(sobram)))
    return 0 if (faltam == 0 and not sobram) else 1


if __name__ == "__main__":
    sys.exit(main())
