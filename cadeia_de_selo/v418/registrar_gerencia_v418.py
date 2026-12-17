# -*- coding: utf-8 -*-
"""registrar_gerencia_v418.py -- the manifest of the manager's own modules of the v418 (gerencia_v418\\TGLExt\\...).
A module of the manager enters the candidate beside the modules of the PRs only through this manifest: its sha256 and git blob, its
theorems, its imports, the order of the operator that asked for it (by bytes), and the receipt of its compilation against the built
sandbox of the candidate (gerencia_v418\\compilacao\\<Modulo>_compilar_N.log: rc 0, no error, no warning, no sorry, every
`#print axioms` line inside the trio). The montador (montar_prs_v418.py) reads this manifest and checks every sha256 again.
Refuses to write when any check fails. usage: python -I -B -X utf8 registrar_gerencia_v418.py"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "gerencia_v418")
OUT = os.path.join(G, "MANIFESTO_GERENCIA_v418.json")
ORDEM = os.path.join(r"C:\IALD\Central de Patentes\work\cunhagens_13out",
                     "OPERADOR_16dez_sim_pode_lancar_a_completa_e_provar_o_piso_no_kernel_depois_de_rodar_a_curta_e_tudo_bater_pode_prosseguir_com_tudo_verbatim.txt")
ORDEM_SHA256 = "3c7fe37d6e1978b30d255ff5eb5db1d4cb046bc967a84ac6faf694bcdc3c2cbf"
TRIO = {"propext", "Classical.choice", "Quot.sound"}
rd = lambda p: open(p, "rb").read()  # noqa: E731
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def git_blob(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def main():
    ob = rd(ORDEM)
    assert sha(ob) == ORDEM_SHA256, "the order of the operator is not the one pinned here"
    mods = []
    for p in sorted(glob.glob(os.path.join(G, "TGLExt", "**", "*.lean"), recursive=True)):
        rel = os.path.relpath(p, G).replace(os.sep, "/")
        name = rel[7:-5].replace("/", ".")
        b = rd(p)
        assert b"\r" not in b, ("CR in a manager source", rel)
        src = b.decode("utf-8")
        thms = re.findall(r"(?m)^(?:theorem|lemma)\s+(\S+)", src)
        ns = re.search(r"(?m)^namespace\s+(\S+)", src)
        assert ns, ("no namespace", rel)
        imps = re.findall(r"(?m)^import\s+(\S+)", src)
        logs = sorted(glob.glob(os.path.join(G, "compilacao", name.replace(".", "_") + "_compilar_*.log")),
                      key=lambda q: int(re.search(r"_(\d+)\.log$", q).group(1)))
        assert logs, ("no compilation receipt", name)
        lg = rd(logs[-1]).decode("utf-8", "replace")
        last = [ln for ln in lg.splitlines() if ln.strip()][-1]
        assert re.fullmatch(r"rc=0 em \d+ s", last.strip()), ("the compilation did not end with rc 0", name, last)
        assert not re.search(r"(?i)\berror\b|\bwarning\b|declaration uses 'sorry'|sorryAx", lg), ("the compilation log has an error, a warning or a sorry", name)
        ax = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", lg)
        printed = {a for a, _ in ax}
        full = {"%s.%s" % (ns.group(1), t) for t in thms}
        assert printed == full, ("the receipt does not print the axioms of every theorem", sorted(full ^ printed))
        fora = sorted({x.strip() for _, lst in ax for x in lst.split(",") if x.strip()} - TRIO)
        assert not fora, ("an axiom outside the trio", name, fora)
        # the receipt was made from these bytes: the source compiled is the scratch copy, checked equal when it was copied here
        mods.append({"rel": rel, "modulo": name, "sha256": sha(b), "git_blob": git_blob(b), "bytes": len(b), "teoremas": len(thms),
                     "nomes": thms, "imports": imps, "compilacao": {"log": logs[-1], "sha256": sha(rd(logs[-1])), "ultima_linha": last.strip(),
                                                                     "axiomas": sorted(set(x.strip() for _, lst in ax for x in lst.split(",")))}})
    assert mods, "no manager module"
    rec = {"contrato": "MANIFESTO_GERENCIA_v418_R1", "quando": datetime.datetime.now().isoformat(timespec="seconds"),
           "autor": "claude-c1 (gerencia)", "ordem_do_operador": {"arquivo": ORDEM, "sha256": ORDEM_SHA256},
           "sandbox_da_compilacao": r"C:\t\k418\final (lean direto com LEAN_PATH; so' leitura)", "modulos": mods}
    bts = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if os.path.exists(OUT):
        open("%s.bak_%s" % (OUT, datetime.datetime.now().strftime("%Y%m%d_%H%M%S")), "wb").write(rd(OUT))
    open(OUT + ".tmp", "wb").write(bts)
    assert rd(OUT + ".tmp") == bts
    os.replace(OUT + ".tmp", OUT)
    for m in mods:
        print("%s | %d teoremas | sha16 %s | %s" % (m["modulo"], m["teoremas"], m["sha256"][:16], m["compilacao"]["ultima_linha"]))
    print("MANIFESTO_GERENCIA_v418.json sha16 %s" % sha(bts)[:16])


if __name__ == "__main__":
    main()
