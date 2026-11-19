# -*- coding: utf-8 -*-
"""Busca so de leitura no kernel (TGLExt e TGL), por palavra, ignorando .bak.
Nao usa a ferramenta Grep (que pode nao ver arquivos fora do git); varre o disco.
Saida: contagens por termo e linhas (arquivo:linha:texto) em JSON ao lado."""
import os, re, json, sys

BASE ="C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\N\u00f3s\\tgl_kernel"
ROOTS = [os.path.join(BASE, "TGLExt"), os.path.join(BASE, "TGL")]

TERMS = {
    "ruido": r"ru[i\u00ed]do",
    "noise": r"noise",
    "sinal": r"sinal",
    "signal": r"signal",
    "legivel": r"leg[i\u00ed]ve(l|is)",
    "readable": r"readable",
    "observable": r"observable",
    "observavel": r"observ[a\u00e1]ve(l|is)",
    "unobservable": r"unobservable",
    "nao_se_le": r"n[a\u00e3]o se l[e\u00ea]",
    "pode_ser_lido": r"pode ser lid[oa]",
    "sozinho": r"sozinh[oa]",
    "alone": r"\balone\b",
    "unpaired": r"unpaired",
    "single": r"\bsingle",
    "isolado": r"isolad[oa]",
}

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    files = []
    for r in ROOTS:
        for dp, dn, fn in os.walk(r):
            for f in fn:
                if f.endswith(".lean") and ".bak" not in f:
                    files.append(os.path.join(dp, f))
    res = {k: [] for k in TERMS}
    comp = {k: re.compile(v, re.IGNORECASE) for k, v in TERMS.items()}
    for p in files:
        try:
            with open(p, "rb") as fh:
                txt = fh.read().decode("utf-8", errors="replace")
        except Exception as e:
            print("FALHA_LEITURA", p, e, file=sys.stderr)
            continue
        for i, line in enumerate(txt.splitlines(), 1):
            for k, rx in comp.items():
                if rx.search(line):
                    res[k].append({"f": os.path.relpath(p, BASE), "l": i, "t": line.strip()[:240]})
    summary = {"n_arquivos": len(files), "contagens": {k: len(v) for k, v in res.items()},
               "arquivos_por_termo": {k: sorted(set(x["f"] for x in v)) for k, v in res.items()}}
    with open(os.path.join(OUT_DIR, "busca_kernel_por_palavra_saida.json"), "w", encoding="utf-8") as fh:
        json.dump({"summary": summary, "hits": res}, fh, ensure_ascii=False, indent=1)
    print(json.dumps(summary["contagens"], ensure_ascii=False, indent=1))
    print("n_arquivos", len(files))
    for k in TERMS:
        print("==", k, len(summary["arquivos_por_termo"][k]), "arquivos")
        for f in summary["arquivos_por_termo"][k][:60]:
            print("   ", f)

if __name__ == "__main__":
    main()
