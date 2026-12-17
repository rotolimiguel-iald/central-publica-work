# -*- coding: utf-8 -*-
"""selo_por_heranca_v418.py -- the inherited selftest of the v418: the MECHANISM is the one the sealed v417 already carries (the block
_V417_BASE / _V417_AUDIT_FUNCS / _V417_INHERITED / selftest_inherited_v417, placed by v417\\selo_por_heranca_v417.py). The v418 does not add
code to it: it re-pins its DATA to the sealed complete run of the v417, which is now the base:
  * _V417_BASE      -> the constants of the sealed v417 (its seal by sha256, its um.py, its run id, the sha256 of the audit closure, the
                       materialised files the audit depends on), computed here from Nos (read only) by the same routines the v417 tool used;
  * _V417_INHERITED -> FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_V417.
The names of the mechanism keep the version that created it. The conditions the program checks are the same three (the base seal by its
sha256 and of a complete run; the source of every function reachable from the kernel verification; the materialised audit files). Any
condition missing: the selftest RUNS. The run that seals the v418 is a complete run: there the selftest is exercised, never inherited.

Commands (nothing is written in Nos):
  --analisar   the closure of the kernel verification in the base program, and the constants of the base
  --ensaiar    applies the re-pin to the base program IN MEMORY, compiles it, and exercises the block in an isolated namespace: inherits with
               the real seal of the v417; refuses with the env off, with a wrong seal, with a changed audit source
usage: python -B -X utf8 selo_por_heranca_v418.py --analisar | --ensaiar"""
import ast
import hashlib
import inspect
import json
import os
import re
import sys
import tempfile

NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
BASE_V = "v417"
OLD_BASE_V = "v416"
RAIZ = "verify_tgl_kernel_formalization"
INHERITED = "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_%s" % BASE_V.upper()
OLD_INHERITED = "FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_%s" % OLD_BASE_V.upper()
MATERIALISED = ("TGL/HalfNat.lean", "TGL/Audit.lean", "lakefile.toml", "lake-manifest.json", "lean-toolchain")
RX_BASE = r"(?ms)^_V417_BASE = (\{\n.*?^\})\n"
LINE_INHERITED = '_V417_INHERITED = "%s"\n'
BLOCK_HEAD = "# The fail-closed selftest has three states in the seal: PASSED (exercised in this run), FAILED, and INHERITED."
BLOCK_END = "def selftest_fail_closed():\n"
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


def constantes(base_texto, selo_p, run_id, nos=NOS):
    """The constants of the base (the sealed v417) and the names of its audit closure."""
    linhas = linhas_de(base_texto)
    idx = indice_dos_defs(linhas)
    nomes = fecho(linhas, idx)
    selo_b = open(selo_p, "rb").read()
    selo = json.loads(selo_b)
    assert selo.get("um_version") == BASE_V and selo.get("fail_closed_selftest") == "FAIL_CLOSED_SELFTEST_PASSED", "the base seal is not a sealed complete run"
    base = {"version": BASE_V, "seal_sha256": h(selo_b), "um_py_sha256": selo["sha256"]["um.py"], "run_id": run_id,
            "audit_source_sha256": sha_do_fecho(linhas, idx, nomes),
            "materialised_sha256": {rel: h(open(os.path.join(nos, "tgl_kernel", *rel.split("/")), "rb").read()) for rel in MATERIALISED}}
    return base, nomes


def lidas_da_base(texto_lf):
    """What the base program carries today: the constants of ITS base (the v416), the names of the audit closure and the state string."""
    m = re.findall(RX_BASE, texto_lf)
    assert len(m) == 1, ("_V417_BASE", len(m))
    velho = json.loads(m[0])
    f = re.findall(r"(?m)^_V417_AUDIT_FUNCS = (\([^\n]*\))\n", texto_lf)
    assert len(f) == 1, ("_V417_AUDIT_FUNCS", len(f))
    assert texto_lf.count(LINE_INHERITED % OLD_INHERITED) == 1 and texto_lf.count(OLD_INHERITED) == 1, "the old state string is not exactly once in the base"
    return velho, list(ast.literal_eval(f[0]))


def trocas(texto_lf, base, nomes):
    """The re-pin as (start, end, new text) on the LF text of the base. Refuses if the audit closure of the base is not the one the base
    itself pins (then the mechanism would need new code, not new data)."""
    velho, funcs = lidas_da_base(texto_lf)
    assert velho["version"] == OLD_BASE_V and base["version"] == BASE_V
    assert funcs == list(nomes), "the audit closure of the base has other members than the ones the base pins"
    assert velho["audit_source_sha256"] == base["audit_source_sha256"], "the audit source of the base is not the one the base pins"
    assert velho["materialised_sha256"] == base["materialised_sha256"], "a materialised audit file of the base is not the one the base pins"
    m = list(re.finditer(RX_BASE, texto_lf))[0]
    out = [(m.start(1), m.end(1), json.dumps(base, indent=4, sort_keys=True))]
    p = texto_lf.index(LINE_INHERITED % OLD_INHERITED)
    out.append((p, p + len(LINE_INHERITED % OLD_INHERITED), LINE_INHERITED % INHERITED))
    return out


