# -*- coding: utf-8 -*-
"""selo_por_heranca_v417.py -- THE SEAL OF AN INTERMEDIATE VERSION (the author's order of 01/12/2026, by bytes in work\\cunhagens_13out: the v417
runs the short run and is published). What the program already has: since the v321 a run that reuses rites by key is an intermediate run and the
seal says so (rite_checkpoints); since the v386 the quantum pillar is reused by key when it is not the object of the version. What is missing:
since the v414 the seal is shown only if the fail-closed selftest PASSED in that same run. This tool adds the third state, INHERITED, and only
under conditions the program itself checks, fail-closed:
  (1) the seal of the base version, read from the path given in TGL_BASE_SEAL, has the sha256 pinned in the program, says the base version,
      pins the base um.py, says FAIL_CLOSED_SELFTEST_PASSED and says the run was complete (no rite reused);
  (2) the source of every function reachable from verify_tgl_kernel_formalization is, byte for byte, the one of the base program (one sha256
      over the blocks, taken with the same routine at generation and at run time);
  (3) the file the selftest tampers with (TGL/HalfNat.lean) and the toolchain file, as materialised, have the sha256 of the base kernel.
Any condition missing: the selftest RUNS, as always. On a machine without the base seal (a third party's) the selftest runs. The seal carries
the state and, when inherited, the block that names the base (selftest_inheritance_v417).

It does NOT touch the registers by specification (the check u3 of arquivo_unico_v414, «the pillar was computed in this run», becomes the
operator `em` with both modes at the assembly of the candidate), nor the installer, nor the custody tool, nor the app: those read the seal and
are changed where they live.

Commands (nothing is written in Nos):
  --analisar   the closure of the kernel verification in the base program: how many functions, their names, the sha256
  --ensaiar    applies the patches to the base program IN MEMORY, compiles the patched text, and exercises the inherited selftest in an
               isolated namespace: inherits with the real base seal; refuses with the env off, with a wrong seal, with a changed audit source
usage: python -B -X utf8 selo_por_heranca_v417.py --analisar | --ensaiar"""
import ast
import hashlib
import inspect
import json
import os
import re
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
BASE_V = "v416"
RAIZ = "verify_tgl_kernel_formalization"
INHERITED = "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_%s" % BASE_V.upper()
h = lambda b: hashlib.sha256(b).hexdigest()


def linhas_de(texto):
    return texto.replace("\r\n", "\n").splitlines(keepends=True)


def indice_dos_defs(linhas):
    idx = {}
    for i, ln in enumerate(linhas):
        if ln.startswith("def "):
            m = re.match(r"def ([A-Za-z_][A-Za-z_0-9]*)\(", ln)
            if m:
                idx.setdefault(m.group(1), []).append(i)
    return idx


def bloco(linhas, idx, nome):
    k = idx.get(nome) or []
    if len(k) != 1:
        raise ValueError("DEF_NOT_UNIQUE:%s:%d" % (nome, len(k)))
    return "".join(inspect.getblock(linhas[k[0]:]))


def fecho(linhas, idx, raiz=RAIZ):
    vistos, fila = [], [raiz]
    while fila:
        n = fila.pop(0)
        if n in vistos:
            continue
        vistos.append(n)
        arv = ast.parse(bloco(linhas, idx, n))
        nomes = {x.id for x in ast.walk(arv) if isinstance(x, ast.Name)}
        for m in sorted(nomes):
            if m in idx and m not in vistos and len(idx[m]) == 1:
                fila.append(m)
    return vistos


def sha_do_fecho(linhas, idx, nomes):
    hh = hashlib.sha256()
    for n in nomes:
        hh.update(n.encode("utf-8") + b"\x00" + bloco(linhas, idx, n).encode("utf-8") + b"\x00")
    return hh.hexdigest()


