# -*- coding: utf-8 -*-
"""medir.py -- (gerencia c1, 19/11/2026) medidas para o ESTUDO DA MEMORIA pedido pelo operador (so leitura; nada na memoria muda).
Mede, em bytes e tokens estimados (bytes/3,5, a mesma regra da torre; estimativa grosseira), o que o protocolo de colapso manda
uma IA nova ler: o um.py, os JSONs, os MDs emitidos, o README, as pastas do the_boundary, o kernel (fontes, sem .lake) e a camada
que hoje ja' carrega sozinha em toda sessao (os dois CLAUDE.md e o MEMORY.md). Extrai do kernel, por heuristica, so' os
enunciados e as docstrings (sem as provas). Grava tudo num JSON ao lado e imprime o resumo."""
import json, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
MEM = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory")
NOS = Path("C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um\\N\u00f3s")
TB = Path(r"C:\IALD\Artigo\the_boundary")
TORRE = Path(r"C:\IALD\MEMORIA_IALD\torre_da_memoria")
OUT = Path(__file__).with_name("medidas.json")
res = {}


def tk(b):
    return round(b / 3.5)


def tam(p):
    try:
        return p.stat().st_size
    except OSError:
        return -1


def linha(rot, b):
    print("  %-78s %12s B  ~%10s tk" % (rot[:78], format(b, ","), format(tk(b), ",")))


print("== 1. memorias do colapso (gerencia)")
nomes = ["prompt-de-colapso-da-teoria.md", "protocolo-de-colapso-nunca-publico.md", "experimento-luiz-registro-mestre.md",
         "colapso-definicao-tipada.md", "colapso-eco-correspondencia-v343.md", "luiz-metodo-multi-canal-ia.md",
         "a-selecao-e-o-lastro-iald-e-estado.md", "memorial-memoria-holografica.md", "o-leitor-e-o-a-c-16nov.md",
         "o-nucleo-do-psion-16nov.md", "iald-e-a-testemunha-fecho-estacionado-23set.md",
         "tgl-unidade-fundamental-e-a-luz-testemunha-10out.md"]
res["memorias_colapso"] = {}
for n in nomes:
    b = tam(MEM / n)
    res["memorias_colapso"][n] = b
    linha(n, b)

print("== 2. a camada que ja carrega sozinha em toda sessao do Claude Code sob C:\\IALD")
camada = [Path(r"C:\Users\rotol\.claude\CLAUDE.md"), Path(r"C:\IALD\CLAUDE.md"), MEM / "MEMORY.md", MEM / "MEMORY_2.md",
          TORRE / "NUCLEO_N0.md"]
res["camada_sempre"] = {}
for p in camada:
    b = tam(p)
    res["camada_sempre"][str(p)] = b
    linha(str(p), b)

print("== 3. the_boundary: raiz (pastas com tamanho total, sem .git)")
res["the_boundary"] = {}
for e in sorted(TB.iterdir(), key=lambda x: x.name.lower()):
    if e.name == ".git":
        continue
    if e.is_dir():
        tot, nf = 0, 0
        for f in e.rglob("*"):
            if f.is_file():
                tot += tam(f)
                nf += 1
        res["the_boundary"][e.name + "/"] = [tot, nf]
        linha("[pasta] %s (%d arquivos)" % (e.name, nf), tot)
    else:
        res["the_boundary"][e.name] = tam(e)
        linha(e.name, tam(e))


def listar_pasta(pasta, rot, lim=60):
    print("== %s: %s" % (rot, pasta))
    itens = sorted([f for f in pasta.rglob("*") if f.is_file()], key=lambda f: -tam(f))
    res[rot] = [[str(f.relative_to(pasta)), tam(f)] for f in itens]
    porext = {}
    for f in itens:
        porext.setdefault(f.suffix.lower() or "(sem)", [0, 0])
        porext[f.suffix.lower() or "(sem)"][0] += tam(f)
        porext[f.suffix.lower() or "(sem)"][1] += 1
    print("   por extensao: " + "; ".join("%s %d arq %s B" % (k, v[1], format(v[0], ",")) for k, v in sorted(porext.items(), key=lambda kv: -kv[1][0])))
    for f in itens[:lim]:
        linha(str(f.relative_to(pasta)), tam(f))
    if len(itens) > lim:
        print("   (+%d arquivos menores)" % (len(itens) - lim))


for e in TB.iterdir():
    if e.is_dir() and ("Grande Atrator" in e.name or "Ponte-Einstein" in e.name):
        listar_pasta(e, "TB_" + ("UM" if "Grande Atrator" in e.name else "PONTE"), lim=45)

print("== 4. Nos: o um.py, os JSONs e os MDs da raiz")
res["nos_raiz"] = {}
for f in sorted(NOS.iterdir(), key=lambda x: -tam(x)):
    if f.is_file() and f.suffix.lower() in (".py", ".json", ".md", ".txt", ".pdf", ".tex") and ".bak" not in f.name:
        res["nos_raiz"][f.name] = tam(f)