def aplicar(texto, base, nomes):
    nl = "\r\n" if "\r\n" in texto else "\n"
    t = texto.replace("\r\n", "\n")
    for a, b, novo in sorted(trocas(t, base, nomes), reverse=True):
        t = t[:a] + novo + t[b:]
    return t.replace("\n", nl)


def registro_da_rodada_da_base(sha_um):
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", BASE_V)
    rr = [json.loads(open(os.path.join(d, f), "rb").read()) for f in os.listdir(d) if re.fullmatch(r"RODADA_%s_[0-9a-f]{32}\.json" % BASE_V, f)]
    rr = [r for r in rr if r.get("candidato_sha256") == sha_um and r.get("rc_final_do_lancador") == 0]
    assert len(rr) == 1, ("the record of the sealed run of the base", len(rr))
    return rr[0]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    um = os.path.join(NOS, "um.py")
    selo_p = os.path.join(NOS, "um_absoluto_selo.json")
    raw = open(um, "rb").read()
    texto = raw.decode("utf-8")
    selo0 = json.loads(open(selo_p, "rb").read())
    assert selo0["sha256"]["um.py"] == h(raw) and selo0["um_version"] == BASE_V, "Nos does not hold the sealed base"
    rc0 = selo0.get("rite_checkpoints") or {}
    assert rc0.get("switch_on") is False and rc0.get("reused") == 0, "the base seal is not of a complete run"
    base, nomes = constantes(texto, selo_p, registro_da_rodada_da_base(h(raw))["rodada_id"])
    print("base %s | um.py %s | selo %s | rodada %s" % (BASE_V, base["um_py_sha256"][:16], base["seal_sha256"][:16], base["run_id"]))
    print("fecho da verificacao do kernel: %d funcoes | sha256 %s" % (len(nomes), base["audit_source_sha256"][:16]))
    if "--ensaiar" in sys.argv:
        novo = aplicar(texto, base, nomes)
        compile(novo, "um_v418_ensaio.py", "exec")
        t2 = novo.replace("\r\n", "\n")
        ln2 = linhas_de(novo)
        idx2 = indice_dos_defs(ln2)
        assert fecho(ln2, idx2) == nomes and sha_do_fecho(ln2, idx2, nomes) == base["audit_source_sha256"], "the re-pin touched the audit closure"
        assert t2.count(BLOCK_HEAD) == 1 and t2.count(BLOCK_END) == 1
        cod = t2[t2.index(BLOCK_HEAD):t2.index(BLOCK_END)]
        assert OLD_INHERITED not in t2 and t2.count(INHERITED) == 1
        with tempfile.TemporaryDirectory() as tmp:
            fd = os.path.join(tmp, "formal")
            os.makedirs(os.path.join(fd, "TGL"))
            for rel in MATERIALISED:
                open(os.path.join(fd, *rel.split("/")), "wb").write(open(os.path.join(NOS, "tgl_kernel", *rel.split("/")), "rb").read())
            prog = os.path.join(tmp, "um_ensaio.py")
            open(prog, "wb").write(t2.encode("utf-8"))

            def caso(env, selo_bytes=None, prog_alterado=False):
                ns = {"os": os, "json": json, "hashlib": hashlib, "FORMAL_DIR": fd, "__file__": prog}
                if prog_alterado:
                    p2 = os.path.join(tmp, "um_alterado.py")
                    alvo = "def %s(" % nomes[-1]
                    open(p2, "wb").write(t2.replace(alvo, alvo + " ", 1).encode("utf-8"))
                    ns["__file__"] = p2
                exec(compile(cod, "bloco_v417_repinado", "exec"), ns)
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
        ok = (r1 == INHERITED and s1["state"] == "INHERITED" and s1.get("base_version") == BASE_V and r2 is None and s2["state"] == "NOT_ASKED" and r3 is None
              and s3.get("reasons") == ["BASE_SEAL_IS_NOT_THE_PINNED_ONE"] and r4 is None and s4.get("reasons") == ["AUDIT_SOURCE_IS_NOT_THE_BASES"])
        print("herda com o selo real da %s: %s | sem o pedido: %s | selo errado: %s %s | auditoria alterada: %s %s" % (
            BASE_V, r1 == INHERITED, r2 is None, r3 is None, s3.get("reasons"), r4 is None, s4.get("reasons")))
        print("ENSAIO DA HERANCA:", "PASSOU" if ok else "FALHOU")
        sys.exit(0 if ok else 1)
