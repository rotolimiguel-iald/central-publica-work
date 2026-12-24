# -*- coding: utf-8 -*-
"""escrever_trocas_v420.py -- (by hand) writes trocas_v420.json, the table of the declared changes of COMMENTS the assembler
(montar_prs_v420.py) applies to the modules of the v420. Each change was written by reading the comment; the code is never touched (the
assembler checks that the clean form and the integrated form have the same code).
The v420 table has two changes, both in Fronteira418.APonteDaLegendreEORelogioDoPiso: the comment says «o relógio do operador» where
the operator is the operator of the frontier (the module's own title and the docstring of the theorem say «do operador da fronteira»);
the gate of the author's mark reads «do operador» alone as a mark of who spoke, so the comment says the object by its whole name.
usage: python -I -B -X utf8 escrever_trocas_v420.py"""
import datetime
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "trocas_v420.json")
M2 = "Fronteira418.APonteDaLegendreEORelogioDoPiso"
TAB = {
    "contrato": "TROCAS_v420_R1",
    "trocas": {
        M2: [
            ["não tem relógio; o relógio do operador é o primeiro ato",
             "não tem relógio; o relógio do operador\n   da fronteira é o primeiro ato", 1],
            ["## 5. O relógio do operador: o piso assintótico",
             "## 5. O relógio do operador da fronteira: o piso assintótico", 1],
        ],
    },
    "porque": {
        M2: ("nos dois comentarios o operador e' o operador da fronteira (o titulo do modulo e a docstring do teorema o_relogio_do_operador "
             "dizem «do operador da fronteira»); o portao da marca de autoria le «do operador» sozinho como marca de quem falou; a troca "
             "diz o objeto pelo nome inteiro e nao muda codigo"),
    },
}


def main():
    b = (json.dumps(TAB, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.isfile(P) and open(P, "rb").read() != b:
        open("%s.bak_%s" % (P, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(open(P, "rb").read())
    with open(P + ".tmp", "wb") as fh:
        fh.write(b)
    assert open(P + ".tmp", "rb").read() == b
    os.replace(P + ".tmp", P)
    print("trocas_v420.json: %d B | sha16 %s | %d troca(s) em %d modulo(s)" % (len(b), hashlib.sha256(b).hexdigest()[:16],
                                                                              sum(len(v) for v in TAB["trocas"].values()), len(TAB["trocas"])))


if __name__ == "__main__":
    main()
