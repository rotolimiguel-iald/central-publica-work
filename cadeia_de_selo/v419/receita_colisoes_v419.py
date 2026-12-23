# -*- coding: utf-8 -*-
"""receita_colisoes_v419.py -- (gerencia c1) READ-ONLY on the sources; writes RECEITA_COLISOES_v419.json beside this script.
The recipe of section 2.5 of the handoff, decided by measurement:
  identity of a declaration = same full name and, for a theorem/lemma, the same STATEMENT (the proof may differ: the proposition is the same),
  for every other kind (def, abbrev, structure, inductive, class, instance, opaque, axiom) the same whole text; comments stripped, white space
  collapsed, a leading '_' of a binder name ignored.
  (c) Escolha418/Convergence stays out of the root when every one of its declarations has an identical one in the sealed kernel or in a module
      that enters (measured below; if not, the run stops).
  (a)/(d) a module every one of whose declarations has an identical one in the sealed kernel or in another module that enters stays out of the
      root; each module that imported it gets, in place of that import line, the imports of the modules that hold those declarations plus the
      imports the module left out had (so nothing reachable before is lost).
  (b) the rest keep their text and change only the namespace, by the table RENOMEAR below (code and comments, whole words), in the module and in
      every module that names it.
After the recipe the script checks: no full name is declared twice in (sealed kernel + modules that enter), and every declaration of a module
left out exists, identical, in the sealed kernel or in a module that enters.
usage: python -B -I -X utf8 receita_colisoes_v419.py"""
import io
import contextlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
with contextlib.redirect_stdout(io.TextIOWrapper(io.BytesIO(), encoding="utf-8")):
    import comparar_retratos_v419 as C   # noqa: E402

# (b): module -> [(old namespace, new namespace)], applied as whole words to every module of the family and to every module that names them.
# The names say what the content is: the closure where the resolvent is taken over ALL pairs of clauses and all pivots (the sealed
# OFechoTruncado takes only the ordered pairs: pivot present with opposite signs and every variable at most the pivot); the chain whose
# variables are the plain indices (Existencia418/Chain uses the coordinates x n t); and the module Quick, which shares 32 declarations with Tail.
#
# Three families of the local rounds carry an earlier form of sealed modules: the text of most declarations coincides, but a definition differs
# (Fecho418 and Existencia418/Limits: `resolventes` over all pairs; Escolha418/Relay: `o_relogio_cabe`), so a declaration with the same text
# can name a different object. Such a family keeps its text and gets its own namespace, suffixed with the folder it lives in, in its roots
# and in every module that imports a root (directly or not) and names one of those namespaces. Nothing of a family is replaced by the sealed.
FAMILIAS = {
    "Fecho418": {"raizes": ["Fecho418/ReadPR"],
                 "ns": ["TGLExt.OFechoComoProjecao", "TGLExt.OFechoTruncado", "TGLExt.OFechoCompleto"]},
    "Existencia418": {"raizes": ["Existencia418/Limits/ReadDeadline", "Existencia418/Pr/AuditPaid"],
                      "ns": ["TGLExt.OFechoComoProjecao", "TGLExt.OFechoTruncado", "TGLExt.OFechoCompleto", "TGLExt.OFechoInteiro",
                             "TGLExt.OPrazoDoFecho", "TGLExt.ODoisLadosEmPrazo"]},
    "Escolha418": {"raizes": ["Escolha418/Relay"],
                   "ns": ["TGLExt.OMeioEntreOsTriangulos", "TGLExt.OPesoEOGradienteNegativo", "TGLExt.OTransporteDoDesenho"]},
}
# two copies of one chain with different statements (Existencia418/Chain uses the coordinates x n t; Limits/* the plain indices), and Quick,
# which shares 32 declarations with Tail and has 12 of its own
RENOMEAR_FIXO = {
    "Existencia418/Limits/Chain": {"Chain418": "ChainIndices418"},
    "Existencia418/Joint": {"Chain418": "ChainIndices418"},
    "Existencia418/Limits/ChainCore": {"ChainCore418": "ChainCoreIndices418"},
    "Residuo418/Quick": {"Tail418": "Quick418"},
}
AGREGADO = "TGLExt/Escolha418/Convergence.lean"


def _familias():
    deps = {r[7:-5]: [d[7:-5] for d in i["deps"]] for r, i in C.LEV["modulos"].items()}
    abaixo = lambda m, raiz: m == raiz or any(abaixo(d, raiz) for d in deps.get(m, []))   # noqa: E731
    out, curto = {}, {}
    for suf, f in FAMILIAS.items():
        for m in deps:
            if not any(abaixo(m, r) for r in f["raizes"]):
                continue
            txt = C.fonte["TGLExt/" + m + ".lean"].read_text(encoding="utf-8")
            usa = [ns for ns in f["ns"] if re.search(r"(?<![\w.])%s(?![\w])" % re.escape(ns), txt)]
            if usa:
                assert m not in out, ("a module under two families", m)
                out[m] = {ns: ns + "." + suf for ns in usa}
            nus = [ns for ns in f["ns"] if re.search(r"(?<![\w.])%s(?![\w])" % re.escape(ns.split(".", 1)[1]), txt)]
            if nus:
                curto[m] = nus
    return out, curto


