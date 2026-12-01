# -*- coding: utf-8 -*-
"""guarda_privada_v415.py -- the house guard of private material, BEFORE the installation and the handoff (mold: v413\\guarda_privada_v413.py).
It runs the SAME count as the G1 (custodia_g1.espelho_pares.carregar_marcadores_privados and guarda_conta; the rule of E03: a new artifact cannot have
MORE hits than its pair in the mirror, the_boundary with v413 published; exempt names only by the operator's decision for the version,
decisoes\\TERMO_PRIVADO_ISENTO_v415.json, checked as the G1 checks it) over:
  --fase pre (before the run): the candidate um.py (CANDIDATO_v415.json), every kernel file the candidate embeds that is new or changed against
                              the sealed v413 (written from the embedded text itself), and the pages that the candidates pinned (v415, and v414 that
                              was never published);
  --fase pos (after the run and the diffs, BEFORE the installation in Nos): the run folder C:\\t\\k415\\rodada -- every file the seal pins, the seal,
                              the sidecar, the declared texts, the captures, the stdout of v415, the new and changed kernel files and the root -- and the
                              two diffs of v415.
It NEVER prints nor writes any pattern: only counts; for a barred artifact, the ORDER NUMBERS of the markers that grew (house term n / private
marker n), as the custody already names them. Receipt GUARDA_PRIVADA_v415_<fase>.json in this folder. Exit 0 only with zero new terms; with a new
term, exit 1: the decision is the author's (the term leaves before the seal, or his words by bytes, with the exact names, go with the delivery)."""
import ast
import hashlib
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
CEN = Path(r"C:\IALD\Central de Patentes")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import espelho_pares as EP  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

V = Path(__file__).resolve().parent
V414 = V.parent / "v414"
C = Caminhos({})
ESPD = C.ESP
NOS = C.NOS
RUN = Path(r"C:\t\k415\rodada")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
arg = lambda k: (sys.argv[sys.argv.index(k) + 1] if k in sys.argv and sys.argv.index(k) + 1 < len(sys.argv) else None)
CAN = json.loads((V / "CANDIDATO_v415.json").read_text(encoding="utf-8"))
CAN14 = json.loads((V414 / "CANDIDATO_v414.json").read_text(encoding="utf-8"))


def isentos_v415():
    p = C.G1 / "decisoes" / "TERMO_PRIVADO_ISENTO_v415.json"
    if not p.is_file():
        return ()
    d = json.loads(p.read_text(encoding="utf-8"))
    vb = Path(str(d.get("ordem", "")))
    vb = vb if vb.is_absolute() else C.CEN / vb
    assert d.get("versao") == "v415" and vb.is_file() and sha(vb) == d.get("ordem_sha256"), "the v415 exempt-names decision does not check (version or words by sha256)"
    nomes = tuple(d.get("nomes_exatos") or ())
    assert nomes and all(isinstance(s, str) and len(s) >= 12 for s in nomes), "exempt names empty or short"
    return nomes


def por_marcador(p, pats, isen):
    t = Path(p).read_bytes().decode("utf-8", "replace") if Path(p).is_file() else ""
    for s in isen:
        t = t.replace(s, " ")
    return [len(g.findall(t)) for g in pats]


def varrer(pares, priv, isen):
    pats = list(EP.GUARDA) + list(priv)
    n_casa = len(EP.GUARDA)
    out = []
    for nome, src, dst, tipo in pares:
        nn = EP.guarda_conta(src, priv, isen)
        nv = EP.guarda_conta(dst, priv, isen) if dst is not None and Path(dst).is_file() else 0
        assert nn is not None, ("reading failed (fail-closed)", nome)
        x = {"artefato": nome, "tipo": tipo, "fonte": str(src), "par_no_espelho": str(dst) if dst else None, "par_existe": bool(dst is not None and Path(dst).is_file()),
             "ocorrencias_novo": nn, "ocorrencias_espelho": nv or 0, "barrado": bool(nn and nn > (nv or 0))}
        if x["barrado"]:
            a, b = por_marcador(src, pats, isen), por_marcador(dst, pats, isen) if x["par_existe"] else [0] * len(pats)
            x["cresceram"] = [("termo da casa %d" % (i + 1)) if i < n_casa else ("marcador privado %d" % (i - n_casa + 1)) for i in range(len(pats)) if a[i] > b[i]]
        out.append(x)
    return out


def embutido(raw):
    lines = raw.decode("utf-8").splitlines(keepends=True)
    i0 = [i for i, l in enumerate(lines) if l.startswith("_EMBEDDED_KERNEL_FILES = {")]
    assert len(i0) == 1, i0
    j = i0[0] + 1
    while lines[j].rstrip("\r\n") != "}":
        j += 1
    return ast.literal_eval("".join(lines[i0[0]:j + 1]).split("=", 1)[1].strip())


def kernel_novo_ou_mudado(cand_raw):
    """The kernel files of the candidate that are new or changed against the sealed v413 (the um.py in Nos while it is v413, or the mirror's)."""
    base = NOS / "um.py"
    if sha(base) != CAN["base_sha256"]:
        base = ESPD / "um.py"
    assert sha(base) == CAN["base_sha256"], "neither Nos nor the mirror holds the sealed v413 um.py of the candidate"
    E0, E1 = embutido(base.read_bytes()), embutido(cand_raw)
    rels = sorted(k for k in E1 if k not in E0 or E0[k] != E1[k])
    assert "TGLExt.lean" in rels and not (set(E0) - set(E1)), "the root did not change or a kernel file was removed"
    return E1, rels


