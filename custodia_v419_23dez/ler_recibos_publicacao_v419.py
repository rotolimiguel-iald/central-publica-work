# -*- coding: utf-8 -*-
"""Read-only: print the key fields of each receipt of the v419 publication run.

Reads work/custodia_G1/runs/<run>/*.json and prints, per step, the result, the seconds,
and a compact view of 'saida' (commit hashes, upload ids, counts). Writes nothing
except an optional summary JSON beside this script (--gravar), never overwriting.
"""
import hashlib
import json
import os
import sys

RAIZ = r"C:\IALD\Central de Patentes\work\custodia_G1\runs"


def compacto(v, limite=900):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= limite else s[:limite] + " …(+%d)" % (len(s) - limite)


def main():
    run = sys.argv[1] if len(sys.argv) > 1 else "v419_20261223_151737"
    gravar = "--gravar" in sys.argv
    d = os.path.join(RAIZ, run)
    nomes = sorted(n for n in os.listdir(d) if n.endswith(".json"))
    resumo = {"run": run, "passos": []}
    for n in nomes:
        p = os.path.join(d, n)
        b = open(p, "rb").read()
        r = json.loads(b.decode("utf-8"))
        if n == "RELATORIO.json":
            resumo["relatorio_sha256"] = hashlib.sha256(b).hexdigest()
            resumo["codigo"] = r.get("codigo")
            resumo["inicio"] = r.get("inicio")
            resumo["fim"] = r.get("fim")
            resumo["avisos"] = r.get("avisos")
            print("== RELATORIO codigo=%s inicio=%s fim=%s" % (r.get("codigo"), r.get("inicio"), r.get("fim")))
            print("   avisos:", compacto(r.get("avisos"), 1500))
            continue
        linha = {"arquivo": n, "id": r.get("id"), "resultado": r.get("resultado"), "segundos": r.get("segundos"),
                 "detalhe": r.get("detalhe"), "saida": r.get("saida"), "sha256": hashlib.sha256(b).hexdigest()}
        resumo["passos"].append(linha)
        print("== %s %s %s (%ss)" % (n, r.get("id"), r.get("resultado"), r.get("segundos")))
        print("   detalhe:", compacto(r.get("detalhe"), 400))
        print("   saida:", compacto(r.get("saida")))
    if gravar:
        alvo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "RECIBOS_PUBLICACAO_%s.json" % run)
        if os.path.exists(alvo):
            print("já existe, não sobrescrevo:", alvo)
            return
        tmp = alvo + ".tmp"
        with open(tmp, "wb") as f:
            f.write(json.dumps(resumo, ensure_ascii=False, indent=1).encode("utf-8"))
        os.replace(tmp, alvo)
        print("gravado:", alvo, os.path.getsize(alvo), "bytes, sha256",
              hashlib.sha256(open(alvo, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