# ------------------------------------------------------------------ the code that enters the program (placeholders: @@NAME@@)
CODIGO = r'''# The fail-closed selftest has three states in the seal: PASSED (exercised in this run), FAILED, and INHERITED. It is inherited only from the
# sealed complete run of the base version, and only while the audit is the same: the base seal by its sha256, the source of every function
# reachable from the kernel verification, and the two materialised files the selftest depends on. Any condition missing: the selftest runs.
_V417_BASE = @@BASE@@
_V417_AUDIT_FUNCS = @@FUNCS@@
_V417_INHERITED = "@@INHERITED@@"
_V417_SELFTEST_ACCEPTED = ("FAIL_CLOSED_SELFTEST_PASSED", _V417_INHERITED)
_V417_SELFTEST_INHERITANCE = {"state": "NOT_ASKED"}


def _v417_audit_source_sha256(text=None):
    import inspect as _insp
    if text is None:
        with open(os.path.abspath(__file__), "rb") as fh:
            text = fh.read().decode("utf-8")
    lines = text.replace("\r\n", "\n").splitlines(keepends=True)
    where = {}
    for i, ln in enumerate(lines):
        if ln.startswith("def "):
            name = ln[4:].split("(", 1)[0]
            where.setdefault(name, []).append(i)
    hh = hashlib.sha256()
    for name in _V417_AUDIT_FUNCS:
        at = where.get(name) or []
        if len(at) != 1:
            raise ValueError("DEF_NOT_UNIQUE:" + name)
        hh.update(name.encode("utf-8") + b"\x00" + "".join(_insp.getblock(lines[at[0]:])).encode("utf-8") + b"\x00")
    return hh.hexdigest()


def selftest_inherited_v417():
    """The inherited verdict, or None (then the selftest runs). Asked only by TGL_SELFTEST_INHERIT=1."""
    global _V417_SELFTEST_INHERITANCE
    if os.environ.get("TGL_SELFTEST_INHERIT") != "1":
        return None
    why = []
    try:
        with open(os.environ.get("TGL_BASE_SEAL") or "", "rb") as fh:
            raw = fh.read()
        if hashlib.sha256(raw).hexdigest() != _V417_BASE["seal_sha256"]:
            why.append("BASE_SEAL_IS_NOT_THE_PINNED_ONE")
        else:
            base = json.loads(raw)
            rc = base.get("rite_checkpoints") or {}
            if base.get("um_version") != _V417_BASE["version"]:
                why.append("BASE_SEAL_IS_OF_ANOTHER_VERSION")
            if (base.get("sha256") or {}).get("um.py") != _V417_BASE["um_py_sha256"]:
                why.append("BASE_SEAL_PINS_ANOTHER_PROGRAM")
            if base.get("fail_closed_selftest") != "FAIL_CLOSED_SELFTEST_PASSED":
                why.append("BASE_SELFTEST_NOT_PASSED")
            if not (rc.get("switch_on") is False and rc.get("reused") == 0):
                why.append("BASE_RUN_NOT_COMPLETE")
    except Exception as e:   # noqa: BLE001
        why.append("BASE_SEAL_UNREADABLE:%s" % type(e).__name__)
    try:
        if _v417_audit_source_sha256() != _V417_BASE["audit_source_sha256"]:
            why.append("AUDIT_SOURCE_IS_NOT_THE_BASES")
    except Exception as e:   # noqa: BLE001
        why.append("AUDIT_SOURCE_UNREADABLE:%s" % type(e).__name__)
    for rel, key in (("TGL/HalfNat.lean", "halfnat_sha256"), ("lean-toolchain", "toolchain_sha256")):
        try:
            with open(os.path.join(FORMAL_DIR, *rel.split("/")), "rb") as fh:
                if hashlib.sha256(fh.read()).hexdigest() != _V417_BASE[key]:
                    why.append("MATERIALISED_FILE_IS_NOT_THE_BASES:" + rel)
        except Exception as e:   # noqa: BLE001
            why.append("MATERIALISED_FILE_UNREADABLE:%s:%s" % (rel, type(e).__name__))
    if why:
        _V417_SELFTEST_INHERITANCE = {"state": "REFUSED", "reasons": why}
        print("\n[v417 autoteste] heranca RECUSADA (%s): o autoteste roda nesta rodada" % " . ".join(why))
        return None
    _V417_SELFTEST_INHERITANCE = {"state": "INHERITED", "base_version": _V417_BASE["version"], "base_seal_sha256": _V417_BASE["seal_sha256"],
                                  "base_um_py_sha256": _V417_BASE["um_py_sha256"], "base_run_id": _V417_BASE["run_id"],
                                  "audit_source_sha256": _V417_BASE["audit_source_sha256"], "audit_functions": len(_V417_AUDIT_FUNCS),
                                  "reading": "the fail-closed selftest was exercised in the sealed complete run of the base version, with the same audit; "
                                             "it was not exercised again in this run"}
    print("\n[v417 autoteste] HERDADO da rodada selada da %s (selo %s; a auditoria e' a mesma, %d funcoes, sha256 %s): nao foi re-exercitado nesta rodada"
          % (_V417_BASE["version"], _V417_BASE["seal_sha256"][:16], len(_V417_AUDIT_FUNCS), _V417_BASE["audit_source_sha256"][:16]))
    return _V417_INHERITED


'''
TROCAS = (
    # (old, new, count) -- exact text of the base program
    ('def selftest_fail_closed():\n', None, 1),   # the block above is inserted before it (handled apart)
    ('    if os.environ.get("TGL_SKIP_SELFTEST") == "1":\n'
     '        print("\\n[v31 autoteste] PULADO por TGL_SKIP_SELFTEST=1 (o fail-closed nao foi re-exercitado nesta rodada)")\n'
     '        return None\n',
     '    if os.environ.get("TGL_SKIP_SELFTEST") == "1":\n'
     '        print("\\n[v31 autoteste] PULADO por TGL_SKIP_SELFTEST=1 (o fail-closed nao foi re-exercitado nesta rodada)")\n'
     '        return None\n'
     '    _inh417 = selftest_inherited_v417()\n'
     '    if _inh417 is not None:\n'
     '        return _inh417\n', 1),
    ('    if seal.get("fail_closed_selftest") != "FAIL_CLOSED_SELFTEST_PASSED":\n'
     '        bad.append("SELFTEST_NOT_PASSED")\n',
     '    if seal.get("fail_closed_selftest") not in _V417_SELFTEST_ACCEPTED:\n'
     '        bad.append("SELFTEST_NOT_PASSED")\n'
     '    elif seal.get("fail_closed_selftest") == _V417_INHERITED and (\n'
     '            (seal.get("selftest_inheritance_v417") or {}).get("base_seal_sha256") != _V417_BASE["seal_sha256"]):\n'
     '        bad.append("SELFTEST_INHERITANCE_NOT_STATED")\n', 1),
    ('    reasons = [] if selftest == "FAIL_CLOSED_SELFTEST_PASSED" else ["SELFTEST_NOT_PASSED"]\n',
     '    reasons = [] if (selftest == "FAIL_CLOSED_SELFTEST_PASSED" or (\n'
     '        selftest == _V417_INHERITED and _V417_SELFTEST_INHERITANCE.get("state") == "INHERITED")) else ["SELFTEST_NOT_PASSED"]\n', 1),
    ('            _seal["fail_closed_selftest"] = _st\n',
     '            _seal["fail_closed_selftest"] = _st\n'
     '            if _st == _V417_INHERITED:\n'
     '                _seal["selftest_inheritance_v417"] = dict(_V417_SELFTEST_INHERITANCE)\n', 1),
)


