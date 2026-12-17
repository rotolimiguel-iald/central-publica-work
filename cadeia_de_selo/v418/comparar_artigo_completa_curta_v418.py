# -*- coding: utf-8 -*-
# DERIVED by hand from v417\comparar_artigo_completa_curta_v417.py (only the version and the folders change).
"""comparar_artigo_completa_curta_v418.py -- reads the article emitted by the complete run (C:\\t\\k418\\rodada) and by the short run
(C:\\t\\k418\\curta), PT and EN, and prints, line by line, what differs. Read-only; writes COMPARACAO_ARTIGO_COMPLETA_CURTA_v418.json
beside this file (counts and the differing lines), for the manager's final reading.
usage: python -I -B -X utf8 comparar_artigo_completa_curta_v418.py"""
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
RUN, CUR = Path(r"C:\t\k418\rodada"), Path(r"C:\t\k418\curta")
out = {"completa": str(RUN), "curta": str(CUR), "idiomas": {}}


# the clock of each run, read from line 5 of its own article (the date and the time of the run), in the two forms the article prints it
def relogio(linhas):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2}) (\d{2}:\d{2}:\d{2})", linhas[4])
    assert m, linhas[4]
    return ["%s-%s-%s %s" % m.groups(), "%s/%s %s" % (m.group(3), m.group(2), m.group(4))]


for lang in ("pt", "en"):
    a_p, b_p = CUR / ("um_absoluto_%s.txt" % lang), RUN / ("um_absoluto_%s.txt" % lang)
    a_b, b_b = a_p.read_bytes(), b_p.read_bytes()
    a0 = a_b.decode("utf-8").replace("\r\n", "\n").split("\n")
    b0 = b_b.decode("utf-8").replace("\r\n", "\n").split("\n")
    ra, rb_ = relogio(a0), relogio(b0)
    n_relogio = sum(1 for x, y in zip(a0, b0) if x != y) if len(a0) == len(b0) else None
    a = [x.replace(ra[0], "<RELOGIO>").replace(ra[1], "<RELOGIO_CURTO>") for x in a0]
    b = [x.replace(rb_[0], "<RELOGIO>").replace(rb_[1], "<RELOGIO_CURTO>") for x in b0]
    print("== %s: relogio da curta %s ; da completa %s ; linhas diferentes antes de tirar o relogio: %s" % (lang.upper(), ra, rb_, n_relogio))
    difs = []
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            difs.append({"tag": tag, "curta": [[i + 1, a[i]] for i in range(i1, i2)], "completa": [[j + 1, b[j]] for j in range(j1, j2)]})
    n_cur = sum(len(d["curta"]) for d in difs)
    n_com = sum(len(d["completa"]) for d in difs)
    out["idiomas"][lang] = {"curta_sha256": hashlib.sha256(a_b).hexdigest(), "completa_sha256": hashlib.sha256(b_b).hexdigest(),
                            "linhas_curta": len(a), "linhas_completa": len(b), "blocos_diferentes": len(difs),
                            "linhas_diferentes_curta": n_cur, "linhas_diferentes_completa": n_com, "diferencas": difs}
    print("== %s: curta %d linhas (%s), completa %d linhas (%s); blocos diferentes %d; linhas %d / %d"
          % (lang.upper(), len(a), hashlib.sha256(a_b).hexdigest()[:16], len(b), hashlib.sha256(b_b).hexdigest()[:16], len(difs), n_cur, n_com))
    for d in difs:
        for n, t in d["curta"]:
            print("  - curta    %5d: %s" % (n, t[:330]))
        for n, t in d["completa"]:
            print("  + completa %5d: %s" % (n, t[:330]))
        print("  ..")
dst = HERE / "COMPARACAO_ARTIGO_COMPLETA_CURTA_v418.json"
tmp = dst.with_suffix(".json.tmp")
tmp.write_bytes(json.dumps(out, ensure_ascii=False, indent=1).encode("utf-8"))
assert tmp.stat().st_size > 200
tmp.replace(dst)
print("gravado:", dst.name, hashlib.sha256(dst.read_bytes()).hexdigest()[:16])
