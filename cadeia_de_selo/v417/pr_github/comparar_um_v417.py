# -*- coding: utf-8 -*-
"""comparar_um_v417.py -- (READ-ONLY) the structure of two candidate um.py against the sealed v416 of Nos: the one of the staging branch
of the public repository (fetched to C:\\t\\v417_pr\\um_staging.py) and the one of the bench's delivery (C:\\IALD\\Artigo\\v417\\...\\um.py).
For each: line ends; top-level names added, removed and changed (with sizes); the embedded kernel (files added, removed, changed); the
theorem flags and the ladder; the literals the inherited registers read ('expected_ladder'); the pins the house re-pins at every version
(the single-file register u1/u2, the base inclusion data); and whether the functions reachable from the kernel verification are, byte
for byte, those of the v416 (the condition of the inherited selftest). Nothing is executed: the programs are only parsed.
usage: python -B -X utf8 comparar_um_v417.py"""
import ast
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import selo_por_heranca_v417 as H  # noqa: E402

NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\um.py"
ALVOS = {"staging (PR 1)": r"C:\t\v417_pr\um_staging.py",
         "entrega da bancada": r"C:\IALD\Artigo\v417\Kimi_Agent_Teste de Aceitação v417\v417\um.py"}
sha = lambda b: hashlib.sha256(b).hexdigest()


def nome(n):
    if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
        return n.name
    if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
        return n.targets[0].id
    return None


def ler(p):
    raw = open(p, "rb").read()
    t = raw.decode("utf-8")
    crlf, lf = t.count("\r\n"), t.count("\n")
    tn = t.replace("\r\n", "\n")
    tree = ast.parse(tn)
    lines = tn.split("\n")
    segs = {}
    for n in tree.body:
        k = nome(n)
        if k:
            segs.setdefault(k, []).append("\n".join(lines[n.lineno - 1:n.end_lineno]))
    val = lambda k: ast.literal_eval(next(n for n in tree.body if nome(n) == k).value)
    L = H.linhas_de(t)
    I = H.indice_dos_defs(L)
    try:
        fech = H.fecho(L, I)
        fsha = H.sha_do_fecho(L, I, fech)
    except Exception as e:   # noqa: BLE001
        fech, fsha = [], "ERRO: %r" % (e,)
    emb = val("_EMBEDDED_KERNEL_FILES")
    flags = val("_LEAN_THEOREM_FLAGS")
    lad = [n for n in next(n for n in tree.body if nome(n) == "prove_external_ladder").body
           if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "ext_flags"]
    return {"sha256": sha(raw), "bytes": len(raw), "crlf": crlf, "lf_soltos": lf - crlf, "linhas": len(lines), "segs": segs, "emb": emb, "flags": flags,
            "escada": len(ast.literal_eval(lad[0].value)) if lad else None, "fecho": fech, "fecho_sha": fsha, "texto": tn,
            "versao": re.search(r'(?m)^UM_VERSION = "([^"]+)"', tn).group(1),
            "expected_ladder": sorted(set(re.findall(r"'expected_ladder': (\d+)", tn))), "val": val}


B = ler(NOS)
print("BASE v416 (Nos): sha16 %s | %d B | CRLF %d, LF soltos %d | nomes de topo %d | kernel embutido %d | bandeiras %d | escada %s | fecho %d funcoes %s" % (
    B["sha256"][:16], B["bytes"], B["crlf"], B["lf_soltos"], len(B["segs"]), len(B["emb"]), len(B["flags"]), B["escada"], len(B["fecho"]), B["fecho_sha"][:16]))
