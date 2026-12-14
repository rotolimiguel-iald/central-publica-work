# -*- coding: utf-8 -*-
r"""Custódia v417 (14/12/2026, claude-site-custodia): a DECLARAÇÃO DE EXAME da cadeia de selo fora de ±50% da anterior, que o C3 pede
(tools\custodia_g1\central.py, _cadeia_fora_da_faixa_declarada). A contagem e o sha256 da lista vêm do candidato que o C3 gravou; os números
do exame são medidos aqui, do disco; nada é digitado de memória. Sem --gravar, só mostra."""
import collections
import hashlib
import json
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
V = "v417"
CAND = CEN / "work" / "custodia_v417_14dez" / ("C3_CADEIA_FORA_DA_FAIXA_%s_candidato.json" % V)
CADEIA = CEN / "work" / "cadeia_de_selo" / V
HANDOFF = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós") / ("HANDOFF_%s_CUSTODIA.md" % V)
DEST = CEN / "work" / "custodia_G1" / "decisoes" / ("CADEIA_DE_SELO_FORA_DA_FAIXA_%s.json" % V)


def sha16(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


def fmt(n):
    return format(n, ",").replace(",", ".")


c = json.loads(CAND.read_text(encoding="utf-8"))
lista = c["lista"]
assert len(lista) == c["arquivos_no_cofre"]
assert hashlib.sha256("\n".join(sorted(lista)).encode("utf-8")).hexdigest() == c["lista_sha256"], "o sha256 da lista não confere com o candidato"
faltam = [x for x in lista if not (CADEIA / x).is_file()]
assert not faltam, faltam[:3]
tam = {x: (CADEIA / x).stat().st_size for x in lista}
total, maior = sum(tam.values()), max(tam.items(), key=lambda kv: kv[1])
lean = sum(1 for x in lista if x.lower().endswith(".lean"))
pyc = sum(1 for x in lista if "__pycache__" in x)
do_kernel = sum(1 for x in lista if x.startswith("kernel/"))
a = {x.split("/", 1)[1] for x in lista if x.startswith("congelado_20261201_132409/")}
b = {x.split("/", 1)[1] for x in lista if x.startswith("congelado_20261213_141733/")}
iguais = sum(1 for x in a & b if (CADEIA / "congelado_20261201_132409" / x).read_bytes() == (CADEIA / "congelado_20261213_141733" / x).read_bytes())
n3 = collections.Counter("/".join(x.split("/")[:3]) for x in lista)
n2 = collections.Counter("/".join(x.split("/")[:2]) for x in lista)
h = HANDOFF.read_text(encoding="utf-8").splitlines()
linha7 = next((i + 1, l) for i, l in enumerate(h) if "O que entrou, por origem" in l)
for marca in ("161 módulos da casa, congelados por bytes", "MANIFESTO_RAMO_v417.json", "MANIFESTO_FONTES_v417.json", "PEDRAS_C1_v417.json", "689 arquivos de terceiros"):
    assert marca in linha7[1], marca
for nome in ("MANIFESTO_RAMO_v417.json", "MANIFESTO_FONTES_v417.json"):
    assert nome in lista, nome
por_pasta = ", ".join("%s %d" % (k, n) for k, n in sorted(c["por_pasta"].items(), key=lambda kv: (-kv[1], kv[0])))

# o que a regra do C3 deixa FORA, medido com o MESMO filtro da ferramenta (FORA_RE, LIM e o limite de 250 caracteres do caminho no cofre)
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import central as C3  # noqa: E402
from custodia_g1.caminhos import Caminhos  # noqa: E402

cofre = Caminhos().cofre(V)
fora, longos, entram = collections.Counter(), collections.Counter(), 0
for p in CADEIA.rglob("*"):
    if not p.is_file():
        continue
    rel = p.relative_to(CADEIA)
    top = rel.parts[0] if len(rel.parts) > 1 else None
    if top and C3.FORA_RE.match(top):
        fora["pasta " + top] += 1
    elif any(x in ("raiz", "temp", "__pycache__", ".lake") for x in rel.parts[:-1]):
        fora["temporarios"] += 1
    elif len(str(cofre / ("cadeia_de_selo_" + V) / V / rel)) > 250:
        fora["caminho longo"] += 1
        longos["/".join(rel.parts[:3])] += 1
    elif ".bak_" in rel.name:
        fora["bak"] += 1
    elif p.stat().st_size > C3.LIM:
        fora["grande"] += 1
    else:
        entram += 1
assert entram == len(lista), (entram, len(lista))
assert all("CLRSLean" in k for k in longos), longos

d = {
    "versao": V,
    "arquivos_no_cofre": c["arquivos_no_cofre"],
    "lista_sha256": c["lista_sha256"],
    "anterior": {"versao": c["anterior"], "arquivos_no_cofre": c["arquivos_no_cofre_anterior"], "razao": c["razao"]},
    "por": "claude-site-custodia (a custódia), 14/12/2026, depois de o C3 parar às 06:29 com a lista exata no candidato (%s, sha16 %s)" % (CAND.name, sha16(CAND)),
    "exame": [
        "A pergunta da guarda: diretório de ensaio novo entrando calado? Resposta do exame: não. Dos %s arquivos da lista, %s são fontes Lean; a v417 "
        "traz 850 arquivos novos no kernel (161 módulos da casa e 689 de uma biblioteca de terceiros), e a cadeia guarda as fontes congeladas de onde "
        "eles entraram. A lista soma %s bytes; o maior arquivo tem %s bytes (%s); nenhum falta no disco." % (
            fmt(len(lista)), fmt(lean), fmt(total), fmt(maior[1]), maior[0]),
        "O handoff da v417 (HANDOFF_v417_CUSTODIA.md, sha16 %s, linha %d, item «O que entrou, por origem») diz de onde entraram os módulos: do ramo que o "
        "autor publicou (MANIFESTO_RAMO_v417.json), da pasta de trabalho do executor (MANIFESTO_FONTES_v417.json), da gerência (PEDRAS_C1_v417.json) e os "
        "arquivos de terceiros lidos do commit citado. As pastas da cadeia são esses registros: congelado_ramo_20261213_141435 (%d arquivos), "
        "congelado_20261213_141733/executor (%d), candidatas_c1 (%d), congelado_20261213_141733/biblioteca/CLRSLean (%d), integradas/TGLExt (%d) e "
        "limpas/TGLExt (%d, dos quais %d em limpas/TGLExt/CLRSLean)." % (
            sha16(HANDOFF), linha7[0], c["por_pasta"].get("congelado_ramo_20261213_141435", 0), n2.get("congelado_20261213_141733/executor", 0),
            c["por_pasta"].get("candidatas_c1", 0), n3.get("congelado_20261213_141733/biblioteca/CLRSLean", 0), n2.get("integradas/TGLExt", 0),
            n2.get("limpas/TGLExt", 0), n3.get("limpas/TGLExt/CLRSLean", 0)),
        "Há dois congelados datados: o de 01/12 (congelado_20261201_132409, %d arquivos) está inteiro, byte a byte, no de 13/12 (congelado_20261213_141733, "
        "%d arquivos; %d comuns, %d idênticos, %d só no de 13/12). São dois registros com data, não uma sobra: ficam os dois." % (
            len(a), len(b), len(a & b), iguais, len(b - a)),
        "Ficam fora da cópia, pela regra do C3, medidos com o mesmo filtro da ferramenta: a pasta kernel da cadeia (%d arquivos; o kernel vai inteiro em "
        "tgl_kernel_v417), %d arquivo(s) temporário(s) (__pycache__ e semelhantes), %d estado(s) superado(s) (.bak_), %d arquivo(s) acima de 5 MB e %d arquivos "
        "cujo caminho no cofre passaria de 250 caracteres. Estes últimos são todos da biblioteca de terceiros, nas cópias congeladas e limpas (%s); as "
        "fontes dela vão inteiras no tgl_kernel_v417 (689 arquivos) e seguem inteiras em work\\cadeia_de_selo\\v417. Conferido na lista: %d arquivo(s) de "
        "kernel/ e %d de __pycache__." % (
            fora.get("pasta kernel", 0), fora.get("temporarios", 0), fora.get("bak", 0), fora.get("grande", 0), fora.get("caminho longo", 0),
            ", ".join("%s %d" % (k, n) for k, n in sorted(longos.items())), do_kernel, pyc),
        "Entram também relatórios de ensaio, que são arquivos de resultado e não diretórios de ensaio: ensaio_handoff (%d), previa_handoff (%d) e, no "
        "primeiro nível, os ENSAIO_A_SECO_v417_*.json e as CONFERENCIA_POS_RODADA_*_v417_*.json. Pastas desse tipo já entraram em cadeias anteriores "
        "(a declaração da v415 as lista)." % (c["por_pasta"].get("ensaio_handoff", 0), c["por_pasta"].get("previa_handoff", 0)),
        "Por pasta (contagem do C3, desta lista exata): " + por_pasta,
    ],
}
txt = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
print(txt)
if "--gravar" not in sys.argv:
    print("MODO SECO: nada foi gravado (use --gravar)")
    sys.exit(0)
if DEST.exists():
    raise SystemExit("PARAR: %s já existe; não se sobrescreve" % DEST)
tmp = DEST.with_name(DEST.name + ".tmp")
tmp.write_bytes(txt.encode("utf-8"))
assert tmp.stat().st_size == len(txt.encode("utf-8"))
os.replace(tmp, DEST)
print("GRAVADO: %s (sha16 %s)" % (DEST, sha16(DEST)))