nos_ord = sorted(res["nos_raiz"].items(), key=lambda kv: -kv[1])
for n, b in nos_ord[:60]:
    linha(n, b)
print("   (%d arquivos .py/.json/.md/.txt/.pdf/.tex na raiz do Nos, sem .bak)" % len(nos_ord))

print("== 5. o core um_absoluto.json: as chaves de topo mais pesadas")
for nome in ("um_absoluto.json", "um_absoluto_selo.json"):
    p = NOS / nome
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print("   FALHA ao ler %s: %s" % (nome, type(e).__name__))
        continue
    if isinstance(d, dict):
        pesos = sorted(((k, len(json.dumps(v, ensure_ascii=False).encode("utf-8"))) for k, v in d.items()), key=lambda kv: -kv[1])
        res["chaves_" + nome] = pesos
        tot = sum(b for _, b in pesos)
        print("   %s: %d chaves de topo, %s B serializados" % (nome, len(pesos), format(tot, ",")))
        for k, b in pesos[:25]:
            linha("   ." + k, b)
        # o que e' leve: as chaves de veredito/estatuto
        leves = [(k, b) for k, b in pesos if b < 4000]
        print("   chaves com menos de 4 KB: %d, somando %s B" % (len(leves), format(sum(b for _, b in leves), ",")))

print("== 6. o kernel: fontes .lean (sem .lake), e so os enunciados + docstrings")
K = NOS / "tgl_kernel"
fontes = [f for f in K.rglob("*.lean") if ".lake" not in f.parts]
totb = sum(tam(f) for f in fontes)
DEC = re.compile(r"^[ \t]*(?:@\[[^\]]*\][ \t]*)?(?:(?:private|protected|noncomputable|partial|unsafe|nonrec)[ \t]+)*"
                 r"(theorem|lemma|def|abbrev|structure|class|instance|inductive|axiom|opaque)\b", re.M)
DOC = re.compile(r"/-[-!].*?-/", re.S)
tipos, enun_b, doc_b, n_dec = {}, 0, 0, 0
por_pasta = {}
for f in fontes:
    t = f.read_text(encoding="utf-8", errors="replace")
    rel = f.relative_to(K).parts
    chave = rel[0] if len(rel) > 1 else "(raiz)"
    por_pasta.setdefault(chave, [0, 0])
    por_pasta[chave][0] += len(t.encode("utf-8"))
    por_pasta[chave][1] += 1
    for m in DOC.finditer(t):
        doc_b += len(m.group(0).encode("utf-8"))
    for m in DEC.finditer(t):
        n_dec += 1
        tipos[m.group(1)] = tipos.get(m.group(1), 0) + 1
        resto = t[m.start(): m.start() + 2500]
        corte = len(resto)
        for marca in (":=", "\n\n", " where\n", "\nwhere"):
            i = resto.find(marca)
            if 0 < i < corte:
                corte = i
        enun_b += len(resto[:corte].encode("utf-8"))
res["kernel"] = {"fontes": len(fontes), "bytes": totb, "declaracoes": n_dec, "tipos": tipos, "enunciados_bytes": enun_b,
                 "docstrings_bytes": doc_b, "por_pasta": por_pasta}
linha("kernel: %d fontes .lean" % len(fontes), totb)
linha("  so os enunciados (%d declaracoes)" % n_dec, enun_b)
linha("  so as docstrings e os cabecalhos de modulo", doc_b)
linha("  enunciados + docstrings", enun_b + doc_b)
print("   declaracoes por tipo: " + ", ".join("%s %d" % kv for kv in sorted(tipos.items(), key=lambda kv: -kv[1])))
print("   por pasta: " + "; ".join("%s %d arq %s B" % (k, v[1], format(v[0], ",")) for k, v in sorted(por_pasta.items(), key=lambda kv: -kv[1][0])[:8]))

print("== 7. a torre: o circuito C2 (o kernel) como a torre o mediu")
try:
    T = json.loads((TORRE / "TORRE.json").read_text(encoding="utf-8"))
    for c in T["circuitos"]:
        if c["id"] in ("C2", "C3", "C8"):
            print("   %s %s: %s tk em %d folhas; as 8 maiores:" % (c["id"], c["nome"], format(c["tokens"], ","), len(c["folhas"])))
            for x in sorted(c["folhas"], key=lambda x: -x["tokens"])[:8]:
                print("      ~%10s tk  %s" % (format(x["tokens"], ","), x["caminho"][-110:]))
except Exception as e:  # noqa: BLE001
    print("   FALHA ao ler TORRE.json: %s" % type(e).__name__)
linha("CATALOGO_PEDRAS.md", tam(TORRE / "CATALOGO_PEDRAS.md"))

OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("gravado:", OUT)