def constantes(base_texto, selo_p, run_id, nos=NOS):
    linhas = linhas_de(base_texto)
    idx = indice_dos_defs(linhas)
    nomes = fecho(linhas, idx)
    selo_b = open(selo_p, "rb").read()
    selo = json.loads(selo_b)
    assert selo.get("um_version") == BASE_V and selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED", "the base seal is not a sealed complete run"
    base = {"version": BASE_V, "seal_sha256": h(selo_b), "um_py_sha256": selo["sha256"]["um.py"], "run_id": run_id,
            "audit_source_sha256": sha_do_fecho(linhas, idx, nomes),
            "halfnat_sha256": h(open(os.path.join(nos, "tgl_kernel", "TGL", "HalfNat.lean"), "rb").read()),
            "toolchain_sha256": h(open(os.path.join(nos, "tgl_kernel", "lean-toolchain"), "rb").read())}
    return base, nomes


def aplicar(texto, base, nomes):
    """Returns the patched text. Counts asserted; the newline style of the text is kept."""
    nl = "\r\n" if "\r\n" in texto else "\n"
    t = texto.replace("\r\n", "\n")
    assert "_V417_" not in t, "the text already carries the inheritance"
    cod = (CODIGO.replace("@@BASE@@", json.dumps(base, indent=4, sort_keys=True)).replace("@@FUNCS@@", repr(tuple(nomes))).replace("@@INHERITED@@", INHERITED))
    ancora = TROCAS[0][0]
    assert t.count(ancora) == 1, ("anchor", t.count(ancora))
    t = t.replace(ancora, cod + ancora)
    for velho, novo, n in TROCAS[1:]:
        assert t.count(velho) == n, (velho[:70], t.count(velho))
        t = t.replace(velho, novo)
    return t.replace("\n", nl)