RENOMEAR_POR_MODULO, CURTOS = _familias()
for _m, _t in RENOMEAR_FIXO.items():
    assert not set(_t) & set(RENOMEAR_POR_MODULO.get(_m, {})), _m
    RENOMEAR_POR_MODULO[_m] = {**RENOMEAR_POR_MODULO.get(_m, {}), **_t}

KIND = re.compile(r"^(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|scoped)\s+)*(theorem|lemma|def|abbrev|structure|inductive|class|instance|opaque|axiom)\b")


def chave(t):
    m = KIND.match(t)
    k = m.group(1) if m else "?"
    t = re.sub(r"(?<![\w.])_(?=[^\W\d_])", "", t)
    if k in ("theorem", "lemma"):
        d = 0
        for i, ch in enumerate(t):
            if ch in "([{⟨":
                d += 1
            elif ch in ")]}⟩":
                d -= 1
            elif d == 0 and t.startswith(":=", i):
                return "P:" + t[:i].strip()
        return "P:" + t
    return "T:" + t


def renomeia(rel, txt):
    tab = RENOMEAR_POR_MODULO.get(rel[7:-5], {})
    cont = {}
    for de in sorted(tab, key=len, reverse=True):
        rx = re.compile(r"(?<![\w.])%s(?![\w])" % re.escape(de))
        txt, n = rx.subn(tab[de], txt)
        cont[de] = n
    return txt, cont