def paginas():
    P = []
    for lg, n in (("pt", "O_QUE_FICA_CLARO_v415.md"), ("en", "O_QUE_FICA_CLARO_v415_en.md")):
        p = V / "o_que_fica_claro_v415" / n
        assert sha(p) == CAN["paginas"][lg], ("the v415 page is not the one the candidate pinned", lg)
        P.append(("pagina v415 " + lg, p, None, "PAGINA"))
    for lg in ("pt", "en"):
        achou = [p for p in sorted((V414 / "o_que_fica_claro_v414").glob("O_QUE_FICA_CLARO_v414_R*.md")) if sha(p) == CAN14["paginas"][lg]]
        assert len(achou) == 1, ("the v414 page pinned by the v414 candidate was not found (exactly one)", lg)
        P.append(("pagina v414 " + lg, achou[0], None, "PAGINA"))
    return P


def pares_pre(tmpdir):
    cand = Path(CAN["candidato"])
    raw = cand.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == CAN["sha256"], "the candidate on disk is not the manifest's"
    P = [("um.py (candidato)", cand, ESPD / "um.py", "SELADO")]
    E1, rels = kernel_novo_ou_mudado(raw)
    for rel in rels:
        t = Path(tmpdir) / Path(*rel.split("/"))
        t.parent.mkdir(parents=True, exist_ok=True)
        t.write_bytes(E1[rel].encode("utf-8"))
        P.append(("kernel " + rel, t, ESPD / "Lean" / "tgl_kernel" / Path(*rel.split("/")), "KERNEL"))
    return P + paginas()


def pares_pos():
    selo = json.loads((RUN / "um_absoluto_selo.json").read_text(encoding="utf-8"))
    assert selo.get("um_version") == "v415" and selo["sha256"]["um.py"] == CAN["sha256"], "the run folder does not hold the sealed v415 of the candidate"
    P = []
    for nome in selo["sha256"]:
        sub = EP.DESTINO_SELADOS.get(nome)
        P.append((nome, RUN / nome, (ESPD / sub / nome) if sub else (ESPD / nome), "SELADO"))
    for nome in ("um_absoluto_selo.json", "um_absoluto_selo_acom.json", "um_absoluto_pt.txt", "um_absoluto_en.txt"):
        P.append((nome, RUN / nome, ESPD / nome, "DECLARADO"))
    for p in sorted(RUN.glob("tgl_kernel_*capture*.txt")):
        if ".bak_" not in p.name:
            P.append((p.name, p, ESPD / "rodadas" / p.name, "CAPTURA"))
    for p in sorted(RUN.glob("tgl_v415_final_probe_*")):   # the probes of the final degree and their captures: they go to the Nós too
        if ".bak_" not in p.name:
            P.append((p.name, p, ESPD / "rodadas" / p.name, "CAPTURA"))
    P.append(("rodada_v415_stdout.txt", RUN / "rodada_v415_stdout.txt", ESPD / "rodadas" / "rodada_v415_stdout.txt", "STDOUT"))
    _, rels = kernel_novo_ou_mudado((RUN / "um.py").read_bytes())
    for rel in rels:
        P.append(("kernel " + rel, RUN / "tgl_kernel" / Path(*rel.split("/")), ESPD / "Lean" / "tgl_kernel" / Path(*rel.split("/")), "KERNEL"))
    for n in ("DIFF_v413_v415.diff", "DIFF_KERNEL_v415.txt"):
        assert (V / n).is_file(), ("the diffs of v415 come before the post guard (diffs_v415.py)", n)
        P.append((n, V / n, ESPD / "diferencas_v415" / n, "DIFF"))
    return P


priv = EP.carregar_marcadores_privados()
isen = isentos_v415()
assert priv and EP.GUARDA, "guard without markers"
fase = arg("--fase") or "pre"
assert fase in ("pre", "pos"), "--fase pre|pos"
tmpdir = tempfile.mkdtemp(prefix="guarda_v415_")
try:
    res = varrer(pares_pre(tmpdir) if fase == "pre" else pares_pos(), priv, isen)
finally:
    shutil.rmtree(tmpdir, ignore_errors=True)
for x in res:                                   # the temporary copies of the embedded kernel are named by their kernel path, not by the temp folder
    if x["fonte"].startswith(tmpdir):
        x["fonte"] = "(texto embutido no candidato) " + x["artefato"][len("kernel "):]
barr = [x for x in res if x["barrado"]]
rec = {"quando": time.strftime("%Y-%m-%d %H:%M:%S"), "fase": fase, "candidato_sha256": CAN["sha256"], "espelho": str(ESPD), "n_artefatos": len(res),
       "termos_novos": len(barr), "excesso_total": sum(x["ocorrencias_novo"] - x["ocorrencias_espelho"] for x in barr), "barrados": barr, "artefatos": res,
       "n_termos_da_casa": len(EP.GUARDA), "n_marcadores_privados": len(priv), "isentos_v415": len(isen),
       "regra": "a do E03 da G1 (espelho._ap_e03): ocorrencias_novo > ocorrencias_espelho barra; so' contagens, nenhum padrao impresso ou gravado"}
out = V / ("GUARDA_PRIVADA_v415_%s.json" % fase)
if out.exists():
    out.with_name(out.name + ".bak_" + time.strftime("%Y%m%d_%H%M%S")).write_bytes(out.read_bytes())
tmp = out.with_name(out.name + ".tmp")
tmp.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
tmp.replace(out)
print("GUARDA PRIVADA v415 (%s): %d artefatos | termos novos: %d%s | recibo %s" % (
    fase, len(res), len(barr), (" -> " + "; ".join("%s (%s)" % (x["artefato"], ", ".join(x["cresceram"])) for x in barr)) if barr else "", out.name))
sys.exit(0 if not barr else 1)