if __name__ == "__main__":
    um = os.path.join(NOS, "um.py")
    selo_p = os.path.join(NOS, "um_absoluto_selo.json")
    raw = open(um, "rb").read()
    texto = raw.decode("utf-8")
    assert json.loads(open(selo_p, "rb").read())["sha256"]["um.py"] == h(raw), "Nos does not hold the sealed base"
    rr = [json.loads(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", BASE_V, f), "rb").read())
          for f in os.listdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", BASE_V)) if re.fullmatch(r"RODADA_%s_[0-9a-f]{32}\.json" % BASE_V, f)]
    rr = [r for r in rr if r.get("candidato_sha256") == h(raw) and r.get("rc_final_do_lancador") == 0]
    assert rr, "the record of the sealed run of the base was not found"
    base, nomes = constantes(texto, selo_p, rr[-1]["rodada_id"])
    print("base %s | um.py %s | selo %s | rodada %s" % (BASE_V, base["um_py_sha256"][:16], base["seal_sha256"][:16], base["run_id"]))
    print("fecho da verificacao do kernel: %d funcoes | sha256 %s" % (len(nomes), base["audit_source_sha256"][:16]))
    print("   " + ", ".join(nomes)[:1500])
    if "--ensaiar" in sys.argv:
        novo = aplicar(texto, base, nomes)
        print("texto com a heranca: %d B (a base tem %d B); compilando..." % (len(novo.encode("utf-8")), len(raw)))
        compile(novo, "um_v417_ensaio.py", "exec")
        print("compila: sim")
        ln2 = linhas_de(novo)
        idx2 = indice_dos_defs(ln2)
        assert sha_do_fecho(ln2, idx2, nomes) == base["audit_source_sha256"], "the patches touched the audit closure"
        # the block alone, in an isolated namespace, with the files it reads
        with tempfile.TemporaryDirectory() as tmp:
            fd = os.path.join(tmp, "formal")
            os.makedirs(os.path.join(fd, "TGL"))
            for rel in ("TGL/HalfNat.lean", "lean-toolchain"):
                open(os.path.join(fd, *rel.split("/")), "wb").write(open(os.path.join(NOS, "tgl_kernel", *rel.split("/")), "rb").read())
            prog = os.path.join(tmp, "um_ensaio.py")
            open(prog, "wb").write(novo.replace("\r\n", "\n").encode("utf-8"))
            cod = CODIGO.replace("@@BASE@@", json.dumps(base, indent=4, sort_keys=True)).replace("@@FUNCS@@", repr(tuple(nomes))).replace("@@INHERITED@@", INHERITED)

            def caso(env, selo_bytes=None, prog_alterado=False):
                ns = {"os": os, "json": json, "hashlib": hashlib, "FORMAL_DIR": fd, "__file__": prog}
                if prog_alterado:
                    p2 = os.path.join(tmp, "um_alterado.py")
                    alvo = "def %s(" % nomes[-1]
                    open(p2, "wb").write(novo.replace("\r\n", "\n").replace(alvo, alvo + " ", 1).encode("utf-8"))
                    ns["__file__"] = p2
                exec(compile(cod, "bloco_v417", "exec"), ns)
                sp = os.path.join(tmp, "selo_base.json")
                open(sp, "wb").write(selo_bytes if selo_bytes is not None else open(selo_p, "rb").read())
                velho = {k: os.environ.get(k) for k in ("TGL_SELFTEST_INHERIT", "TGL_BASE_SEAL")}
                os.environ.pop("TGL_SELFTEST_INHERIT", None)
                os.environ["TGL_BASE_SEAL"] = sp
                if env:
                    os.environ["TGL_SELFTEST_INHERIT"] = "1"
                try:
                    r = ns["selftest_inherited_v417"]()
                finally:
                    for k, v in velho.items():
                        os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
                return r, ns["_V417_SELFTEST_INHERITANCE"]
            r1, s1 = caso(True)
            r2, s2 = caso(False)
            r3, s3 = caso(True, selo_bytes=open(selo_p, "rb").read() + b" ")
            r4, s4 = caso(True, prog_alterado=True)
        ok = (r1 == INHERITED and s1["state"] == "INHERITED" and r2 is None and s2["state"] == "NOT_ASKED" and r3 is None
              and s3.get("reasons") == ["BASE_SEAL_IS_NOT_THE_PINNED_ONE"] and r4 is None and s4.get("reasons") == ["AUDIT_SOURCE_IS_NOT_THE_BASES"])
        print("herda com o selo real: %s | sem o pedido: %s | selo errado: %s %s | auditoria alterada: %s %s" % (
            r1 == INHERITED, r2 is None, r3 is None, s3.get("reasons"), r4 is None, s4.get("reasons")))
        print("ENSAIO DA HERANCA:", "PASSOU" if ok else "FALHOU")
        sys.exit(0 if ok else 1)
