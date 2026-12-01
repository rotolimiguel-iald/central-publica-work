# -*- coding: utf-8 -*-
"""c1, read-only: every file or folder name the candidate cites that exists in Nós or above it and is absent from the run folder."""
import ast
import collections
import datetime
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
UP = os.path.dirname(NOS)
RUN = r"C:\t\k414c\rodada"
CAND = r"C:\t\k414c\candidato\um.py"
V = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v414"
src = open(CAND, "rb").read().decode("utf-8")
lines = src.replace("\r\n", "\n").split("\n")
seal = json.load(open(os.path.join(NOS, "um_absoluto_selo.json"), encoding="utf-8"))
outputs = set(seal["sha256"]) | {"um_absoluto_selo.json", "um_absoluto_selo_acom.json"}
cited = collections.defaultdict(list)
for n in ast.parse(src).body:
    name = n.name if isinstance(n, (ast.FunctionDef, ast.ClassDef)) else getattr(getattr(n, "targets", [None])[0], "id", type(n).__name__)
    if name == "_EMBEDDED_KERNEL_FILES":
        continue
    for s in ast.walk(n):
        if isinstance(s, ast.Constant) and isinstance(s.value, str) and 2 < len(s.value) < 260 and "\n" not in s.value:
            v = s.value.strip().replace("\\", "/")
            if not v or re.match(r"^[A-Za-z]:/|^/|^https?:", v) or v.startswith(".") and not v.startswith(("../", "./")):
                continue
            if re.search(r"[<>:\"|?*%{}]", v):
                continue
            cited[v.lstrip("./") if v.startswith("./") else v].append((name, s.lineno))
missing, above = {}, {}
for v, where in cited.items():
    parts = [p for p in v.split("/") if p]
    if not parts or (len(parts) == 1 and "." not in parts[0] and len(parts[0]) < 4):
        continue
    for label, root in (("nos", NOS), ("pasta_de_cima", UP)):
        p = os.path.normpath(os.path.join(root, *parts))
        if not os.path.exists(p) or v in outputs or parts[0] in ("tgl_kernel", "Lean", ".lake"):
            continue
        here = [os.path.join(RUN, *parts), os.path.join(RUN, "cache", *parts)]
        if parts[0] == "cache":
            here.append(os.path.join(RUN, *parts))
        if any(os.path.exists(os.path.normpath(h)) for h in here):
            continue
        kind = "dir" if os.path.isdir(p) else "arquivo"
        rec = {"onde": label, "caminho": p, "tipo": kind, "bytes": os.path.getsize(p) if kind == "arquivo" else None,
               "citado_em": sorted({w[0] for w in where})[:6], "linhas": sorted({w[1] for w in where})[:6]}
        if kind == "arquivo":
            h = hashlib.sha256()
            with open(p, "rb") as f:
                for ch in iter(lambda: f.read(1 << 22), b""):
                    h.update(ch)
            rec["sha256"] = h.hexdigest()
        missing.setdefault(v, []).append(rec)
        break
parents = sorted({i + 1 for i, l in enumerate(lines)
                  if len(l) < 1500 and re.search(r"dirname\(\s*(BASE|OUT|CACHE)\b|\(\s*(BASE|OUT)\s*,\s*[\"']\.\.", l)})
out = os.path.join(V, f"ENTRADAS_PELO_NOME_v414_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump({"metodo": "nome citado no codigo x existencia no Nos ou acima x ausencia na pasta da rodada",
               "candidato_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest(), "faltam": missing,
               "linhas_que_leem_pasta_de_cima": {l: lines[l - 1].strip()[:240] for l in parents}}, f, ensure_ascii=False, indent=1)
print("nomes citados", len(cited), "candidatos a entrada que faltam", len(missing))
for v, rs in sorted(missing.items(), key=lambda z: (z[1][0]["onde"], z[0])):
    r = rs[0]
    print(f"  {r['onde']:13} {r['tipo']:7} {r['bytes'] or ''} {v[:70]} <- {', '.join(r['citado_em'][:3])[:120]}")
print("--- linhas que sobem de pasta")
for l in parents:
    print(" ", l, lines[l - 1].strip()[:200])
print(out)
