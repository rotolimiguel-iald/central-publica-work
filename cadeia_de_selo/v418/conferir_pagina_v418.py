# -*- coding: utf-8 -*-
"""conferir_pagina_v418.py -- (gerencia c1) the gate of a page of the v418 BEFORE the candidate: the same conversion the generator applies
(pagina_tex_v418.py), the words the article never carries, the names of the modules, the pairing of the two languages and the size.
It decides only form: that the page converts to LaTeX lines the article can compile, names every house module of PEDRAS_PRS_v418.json, and
that PT and EN have the same skeleton. It does not decide whether a sentence is true: that is read against the kernel.
usage: python -I -B -X utf8 conferir_pagina_v418.py <pt.md> <en.md> [--final] [--teto-kb N]"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pagina_tex_v418 as PT  # noqa: E402

TETO = int(sys.argv[sys.argv.index("--teto-kb") + 1]) if "--teto-kb" in sys.argv else 80
_skip = {sys.argv.index("--teto-kb") + 1} if "--teto-kb" in sys.argv else set()
args = [a for i, a in enumerate(sys.argv) if i and i not in _skip and not a.startswith("--")]
FINAL = "--final" in sys.argv
FORBIDDEN = re.compile(r"(?<!NOT_)(?<!UN)CONF" + r"IRMED|(?<!AP)PRO" + r"VED_BY|TGL_PRO" + r"VED")
HISTORY = re.compile(r"operador (?:disse|pediu|mandou|corrigiu|fechou|leu)|gerência|gerencia c1|candidata R\d|revisão de terceiro|\bD4\d\d\.\d|Kimi|Codex|\bPR \d|oficina"
                     r"|workshop|pull request|management", re.I)
NAMES = [s["modulo"] for s in json.loads(open(os.path.join(HERE, "PEDRAS_PRS_v418.json"), "rb").read())["pedras"]]
TITLES = {"pt": "O que fica claro na v418", "en": "What becomes clear in v418"}
out, md = {"final": FINAL, "teto_kb": TETO, "modulos": len(NAMES)}, {}
ok = True
for lg, p in zip(("pt", "en"), args):
    b = open(p, "rb").read()
    t = b.decode("utf-8").replace("\r\n", "\n")
    md[lg] = t
    probs = PT.problemas(t, FINAL, lg)
    tex, title = PT.to_tex(re.sub(r"\{[A-Z][A-Z_0-9]*\}", "0", t))
    nomes_falta = [n for n in NAMES if not re.search(r"(?<![A-Za-z0-9_.])%s(?![A-Za-z0-9_])" % re.escape(n), t)]
    hist = sorted(set(m.group(0) for m in HISTORY.finditer(t)))
    forb = sorted(set(m.group(0) for m in FORBIDDEN.finditer(t)))
    secs = [x for x in t.split("\n") if x.startswith("## ")]
    itens = [len([x for x in s.split("\n") if x.startswith("- ")]) for s in re.split(r"(?m)^## ", t)[1:]]
    leituras = len([x for x in t.split("\n") if x.startswith(PT.READING[lg])])
    tipos = {}
    for _, what, _s in probs:
        tipos[what] = tipos.get(what, 0) + 1
    out[lg] = {"arquivo": os.path.basename(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "titulo_certo": title == TITLES[lg], "secoes": len(secs),
               "itens_por_secao": itens, "linhas_de_leitura": leituras, "problemas_de_forma": len(probs), "tipos": tipos, "amostra": [list(x) for x in probs[:12]],
               "modulos_sem_nome_na_pagina": nomes_falta, "palavras_de_historia": hist, "palavras_recusadas": forb, "acima_do_teto": len(b) > TETO * 1024,
               "beta_literal": bool(re.search(r"0[.,]0120313", t))}
    ok = ok and not probs and title == TITLES[lg] and not nomes_falta and not hist and not forb and len(b) <= TETO * 1024 and not out[lg]["beta_literal"]
if len(md) == 2:
    par = out["pt"]["secoes"] == out["en"]["secoes"] and out["pt"]["itens_por_secao"] == out["en"]["itens_por_secao"]
    cod = lambda t: sorted(re.findall(r"`[^`]+`", t))
    mesmos_nomes = cod(md["pt"]) == cod(md["en"])
    out["par"] = {"mesmo_esqueleto": par, "mesmos_nomes_em_codigo": mesmos_nomes,
                  "so_no_pt": sorted(set(cod(md["pt"])) - set(cod(md["en"])))[:15], "so_no_en": sorted(set(cod(md["en"])) - set(cod(md["pt"])))[:15]}
    ok = ok and par and mesmos_nomes
out["passou"] = ok
print(json.dumps(out, ensure_ascii=False, indent=1))
sys.exit(0 if ok else 2)
