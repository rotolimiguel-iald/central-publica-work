# -*- coding: utf-8 -*-
"""conferir_pedras_limpas_v415.py -- the gate of the clean (kernel) form of every v415 stone, before it enters PEDRAS_v415.json.

For each stone: the clean file (v415\\pedras_limpas\\TGLExt\\<Name>.lean) and its integrated base (the Kimi workshop file with the
bare imports renamed to TGLExt.* and the #print lines removed, as compilar_pedras_v415.py writes it in C:\\t\\k415\\oficina_v415\\
src\\TGLExt) must have the SAME CODE once comments and whitespace are stripped; the clean file must carry no history (dates,
authors, revisions, how it was found) and none of the tokens the um.py forbids in kernel sources.
usage: python -X utf8 conferir_pedras_limpas_v415.py <Name> [<Name> ...]   -> prints one line per stone; exit 0 only if all pass."""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CLEAN = os.path.join(HERE, "pedras_limpas", "TGLExt")
BASE = r"C:\t\k415\oficina_v415\src\TGLExt"
OFI = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi"
FORBIDDEN = ["sorry", "admit", "axiom", "native_decide", "unsafe"]
HIST = re.compile(r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|\bKimi\b|operador|gerência|gerencia|Codex|\bR[0-9]\b|NOTA D[OA]|PROVIS[OÓ]RI|candidat|sess[aã]o|"
                  r"cust[oó]dia|revisor|revis[aã]o de terceiro|\bparte [0-9]\b|ORDEM \d|achad[oa]s? \d", re.I)


def strip(src):
    out, i, n, depth, in_str = [], 0, len(src), 0, False
    while i < n:
        c = src[i]
        if depth == 0 and in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(src[i + 1])
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if src.startswith("/-", i):
            depth += 1
            i += 2
            continue
        if depth > 0:
            if src.startswith("-/", i):
                depth -= 1
                i += 2
                continue
            i += 1
            continue
        if src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        if c == '"':
            in_str = True
        out.append(c)
        i += 1
    assert depth == 0, "unbalanced block comment"
    return "".join(out)


def comments(src):
    code = strip(src)
    return src  # the whole text is scanned for history; code identifiers are checked against the base below


ok_all = True
for name in sys.argv[1:]:
    cp, bp = os.path.join(CLEAN, name + ".lean"), os.path.join(BASE, name + ".lean")
    c, b = open(cp, encoding="utf-8").read(), open(bp, encoding="utf-8").read()
    cc, bc = strip(c), strip(b)
    same = re.sub(r"\s+", "", cc) == re.sub(r"\s+", "", bc)
    hist = sorted(set(m.group(0) for m in HIST.finditer(c) if m.group(0) not in re.sub(r"\s+", " ", cc)))
    forb = [t for t in FORBIDDEN if re.search(r"\b%s\b" % re.escape(t), cc)]
    crlf = c.count("\r\n")
    ofi = hashlib.sha256(open(os.path.join(OFI, name + ".lean"), "rb").read()).hexdigest()
    ok = same and not hist and not forb
    ok_all &= ok
    print("%-28s codigo_igual=%s historia=%s proibidos=%s sha_limpa=%s sha_oficina=%s" % (
        name, same, hist or "-", forb or "-", hashlib.sha256(open(cp, "rb").read()).hexdigest()[:16], ofi[:16]))
sys.exit(0 if ok_all else 2)
