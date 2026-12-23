# -*- coding: utf-8 -*-
"""Writes, for each Lean file of an origin folder, a copy whose only difference is the line ending (CRLF -> LF),
and reports sizes, hashes and the count of line endings. Refuses if the origin has a CR that is not followed by LF,
and refuses to overwrite a copy with other bytes.
usage: python -I -B -X utf8 copiar_lf.py <origin folder> <destination folder> <name.lean> [...]"""
import hashlib
import os
import sys


def main():
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    for name in sys.argv[3:]:
        b = open(os.path.join(src, name), "rb").read()
        crlf = b.count(b"\r\n")
        assert b.count(b"\r") == crlf, ("a CR that is not part of a CRLF", name)
        lf = b.replace(b"\r\n", b"\n")
        assert lf.replace(b"\n", b"\r\n") == b or crlf == 0, ("mixed line endings: the copy would not be reversible", name)
        b.decode("utf-8")
        d = os.path.join(dst, name)
        if os.path.exists(d):
            assert open(d, "rb").read() == lf, ("the destination holds other bytes", name)
        else:
            with open(d + ".tmp", "wb") as fh:
                fh.write(lf)
            assert open(d + ".tmp", "rb").read() == lf
            os.replace(d + ".tmp", d)
        print("%s | origem %d B sha16 %s | CRLF %d | copia LF %d B sha16 %s | linhas %d" % (
            name, len(b), hashlib.sha256(b).hexdigest()[:16], crlf, len(lf), hashlib.sha256(lf).hexdigest()[:16],
            lf.count(b"\n")))


if __name__ == "__main__":
    main()
