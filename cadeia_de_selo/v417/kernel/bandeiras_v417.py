# -*- coding: utf-8 -*-
"""bandeiras_v417.py -- the flag rule of FLAGS_v4NN.json (derived from bandeiras_v415.py by derivar_bandeiras_v417.py).

With --terceiros-prefixo P, the new declarations whose source module is P or starts with "P." are third-party: counted apart,
without a flag, outside the check of the names that belong to no listed module, and checked to be within the three axioms.

Rule (re-derived from FLAGS_v414.json and from the v413 post-build script,
work/cadeia_de_selo/v413/pos_build_kernel_v413.py, AUX_CLASSES / classe()):

  1. NEW  = declarations in the audit that are NOT in the base set.
  2. PRIVATE = NEW names starting with "_private."  -> no flag (counted in "privadas").
  3. MEMBER of module M (default --pertenca prefixo, the v414 reading):
        the audit says the source module is M  AND  the name starts with "M.".
     (--pertenca fonte = the v413 reading: source module only.)
     Public NEW names that are member of no listed module are "fora" (outside);
     the check requires all of them to be compiler auxiliaries.
  4. AUXILIARY = last name component fullmatches one of
        _proof_N(_N)*  _simp_N(_N)*  match_N  _sunfold  eq_N  eq_def  congr_simp
     (the v394 house policy). Everything else is NAMED (so _abel_1_1, _sizeOf_1,
     _flat_ctor, rec, mk.injEq ... are NAMED and get a flag).
  5. FLAG = every public NAMED member; within a module sorted by name (Python str order),
     modules in the given order; key "ext_<module last component lower>_<tag>_<NNNN>",
     kind "<module last component lower>_nomeada".

Inputs:
  --audit   either a full sandbox audit log (lines "TGL_DECL_SOURCE<TAB>name<TAB>module"
            followed by "'name' depends on axioms: [...]" / "'name' does not depend on any axioms")
            or a per-module audit ("AX<TAB>module<TAB>name<TAB>kind<TAB>ax1,ax2,...").
  --base    the previous version's declaration set: a core JSON (core.kernel_formalization.axiom_report
            keys), a full audit log (TGL_DECL_SOURCE names), or a text file with one name per line.
  --modulos ordered module list, comma separated (short or TGLExt.-qualified), or
  --modulos-de a COMPILACAO_*.json ("pedras"[].modulo, in that order).
  --tag     414, 415, ...
  --out     output FLAGS_v4NN.json (refused if it already exists, unless --sobrescrever).

It never runs lake, lean or the um.py. Exit 0 = all checks true; 2 = written but a check is false;
1 = input refused.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys

TRIO = {"propext", "Classical.choice", "Quot.sound"}
AUX_CLASSES = (
    ("proof_simp_match_sunfold", re.compile(r"_proof_\d+(?:_\d+)*|_simp_\d+(?:_\d+)*|match_\d+|_sunfold")),
    ("eq", re.compile(r"eq_\d+|eq_def")),
    ("congr_simp", re.compile(r"congr_simp")),
)
RX_DEP = re.compile(r"^'(.*)' depends on axioms: \[(.*)$")
RX_NODEP = re.compile(r"^'(.*)' does not depend on any axioms\s*$")


def classe(nome):
    ultimo = nome.split(".")[-1]
    for c, rx in AUX_CLASSES:
        if rx.fullmatch(ultimo):
            return c
    return "nomeada"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def falha(msg):
    print("RECUSADO: " + msg, file=sys.stderr)
    sys.exit(1)


def ler_audit(path):
    """Return (fonte: name->module, axiomas: name->list|None, kinds: name->kind|None, formato)."""
    fonte, axiomas, kinds, conflitos = {}, {}, {}, []
    formato = None
    with open(path, encoding="utf-8", errors="strict") as f:
        linhas = f.read().splitlines()
    i = 0
    while i < len(linhas):
        ln = linhas[i]
        if ln.startswith("TGL_DECL_SOURCE\t"):
            formato = formato or "log_completo"
            partes = ln.split("\t")
            if len(partes) != 3:
                falha("linha TGL_DECL_SOURCE malformada: %r" % ln[:200])
            _, n, m = partes
            if n in fonte and fonte[n] != m:
                conflitos.append(n)
            fonte[n] = m
        elif ln.startswith("AX\t"):
            formato = formato or "ax_por_modulo"
            partes = ln.split("\t")
            if len(partes) != 5:
                falha("linha AX malformada: %r" % ln[:200])
            _, m, n, k, ax = partes
            if n in fonte and fonte[n] != m:
                conflitos.append(n)
            fonte[n] = m
            kinds[n] = k
            lst = [a for a in ax.split(",") if a]
            if n in axiomas and axiomas[n] != lst:
                conflitos.append(n)
            axiomas[n] = lst
        else:
            mm = RX_DEP.match(ln)
            if mm:
                n, resto = mm.group(1), mm.group(2)
                buf = resto
                while not buf.rstrip().endswith("]") and i + 1 < len(linhas):   # (wrapped axiom list)
                    i += 1
                    buf += " " + linhas[i].strip()
                lst = [a.strip() for a in buf.rstrip().rstrip("]").split(",") if a.strip()]
                if n in axiomas and axiomas[n] != lst:
                    conflitos.append(n)
                axiomas[n] = lst
            else:
                mm = RX_NODEP.match(ln)
                if mm:
                    n = mm.group(1)
                    if n in axiomas and axiomas[n] != []:
                        conflitos.append(n)
                    axiomas[n] = []
        i += 1
    if formato is None:
        falha("o audit nao tem linhas TGL_DECL_SOURCE nem AX: %s" % path)
    if conflitos:
        falha("nomes com fonte ou axiomas em conflito no audit: %s" % sorted(set(conflitos))[:5])
    return fonte, axiomas, kinds, formato


def ler_base(path):
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        for cam in (("core", "kernel_formalization", "axiom_report"), ("kernel_formalization", "axiom_report"), ("axiom_report",)):
            x = d
            for k in cam:
                x = x.get(k) if isinstance(x, dict) else None
            if isinstance(x, dict) and x:
                esc = None
                try:
                    esc = int((d.get("core", d).get("external_ladder") or {}).get("n_theorems_expected"))
                except (TypeError, ValueError, AttributeError):
                    esc = None
                return set(x), "json:" + "/".join(cam), esc
        falha("o JSON da base nao tem axiom_report: %s" % path)
    with open(path, encoding="utf-8") as f:
        txt = f.read().splitlines()
    nomes = [ln.split("\t")[1] for ln in txt if ln.startswith("TGL_DECL_SOURCE\t")]
    if nomes:
        return set(nomes), "audit_log:TGL_DECL_SOURCE", None
    nomes = [ln.strip() for ln in txt if ln.strip()]
    if not nomes:
        falha("base vazia: %s" % path)
    return set(nomes), "texto:um_nome_por_linha", None


def qualificar(m):
    m = m.strip()
    return m if "." in m else "TGLExt." + m


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--audit", required=True)
    ap.add_argument("--base", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--modulos")
    g.add_argument("--modulos-de")
    ap.add_argument("--tag", required=True, type=int)
    ap.add_argument("--out", required=True)
    ap.add_argument("--escada-base", type=int, default=None, help="first rung of the ladder (n_theorems of the base); read from the core JSON if omitted")
    ap.add_argument("--base-flags", default=None, help="previous FLAGS_v4NN.json: its keys join the collision check; its escada[1] is the ladder base if --escada-base is omitted")
    ap.add_argument("--pertenca", choices=("prefixo", "fonte"), default="prefixo")
    ap.add_argument("--nomes-v414", action="store_true", help="use the literal field names of FLAGS_v414.json (fora_das_nove, novas_fora_das_nove_sao_so_auxiliares, nenhuma_colide_com_a_v413)")
    ap.add_argument("--quando", default=None, help="timestamp to write (default: now)")
    ap.add_argument("--sobrescrever", action="store_true")
    ap.add_argument("--terceiros-prefixo", default=None, help="source-module prefix of third-party code: counted apart, no flag")
    a = ap.parse_args()

    if os.path.exists(a.out) and not a.sobrescrever:
        falha("a saida ja existe (nao sobrescrevo): %s" % a.out)
    if a.modulos:
        mods = [qualificar(m) for m in a.modulos.split(",") if m.strip()]
    else:
        with open(a.modulos_de, encoding="utf-8") as f:
            mods = [qualificar(p["modulo"]) for p in json.load(f)["pedras"]]
    if len(set(mods)) != len(mods) or not mods:
        falha("lista de modulos vazia ou repetida")

    fonte, axiomas, kinds, formato = ler_audit(a.audit)
    base, base_fmt, esc_core = ler_base(a.base)
    base_flag_keys, esc_flags = set(), None
    if a.base_flags:
        with open(a.base_flags, encoding="utf-8") as f:
            bf = json.load(f)
        base_flag_keys = {r[0] for r in bf.get("flags", [])}
        esc_flags = (bf.get("escada") or [None, None])[1]
    escada0 = a.escada_base if a.escada_base is not None else (esc_core if esc_core is not None else esc_flags)
    if escada0 is None:
        falha("sem base da escada: passe --escada-base, uma base JSON com external_ladder ou --base-flags")

    novas = sorted(n for n in fonte if n not in base)
    perdidas = sorted(base - set(fonte)) if formato == "log_completo" else None
    privadas = [n for n in novas if n.startswith("_private.")]
    publicas = [n for n in novas if not n.startswith("_private.")]

    def modulo_de(n):
        m = fonte[n]
        if m not in mods:
            return None
        if a.pertenca == "prefixo" and not n.startswith(m + "."):
            return None
        return m

    por_mod = {m: [] for m in mods}
    fora = []
    tp = a.terceiros_prefixo
    eh_terceiro = (lambda n: fonte[n] == tp or fonte[n].startswith(tp + ".")) if tp else (lambda n: False)
    terceiros = [n for n in novas if eh_terceiro(n)]
    for n in publicas:
        if eh_terceiro(n):
            continue
        m = modulo_de(n)
        (por_mod[m].append(n) if m else fora.append(n))
    aux = sorted(n for m in mods for n in por_mod[m] if classe(n) != "nomeada")
    flags = []
    curto = {m: m.split(".")[-1] for m in mods}
    for m in mods:
        i = 0
        for n in sorted(x for x in por_mod[m] if classe(x) == "nomeada"):
            i += 1
            flags.append(["ext_%s_%d_%04d" % (curto[m].lower(), a.tag, i), n, m, "%s_nomeada" % curto[m].lower()])
    por_modulo = {curto[m]: sum(1 for f in flags if f[2] == m) for m in mods}

    sem_axiomas = [f[1] for f in flags if f[1] not in axiomas]
    fora_nomeadas = [n for n in fora if classe(n) == "nomeada"]
    chaves = [f[0] for f in flags]
    checagens = {
        "novas_fora_dos_modulos_sao_so_auxiliares": not fora_nomeadas,
        "toda_bandeira_no_trio": not sem_axiomas and all(set(axiomas[f[1]]) <= TRIO for f in flags),
        "chaves_unicas": len(set(chaves)) == len(chaves) and len({f[1] for f in flags}) == len(flags),
        "nenhuma_colide_com_a_base": not ({f[1] for f in flags} & base) and not (set(chaves) & base_flag_keys),
        "toda_pedra_tem_bandeira": all(por_modulo[curto[m]] > 0 for m in mods),
        "terceiros_no_trio": all(n in axiomas and set(axiomas[n]) <= TRIO for n in terceiros),
    }
    k_fora, k_chk = "fora_dos_modulos", checagens
    if a.nomes_v414:
        k_fora = "fora_das_nove"
        k_chk = {("novas_fora_das_nove_sao_so_auxiliares" if k == "novas_fora_dos_modulos_sao_so_auxiliares"
                  else "nenhuma_colide_com_a_v413" if k == "nenhuma_colide_com_a_base" else k): v for k, v in checagens.items()}
    saida = {
        "quando": a.quando or datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "log_sha256": sha256_file(a.audit),
        "politica": "so' declaracao NOMEADA publica tem bandeira (v392 a v%d); auxiliares do compilador e privadas ficam fora" % (a.tag - 1),
        "escada": [escada0, escada0 + len(flags)],
        "n_flags": len(flags),
        "por_modulo": por_modulo,
        "declaracoes_novas": len(novas),
        "auxiliares": len(aux),
        "privadas": len([n for n in privadas if not eh_terceiro(n)]),
        "de_terceiros": len(terceiros),
        k_fora: fora,
        "checagens": k_chk,
        "flags": flags,
    }
    relatorio = {
        "regra": __doc__.split("Inputs:")[0].strip(),
        "pertenca": a.pertenca, "formato_do_audit": formato, "audit": os.path.abspath(a.audit), "audit_sha256": saida["log_sha256"],
        "base": os.path.abspath(a.base), "base_sha256": sha256_file(a.base), "base_formato": base_fmt, "n_base": len(base),
        "base_flags": a.base_flags, "modulos": mods, "tag": a.tag,
        "n_decl_audit": len(fonte), "perdidas_da_base": None if perdidas is None else len(perdidas),
        "auxiliares_por_classe": {c: sum(1 for x in aux if classe(x) == c) for c, _ in AUX_CLASSES},
        "auxiliares_nomes": aux, "privadas_nomes": privadas,
        "fora_por_classe": {n: classe(n) for n in fora}, "fora_nomeadas": fora_nomeadas,
        "fora_por_fonte": {m: sum(1 for n in fora if fonte[n] == m) for m in sorted({fonte[n] for n in fora})},
        "bandeiras_sem_axiomas_no_audit": sem_axiomas,
        "kinds_das_bandeiras": {k: sum(1 for f in flags if kinds.get(f[1]) == k) for k in sorted({kinds.get(f[1]) or "?" for f in flags})} if kinds else None,
        "checagens": checagens,
    }
    texto = json.dumps(saida, indent=1, ensure_ascii=False)
    tmp = a.out + ".tmp_bandeiras"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(texto)
    if os.path.getsize(tmp) != len(texto.encode("utf-8")):
        os.remove(tmp)
        falha("escrita incompleta de %s" % tmp)
    os.replace(tmp, a.out)
    rel = os.path.splitext(a.out)[0] + "_RELATORIO.json"
    with open(rel + ".tmp", "w", encoding="utf-8", newline="") as f:
        f.write(json.dumps(relatorio, indent=1, ensure_ascii=False))
    os.replace(rel + ".tmp", rel)
    ok = all(checagens.values())
    print(json.dumps({"out": a.out, "relatorio": rel, "n_flags": len(flags), "por_modulo": por_modulo, "declaracoes_novas": len(novas),
                      "auxiliares": len(aux), "privadas": len(privadas), "de_terceiros": len(terceiros), "fora": len(fora), "fora_nomeadas": len(fora_nomeadas),
                      "checagens": checagens, "todas_ok": ok}, indent=1, ensure_ascii=False))
    sys.exit(0 if ok else 2)


if __name__ == "__main__":
    main()
