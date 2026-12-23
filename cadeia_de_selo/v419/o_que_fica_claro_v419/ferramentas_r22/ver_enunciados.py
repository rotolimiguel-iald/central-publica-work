# -*- coding: utf-8 -*-
"""Prints, for each Lean file given, the module docstring and every declaration's
doc comment and statement (up to the ':=' that opens the body), without the proofs.
Read-only. Usage: python -I -B -X utf8 ver_enunciados.py <file.lean> [...]"""
import hashlib
import re
import sys

DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+|noncomputable\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|instance|class|axiom|opaque)\b")


def statement(lines, i):
    """Collect the signature starting at line i until the line that carries ':='
    at bracket depth zero (or 'where' for structures)."""
    out = []
    depth = 0
    j = i
    while j < len(lines) and len(out) < 40:
        ln = lines[j]
        out.append(ln)
        k = 0
        done = False
        while k < len(ln):
            ch = ln[k]
            if ch in "([{⟨":
                depth += 1
            elif ch in ")]}⟩":
                depth -= 1
            elif ln.startswith(":=", k) and depth <= 0:
                done = True
                break
            k += 1
        if done or re.search(r"\bwhere\s*$", ln):
            break
        j += 1
    return out, j


def main():
    for path in sys.argv[1:]:
        raw = open(path, "rb").read()
        text = raw.decode("utf-8")
        lines = text.split("\n")
        print("=" * 100)
        print("%s | %d B | sha16 %s | %d linhas" % (
            path.replace("\\", "/").split("/")[-1], len(raw),
            hashlib.sha256(raw).hexdigest()[:16], len(lines)))
        for word in ("sorry", "admit", "axiom ", "native_decide", "#eval", "run_cmd", "IO."):
            n = sum(1 for ln in lines if word in ln and not ln.lstrip().startswith("--"))
            if n:
                print("  !! '%s' em %d linha(s)" % (word.strip(), n))
        i = 0
        counts = {}
        while i < len(lines):
            ln = lines[i]
            if ln.startswith("/-!"):
                j = i
                while j < len(lines) and "-/" not in lines[j]:
                    j += 1
                print("\n".join(lines[i:j + 1]))
                i = j + 1
                continue
            if ln.startswith("/--"):
                j = i
                while j < len(lines) and "-/" not in lines[j]:
                    j += 1
                doc = lines[i:j + 1]
                k = j + 1
                if k < len(lines) and DECL.match(lines[k]):
                    kind = DECL.match(lines[k]).group(1)
                    counts[kind] = counts.get(kind, 0) + 1
                    st, end = statement(lines, k)
                    print("\n".join(doc))
                    print("\n".join(st))
                    print()
                    i = end + 1
                    continue
                i = j + 1
                continue
            m = DECL.match(ln)
            if m:
                counts[m.group(1)] = counts.get(m.group(1), 0) + 1
                st, end = statement(lines, i)
                print("\n".join(st))
                print()
                i = end + 1
                continue
            if ln.startswith("import ") or ln.startswith("namespace ") or ln.startswith("#print axioms"):
                print(ln)
            i += 1
        print("  contagem:", ", ".join("%s %d" % kv for kv in sorted(counts.items())))


if __name__ == "__main__":
    main()
