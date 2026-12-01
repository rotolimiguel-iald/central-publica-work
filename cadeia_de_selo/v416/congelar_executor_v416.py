# -*- coding: utf-8 -*-
"""congelar_executor_v416.py -- freezes, by bytes, the working modules of the executor's bench that the v416 brings into the kernel.

Reads (never writes) the execution folder of the bench and the accepted partial candidate of the reader on the standard machine; measures
each module (bytes, sha256, compiled object beside it, imports, theorems, forbidden tokens in the code, name already taken in the
kernel sandbox, duplicate names) and orders the modules by their local imports. With --congelar, copies the selected modules byte by
byte into fontes_do_executor\\ and writes MANIFESTO_FONTES_DO_EXECUTOR_v416.json. Without it, only prints the measurement.

usage: python -X utf8 congelar_executor_v416.py [--congelar] [--fora <Name,Name,...>]"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import montar_pedras_v416 as M  # noqa: E402  (segmentos / strip / FORBIDDEN)

EX = r"C:\IALD\Artigo\.iald_session\ordem011_exec_r2"
PASTAS = ["first4_tm2", "cost_analysis", "leitura_passo", "tm2_realization", "family_analysis", "jones_transport", "probes", "bridge_audit"]
CAND = (r"C:\IALD\Central de Patentes\work\gestao_kimi\estado\candidatos\ORDEM-011-r2.lean", "ATetelestaiNaTM2")
KERNEL = r"C:\t\k416\final\TGLExt"
DST = os.path.join(HERE, "fontes_do_executor")
FORA = set(x for x in (sys.argv[sys.argv.index("--fora") + 1].split(",") if "--fora" in sys.argv else []) if x)
sha = lambda b: hashlib.sha256(b).hexdigest()
ja_pedras = set(M.NAMES)
rows, por_nome = [], {}
fontes = [(CAND[0], CAND[1], "candidata_r2")]
for pasta in PASTAS:
    d = os.path.join(EX, pasta)
    for f in sorted(os.listdir(d)):
        if not f.endswith(".lean") or re.search(r"\.attempt\d+\.lean$|\.bak", f):
            continue
        fontes.append((os.path.join(d, f), f[:-5], pasta))
for path, nome, pasta in fontes:
    b = open(path, "rb").read()
    txt = b.decode("utf-8")
    code = M.strip(txt)
    imps = re.findall(r"(?m)^import\s+([A-Za-z0-9_.]+)\s*$", txt)
    ol = os.path.splitext(path)[0] + ".olean"
    if pasta == "candidata_r2":
        ol = os.path.join(EX, "ORDEM-011-r2.checkpoint.olean")
    r = {"nome": nome, "pasta": pasta, "origem": path, "bytes": len(b), "sha256": sha(b),
         "objeto_ao_lado": os.path.isfile(ol), "objeto_mais_novo_que_a_fonte": os.path.isfile(ol) and os.path.getmtime(ol) >= os.path.getmtime(path) - 1,
         "imports_locais": [i for i in imps if "." not in i], "imports_kernel": [i for i in imps if i.startswith("TGLExt.")],
         "imports_outros": [i for i in imps if "." in i and not i.startswith("TGLExt.")],
         "teoremas": len(re.findall(r"(?m)^\s*(?:private\s+|protected\s+)?(?:theorem|lemma)\s", code)),
         "defs": len(re.findall(r"(?m)^\s*(?:private\s+|protected\s+|noncomputable\s+)*(?:def|abbrev|structure|inductive|instance)\s", code)),
         "proibidos": [t for t in M.FORBIDDEN if re.search(r"\b%s\b" % re.escape(t), code)],
         "nome_ja_no_kernel": os.path.isfile(os.path.join(KERNEL, nome + ".lean")), "nome_ja_e_pedra": nome in ja_pedras}
    rows.append(r)
    por_nome.setdefault(nome, []).append(r)
dup = {k: [x["pasta"] for x in v] for k, v in por_nome.items() if len(v) > 1}
nomes = set(por_nome)
faltam = sorted(set(i for r in rows for i in r["imports_locais"] if i not in nomes and i not in ja_pedras))
print("modulos lidos: %d | bytes %d | teoremas %d | defs %d" % (len(rows), sum(r["bytes"] for r in rows), sum(r["teoremas"] for r in rows), sum(r["defs"] for r in rows)))
print("por pasta:", {p: sum(1 for r in rows if r["pasta"] == p) for p in ["candidata_r2"] + PASTAS})
print("nomes duplicados entre pastas:", dup or "-")
print("sem objeto compilado ao lado:", [r["nome"] for r in rows if not r["objeto_ao_lado"]] or "-")
print("objeto mais velho que a fonte:", [r["nome"] for r in rows if r["objeto_ao_lado"] and not r["objeto_mais_novo_que_a_fonte"]] or "-")
print("com termo proibido no codigo:", [(r["nome"], r["proibidos"]) for r in rows if r["proibidos"]] or "-")
print("nome ja' no kernel da caixa:", [r["nome"] for r in rows if r["nome_ja_no_kernel"]] or "-")
print("nome ja' e' pedra da v416:", [r["nome"] for r in rows if r["nome_ja_e_pedra"]] or "-")
print("imports locais sem fonte (nem pedra):", faltam or "-")
print("imports fora do kernel e do Mathlib:", sorted(set(i for r in rows for i in r["imports_outros"] if not i.startswith("Mathlib"))) or "-")
print("sem teorema e sem definicao:", [r["nome"] for r in rows if not r["teoremas"] and not r["defs"]] or "-")
sel = [r for r in rows if r["nome"] not in FORA]
# topological order by local imports (imports of a stone of the v416 or of the kernel are already satisfied)
ordem, feito, pend = [], set(ja_pedras), {r["nome"]: r for r in sel}
while pend:
    prontos = sorted(n for n, r in pend.items() if all(i in feito or i not in pend and i not in nomes for i in r["imports_locais"]))
    prontos = [n for n in prontos if all(i in feito for i in pend[n]["imports_locais"] if i in nomes or i in ja_pedras)]
    if not prontos:
        print("NAO ORDENA (ciclo ou import de modulo deixado de fora):", {n: [i for i in r["imports_locais"] if i not in feito] for n, r in list(pend.items())[:12]})
        raise SystemExit(3)
    for n in prontos:
        ordem.append(n)
        feito.add(n)
        del pend[n]
print("selecionados: %d | fora: %s" % (len(ordem), sorted(FORA) or "-"))
if "--congelar" not in sys.argv:
    print("(medida apenas; nada foi copiado)")
    raise SystemExit(0)
assert not dup, "nomes duplicados: resolver antes de congelar"
os.makedirs(DST, exist_ok=True)
arqs = []
for n in ordem:
    r = por_nome[n][0]
    b = open(r["origem"], "rb").read()
    assert sha(b) == r["sha256"], ("a fonte mudou durante o congelamento", n)
    dst = os.path.join(DST, n + ".lean")
    if os.path.isfile(dst):
        assert sha(open(dst, "rb").read()) == r["sha256"], ("ja' ha' copia congelada diferente", n)
    else:
        with open(dst + ".tmp", "wb") as f:
            f.write(b)
        assert os.path.getsize(dst + ".tmp") == len(b)
        os.replace(dst + ".tmp", dst)
    arqs.append({"arquivo": n + ".lean", "bytes": r["bytes"], "sha256": r["sha256"], "pasta_de_origem": r["pasta"], "origem": r["origem"],
                 "teoremas": r["teoremas"], "imports_locais": r["imports_locais"]})
man = {"bancada_do_executor": EX, "candidata_do_leitor": CAND[0], "do_executor_na_ordem_de_dependencia": ordem, "deixados_de_fora": sorted(FORA),
       "arquivos_do_executor": arqs}
bts = (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
mp = os.path.join(HERE, "MANIFESTO_FONTES_DO_EXECUTOR_v416.json")
with open(mp + ".tmp", "wb") as f:
    f.write(bts)
os.replace(mp + ".tmp", mp)
print("congelados: %d modulos, %d bytes, %d teoremas | manifesto sha16 %s" % (len(arqs), sum(a["bytes"] for a in arqs), sum(a["teoremas"] for a in arqs), sha(bts)[:16]))