REL = {}
for rot, p in ALVOS.items():
    X = ler(p)
    novos = sorted(set(X["segs"]) - set(B["segs"]))
    sumiu = sorted(set(B["segs"]) - set(X["segs"]))
    mudou = sorted(k for k in set(X["segs"]) & set(B["segs"]) if X["segs"][k] != B["segs"][k])
    e_novos = sorted(set(X["emb"]) - set(B["emb"]))
    e_sumiu = sorted(set(B["emb"]) - set(X["emb"]))
    e_mudou = sorted(k for k in set(X["emb"]) & set(B["emb"]) if X["emb"][k] != B["emb"][k])
    f_novas = sorted(set(X["flags"]) - set(B["flags"]))
    try:
        sp14 = X["val"]("_V414_SPECS")
        au = next(s for s in sp14 if s["nome"] == "arquivo_unico_v414")
        u = {c["id"]: (c["op"], c.get("valor")) for c in au["checks"] if c["id"] in ("u1", "u2", "u3")}
    except Exception as e:   # noqa: BLE001
        u = {"erro": repr(e)[:120]}
    try:
        b16 = X["val"]("_V416_BASE")
        resto = sorted(set(X["emb"]) - set(b16["added"]))
        base_ok = len(resto) == b16["n"] and sha("\n".join(resto).encode("utf-8")) == b16["paths_sha256"]
    except Exception as e:   # noqa: BLE001
        base_ok = "erro %r" % (e,)
    h = hashlib.sha256()
    fm = {r: sha(t.encode("utf-8")) for r, t in X["emb"].items()}
    for r in sorted(fm):
        h.update(r.encode("utf-8")); h.update(fm[r].encode("utf-8"))
    print("\n== %s: sha16 %s | %d B | versao %s | CRLF %d, LF soltos %d | linhas %d" % (rot, X["sha256"][:16], X["bytes"], X["versao"], X["crlf"], X["lf_soltos"], X["linhas"]))
    print("   nomes de topo: novos %d | sumiram %d | mudaram %d" % (len(novos), len(sumiu), len(mudou)))
    print("   novos:", ", ".join(novos)[:1500])
    print("   sumiram:", ", ".join(sumiu)[:600] or "-")
    print("   mudaram:", ", ".join("%s(%+d)" % (k, sum(map(len, X["segs"][k])) - sum(map(len, B["segs"][k]))) for k in mudou)[:1800])
    print("   kernel embutido: %d arquivos (novos %d, sumiram %d, mudaram %s) | hash formal %s" % (len(X["emb"]), len(e_novos), len(e_sumiu), e_mudou[:6], h.hexdigest()[:16]))
    print("   bandeiras: %d (novas %d) | escada (ext_flags) %s | literais expected_ladder: %s" % (len(X["flags"]), len(f_novas), X["escada"], X["expected_ladder"]))
    print("   registro arquivo_unico_v414 u1/u2/u3:", {k: (v[0], (v[1][:16] if isinstance(v[1], str) else v[1])) for k, v in u.items()} if "erro" not in u else u)
    print("   a base pinada segue incluida por caminho (_V416_BASE):", base_ok)
    print("   fecho da verificacao do kernel: %d funcoes | sha %s | igual ao da v416: %s" % (len(X["fecho"]), X["fecho_sha"][:16], X["fecho_sha"] == B["fecho_sha"]))
    REL[rot] = {"sha256": X["sha256"], "bytes": X["bytes"], "versao": X["versao"], "novos": novos, "sumiram": sumiu, "mudaram": mudou, "kernel_novos": e_novos,
                "kernel_sumiram": e_sumiu, "kernel_mudaram": e_mudou, "bandeiras_novas": len(f_novas), "escada": X["escada"], "expected_ladder": X["expected_ladder"],
                "arquivo_unico": {k: list(v) for k, v in u.items()} if "erro" not in u else u, "base_incluida": base_ok, "fecho_igual_ao_da_v416": X["fecho_sha"] == B["fecho_sha"],
                "hash_formal": h.hexdigest(), "crlf": X["crlf"], "lf_soltos": X["lf_soltos"]}
json.dump({"base": {"sha256": B["sha256"], "bytes": B["bytes"], "kernel": len(B["emb"]), "bandeiras": len(B["flags"]), "escada": B["escada"], "fecho_sha": B["fecho_sha"]}, "alvos": REL},
          open(os.path.join(HERE, "COMPARACAO_DOS_UM_v417.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\ngravado: COMPARACAO_DOS_UM_v417.json")
