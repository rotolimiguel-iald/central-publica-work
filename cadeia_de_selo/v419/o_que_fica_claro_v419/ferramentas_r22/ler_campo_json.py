# -*- coding: utf-8 -*-
"""Print one or more dotted fields of a JSON file (read only).

usage: python -I -B -X utf8 ler_campo_json.py <file.json> <a.b.c> [<d.e> ...]
A numeric path component indexes a list. Long values are cut at 600 chars.
"""
import json
import sys


def pegar(obj, caminho):
    cur = obj
    for parte in caminho.split("."):
        if isinstance(cur, list):
            cur = cur[int(parte)]
        elif isinstance(cur, dict):
            if parte not in cur:
                return "<AUSENTE: %s>" % parte
            cur = cur[parte]
        else:
            return "<NAO DESCE em %s>" % parte
    return cur


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    with open(sys.argv[1], "rb") as fh:
        dados = json.loads(fh.read().decode("utf-8"))
    for caminho in sys.argv[2:]:
        valor = pegar(dados, caminho)
        texto = json.dumps(valor, ensure_ascii=False) if not isinstance(valor, str) else valor
        if len(texto) > 600:
            texto = texto[:600] + " ...(%d chars)" % len(texto)
        print("%s = %s" % (caminho, texto))
    return 0


if __name__ == "__main__":
    sys.exit(main())