def main():
    mods = C.mods
    # declarations of the new modules after (b)
    novo, cont_ren = {}, {}
    for rel in mods:
        src = C.fonte[rel].read_text(encoding="utf-8")
        src2, cont = renomeia(rel, src)
        if cont:
            cont_ren[rel[7:-5]] = cont
        novo[rel] = {nm: chave(t) for nm, t in C.blocos(src2).items()}
    selado = {nm: (mod, chave(t)) for nm, (mod, t) in C.txt_selado.items()}
    fora = {AGREGADO: "agregado"}
    entra = lambda: [r for r in mods if r not in fora]   # noqa: E731

    def fornecedores(rel):
        """name -> the module that holds an identical declaration (sealed first), or None"""
        out = {}
        for nm, k in novo[rel].items():
            if nm in selado and selado[nm][1] == k:
                out[nm] = "selado:" + selado[nm][0]
                continue
            outros = [o for o in entra() if o != rel and novo[o].get(nm) == k]
            out[nm] = ("novo:" + outros[0][7:-5]) if outros else None
        return out

    # (a)/(d): greedy, LARGEST first (a concatenation leaves before its parts); a module leaves only if every declaration has an identical
    # one outside it AND the holders live in the same world: a module under a family (an earlier form of sealed modules) may be supplied only
    # by modules of the same family, and a module under no family only by the sealed kernel or by modules under no family
    deps = {r: [d for d in i["deps"]] for r, i in C.LEV["modulos"].items()}
    raiz_de = {"TGLExt/" + x + ".lean": s for s, f in FAMILIAS.items() for x in f["raizes"]}

    def familia(r, vistos=None):
        if r in raiz_de:
            return {raiz_de[r]}
        vistos = vistos if vistos is not None else set()
        out = set()
        for d in deps.get(r, []):
            if d not in vistos:
                vistos.add(d)
                out |= familia(d, vistos)
        return out
    fam = {r: frozenset(familia(r)) for r in mods}
    colid = defaultdict(list)
    for r in mods:
        for nm in novo[r]:
            colid[nm].append(r)
    candidatos = sorted([r for r in mods if r != AGREGADO and (any(nm in selado for nm in novo[r]) or any(len(colid[nm]) > 1 for nm in novo[r]))],
                        key=lambda r: -len(novo[r]))

    def mesmo_mundo(r, f):
        for v in set(f.values()):
            if v.startswith("selado:") and fam[r]:
                return False
            if v.startswith("novo:") and fam["TGLExt/" + v[5:] + ".lean"] != fam[r]:
                return False
        return True
    for r in candidatos:
        f = fornecedores(r)
        if f and all(f.values()) and mesmo_mundo(r, f):
            fora[r] = "identico"
    # final checks
    erros = []
    for r in fora:
        f = fornecedores(r)
        sem = [nm for nm, v in f.items() if v is None]
        if r == AGREGADO:
            # the aggregate also holds declarations of a family; those exist, identical, under the family's namespace
            k_ag = novo[r]
            achou = {}
            for nm in sem:
                for o in entra():
                    for de, para in RENOMEAR_POR_MODULO.get(o[7:-5], {}).items():
                        if (nm == de or nm.startswith(de + ".")) and novo[o].get(para + nm[len(de):]) == k_ag[nm]:
                            achou[nm] = "novo:%s (%s)" % (o[7:-5], para + nm[len(de):])
            sem = [nm for nm in sem if nm not in achou]
            print("agregado: %d declaracoes; achadas so sob o namespace de uma familia: %s" % (len(k_ag), achou))
        if sem:
            erros.append(("fora sem fornecedor identico", r[7:-5], len(sem), sem[:5]))
        if r != AGREGADO and not mesmo_mundo(r, {k: v for k, v in f.items() if v}):
            erros.append(("fora com fornecedor de outro mundo", r[7:-5]))
    print("familias: %s" % {s: sorted(m[7:-5] for m in mods if s in fam[m]) for s in FAMILIAS})
    print("nomes curtos (sem o prefixo TGLExt.) nos modulos das familias: %s" % CURTOS)
    dono = defaultdict(list)
    for r in entra():
        for nm in novo[r]:
            dono[nm].append(r[7:-5])
    dup_sel = sorted((nm, ds) for nm, ds in dono.items() if nm in selado)
    dup_nov = sorted((nm, ds) for nm, ds in dono.items() if len(ds) > 1)
    print("fora da raiz: %d | entram: %d | renomeacoes aplicadas em %d modulos" % (len(fora), len(entra()), len(cont_ren)))
    print("nomes que ainda colidem com o selado: %d | entre novos: %d" % (len(dup_sel), len(dup_nov)))
    for nm, ds in dup_sel[:25]:
        print("   SELADO  %-60s %s  (selado: %s)" % (nm, ds, selado[nm][0]))
    for nm, ds in dup_nov[:25]:
        print("   NOVOS   %-60s %s" % (nm, ds))
    for e in erros:
        print("   ERRO", e)
    # the import swaps: for each module that enters and imports a module left out
    imports_de = {r: re.findall(r"(?m)^(?:public[ \t]+)?import[ \t]+(\S+)", C.fonte[r].read_text(encoding="utf-8")) for r in mods}
    nome = lambda r: r[7:-5].replace("/", ".")   # noqa: E731

    def substitutos(r, vistos=None):
        """the import lines that replace 'import TGLExt.<r>': r's own imports (recursively for those left out) + the holders of r's declarations"""
        vistos = vistos or set()
        out = []
        for i in imports_de[r]:
            rel_i = "TGLExt/" + i[7:].replace(".", "/") + ".lean" if i.startswith("TGLExt.") else None
            if rel_i in fora and rel_i not in vistos:
                vistos.add(rel_i)
                out += substitutos(rel_i, vistos)
            elif rel_i not in fora:
                out.append(i)
        for nm, v in fornecedores(r).items():
            if v and v.startswith("selado:"):
                out.append(v[7:].replace("/", "."))
            elif v:
                out.append("TGLExt." + v[5:].replace("/", "."))
        seen, res = set(), []
        for x in out:
            if x not in seen and x != "TGLExt." + nome(r):
                seen.add(x)
                res.append(x)
        return res

    trocas = {}
    for r in entra():
        for i in imports_de[r]:
            rel_i = "TGLExt/" + i[7:].replace(".", "/") + ".lean" if i.startswith("TGLExt.") else None
            if rel_i in fora:
                ja = set(imports_de[r])
                novos = [x for x in substitutos(rel_i) if x not in ja]
                trocas.setdefault(nome(r), []).append([i, novos])
    print("modulos que entram e importavam um modulo que fica fora: %d" % len(trocas))
    out = {"contrato": "RECEITA_COLISOES_v419_R1",
           "fora_do_candidato": {nome(r): ("agregado: toda declaracao tem uma identica no kernel selado ou num modulo que entra" if v == "agregado"
                                           else "toda declaracao tem uma identica no kernel selado ou num modulo que entra")
                                 for r, v in sorted(fora.items())},
           "fornecedores": {nome(r): sorted(set(v for v in fornecedores(r).values() if v)) for r in sorted(fora)},
           "imports": trocas, "namespaces": {m: RENOMEAR_POR_MODULO[m] for m in sorted(RENOMEAR_POR_MODULO)}, "renomeacoes_contadas": cont_ren,
           "colisoes_restantes": {"com_o_selado": len(dup_sel), "entre_novos": len(dup_nov)}, "erros": erros}
    (V / "RECEITA_COLISOES_v419.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in sorted(fora):
        print("FORA %-40s <- %s" % (r[7:-5], out["fornecedores"][nome(r)][:6]))
    for m, c in sorted(cont_ren.items()):
        print("RENOMEIA %-34s %s" % (m, c))


main()
