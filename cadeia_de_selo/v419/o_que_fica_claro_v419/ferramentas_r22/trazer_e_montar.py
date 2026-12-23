# -*- coding: utf-8 -*-
"""Step 1 (trazer): copies, byte for byte, Lean files from another working folder into a staging
folder, recording size, sha256 and mtime in PROCEDENCIA.json; refuses to overwrite a staged file
whose bytes differ; reports tokens that would run code at compile time.
Step 2 (montar): concatenates Lean files into one scratch file: the imports that are not among the
concatenated modules go to the top, the bodies follow in the order given.

Usage:
  python -I -B -X utf8 trazer_e_montar.py trazer <source folder> <staging folder> <name.lean> [...]
  python -I -B -X utf8 trazer_e_montar.py montar <output.lean> <file.lean> [...]
"""
import datetime
import hashlib
import json
import os
import re
import sys

FORBIDDEN = ("#eval", "run_cmd", "initialize", "unsafe ", "IO.", "elab ", "macro ", "syntax ",
             "import Lean", "open Lean", "native_decide", "sorry", "admit", "implemented_by",
             "extern", "axiom ")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def trazer(src, dst, names):
    os.makedirs(dst, exist_ok=True)
    rec_path = os.path.join(dst, "PROCEDENCIA.json")
    rec = {}
    if os.path.isfile(rec_path):
        rec = json.loads(open(rec_path, "rb").read().decode("utf-8"))
    for name in names:
        s = os.path.join(src, name)
        raw = open(s, "rb").read()
        d = os.path.join(dst, name)
        if os.path.isfile(d):
            old = open(d, "rb").read()
            if old != raw:
                print("RECUSADO: %s ja esta na area com outros bytes (%s != %s)" % (
                    name, sha(old)[:16], sha(raw)[:16]))
                sys.exit(3)
        else:
            tmp = d + ".tmp"
            with open(tmp, "wb") as fh:
                fh.write(raw)
            if open(tmp, "rb").read() != raw:
                print("FALHA de escrita em", name)
                sys.exit(4)
            os.replace(tmp, d)
        text = raw.decode("utf-8")
        hits = []
        for ln in text.split("\n"):
            st = ln.strip()
            if st.startswith("--"):
                continue
            for w in FORBIDDEN:
                if w in ln:
                    hits.append(w.strip())
        rec[name] = {
            "origem": s.replace("\\", "/"),
            "bytes": len(raw),
            "sha256": sha(raw),
            "mtime_da_origem": datetime.datetime.fromtimestamp(os.path.getmtime(s)).strftime(
                "%Y-%m-%d %H:%M:%S"),
            "trazido_em": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "palavras_que_rodam_codigo": sorted(set(hits)),
        }
        print("%s | %d B | sha16 %s | palavras: %s" % (
            name, len(raw), sha(raw)[:16], sorted(set(hits)) or "nenhuma"))
    tmp = rec_path + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    os.replace(tmp, rec_path)


def montar(out, files):
    mods = set()
    for f in files:
        base = os.path.basename(f)[:-len(".lean")]
        mods.add(base.split("_com_axiomas")[0])
    imports = []
    bodies = []
    for f in files:
        text = open(f, "rb").read().decode("utf-8")
        body = []
        for ln in text.split("\n"):
            m = re.match(r"^import\s+(\S+)\s*$", ln)
            if m:
                last = m.group(1).split(".")[-1]
                if last not in mods and m.group(1) not in imports:
                    imports.append(m.group(1))
                continue
            body.append(ln)
        bodies.append("-- ===== %s =====\n" % os.path.basename(f) + "\n".join(body))
    data = ("\n".join("import " + i for i in imports) + "\n\n" + "\n\n".join(bodies) + "\n").encode(
        "utf-8")
    tmp = out + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, out)
    print("montado %s | %d B | sha16 %s | imports: %s" % (
        os.path.basename(out), len(data), sha(data)[:16], ", ".join(imports)))


def main():
    if len(sys.argv) >= 5 and sys.argv[1] == "trazer":
        trazer(sys.argv[2], sys.argv[3], sys.argv[4:])
    elif len(sys.argv) >= 4 and sys.argv[1] == "montar":
        montar(sys.argv[2], sys.argv[3:])
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    main()
