# -*- coding: utf-8 -*-
"""Grava por bytes a ordem do operador de 23/12/2026 à custódia (sessão claude-site-custodia): o gatilho da custódia da v419.
Só acréscimo: recusa se o arquivo existir com outros bytes."""
import hashlib
import os
import sys
from pathlib import Path

FALA = "daqui a pouco chegará o handoff da v419, atualize tudo"
VERB = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_23dez_daqui_a_pouco_chegara_o_handoff_da_v419_atualize_tudo_verbatim.txt")


def main():
    b = FALA.encode("utf-8")
    if VERB.exists():
        if VERB.read_bytes() == b:
            print("ja existe, igual:", VERB.name, hashlib.sha256(b).hexdigest()[:16])
            return 0
        print("RECUSA: existe com outros bytes:", VERB)
        return 20
    tmp = VERB.with_name(VERB.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, VERB)
    assert VERB.read_bytes() == b
    print("gravado:", VERB, len(b), "B, sha16", hashlib.sha256(b).hexdigest()[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main())
