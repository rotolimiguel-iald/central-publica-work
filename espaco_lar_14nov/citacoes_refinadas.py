# -*- coding: utf-8 -*-
"""The citations that keep a file of the three cold folders in place (14/11/2026).

Rule: POINTERS and what is PUBLISHED keep a file in place; INVENTORIES do not.

Inputs (each must be newer than the ACOM index of the set, or this refuses):
  referencias_frias.json    text files up to 20 MB that name a path inside the folders (referencias_frias.py)
  referencias_grandes.json  text files above 20 MB and the live ACOM memory database (referencias_grandes.py)
  the public index of central-publica-work, read here entry by entry (whole index and every part). A published file
  whose origin disappears leaves the public index and is removed from the public repository at the next update
  (mesclar_incremento.py, step 3; atualizar_repo_publico.py, git rm). Disk cleanup must never cause that, so every
  published file of the three folders stays in place.

Not counted as citation (lists that name every file they saw, not pointers anyone follows; measured 14/11/2026):
  ja_vistos_*.json (what the public builder already saw: its index plus its exclusions); varredura_* in
  work\\central_publica_22out (scan reports of the public pipeline); C:\\IALD\\Central_publica\\_incr_* (historical
  incremental rounds); the public index files and EXCLUSOES_PUBLICAS.json (the exact published list is read from the
  index itself); copies of the folders' own files under C:\\IALD\\Central_publica\\central-publica-work\\<folder>
  (self-references); C:\\IALD\\Central de Patentes_BACKUPS (snapshot copies; the live originals are scanned in place);
  C:\\IALD\\Central_publica\\_backup_indice_* (backup copies of the public index); FILE_INVENTORY.jsonl (an acervo's
  list of every file it saw); C:\\IALD\\ANCORAS_DE_DATA (the date-anchor manifests: the proof holds through the bytes,
  which the ACOM set gives back identical, sha256 per file); this operation's own folder (its tools and reports).
Everything else that names a file of the three folders (memory, routes, scripts, ACOM memory, the ChatGPT acervo,
custody, other work) keeps that file in place.

Output: referencias_frias_refinadas.json, in the format of referencias_frias.json (acom_frio.py reads it), plus the
rule, the sha256 of every input, and the inventories set aside with their reason.
"""
import hashlib
import json
import lzma
import os
import re
import sys
import time
from pathlib import Path

B = "\\"
AQUI = Path(__file__).resolve().parent
INDICE = Path(r"C:\IALD\Central de Patentes\work\_ACOM_FRIO_14nov\INDICE.json.xz")
PUB = Path(r"C:\IALD\Central_publica\central-publica-work")
ALVOS = ("rite394_20261015", "fecho_objetivo_o25", "v388_kernel")
ENTRADAS = [AQUI / "referencias_frias.json", AQUI / "referencias_grandes.json"]
SAIDA = AQUI / "referencias_frias_refinadas.json"
MARCA_PUB = "PUBLICADO: central-publica-work (INDICE_PUBLICO)"
CAUDA = re.compile(r"(?:#.*|:\d+(?::\d+)?|[.:!?]+)$")      # prose and line anchors: foo.json. / foo.py:42 / foo.md#x


def nc(p):
    return os.path.normcase(str(p))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fp:
        for b in iter(lambda: fp.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def motivo_inventario(quem):
    q, base = nc(quem), os.path.basename(nc(quem))
    if base.startswith("ja_vistos_"):
        return "ja_vistos: o que o construtor publico ja viu (indice + exclusoes)"
    if q.startswith(nc(r"C:\IALD\Central de Patentes\work\central_publica_22out") + B) and base.startswith("varredura_"):
        return "varredura da esteira publica"
    if q.startswith(nc(r"C:\IALD\Central_publica") + B + "_incr_"):
        return "rodada incremental historica da Central publica"
    if q == nc(PUB / "INDICE_PUBLICO.json") or q.startswith(nc(PUB / "INDICE_PUBLICO_PARTES") + B):
        return "indice publico (lido inteiro aqui, entrada por entrada)"
    if base == "exclusoes_publicas.json":
        return "exclusoes publicas"
    for a in ALVOS:
        if q.startswith(nc(PUB / a) + B):
            return "copia publica da propria pasta (autorreferencia)"
    if q.startswith(nc(r"C:\IALD\Central de Patentes_BACKUPS") + B):
        return "copia de backup (o original vivo foi varrido no lugar)"
    if q.startswith(nc(r"C:\IALD\Central_publica") + B + "_backup_indice_"):
        return "copia de backup do indice publico"
    if q.startswith(nc(AQUI) + B):
        return "esta operacao (ferramentas e relatorios da propria poda)"
    if base == "file_inventory.jsonl":
        return "inventario de arquivos do acervo (lista tudo o que viu)"
    if q.startswith(nc(r"C:\IALD\ANCORAS_DE_DATA") + B):
        return "manifesto da ancora de datas (a prova vale pelos bytes, que o conjunto ACOM devolve identicos)"
    return None


def publicados():
    """Rels (backslash) of the three folders published in central-publica-work: whole index U every part."""
    out = set()
    fontes = [PUB / "INDICE_PUBLICO.json"]
    partes = json.load(open(PUB / "INDICE_PUBLICO_PARTES" / "PARTES.json", encoding="utf-8"))["partes"]
    fontes += [PUB / "INDICE_PUBLICO_PARTES" / os.path.basename(p if isinstance(p, str) else p["arquivo"])
               for p in partes]
    contagem = {}
    for f in fontes:
        n = 0
        for a in json.load(open(f, encoding="utf-8"))["arquivos"]:
            c = a["caminho"]
            if c.split("/", 1)[0] in ALVOS:
                out.add(c.replace("/", B))
                n += 1
        contagem[str(f)] = n
    return out, fontes, contagem


def main():
    idx_m = INDICE.stat().st_mtime
    for e in ENTRADAS:
        if not e.exists() or e.stat().st_mtime < idx_m:
            raise SystemExit(f"RECUSA: {e} ausente ou anterior ao indice ACOM (rode a varredura de novo)")
    indice = json.loads(lzma.decompress(INDICE.read_bytes()).decode("utf-8"))
    por_nc = {nc(f["rel"]): f["rel"] for f in indice["arquivos"]}
    tam = {f["rel"]: f["tam"] for f in indice["arquivos"]}

    def achar(rel):
        r = por_nc.get(nc(rel))
        if r is None:
            r = por_nc.get(nc(CAUDA.sub("", rel)))
        return r

    citados, excluidos, nao_achados = {}, {}, 0
    for e in ENTRADAS:
        for a in json.load(open(e, encoding="utf-8"))["arquivos_que_citam"]:
            quem = a["arquivo"]
            m = motivo_inventario(quem)
            if m:
                excluidos[quem] = {"motivo": m, "refs": len(a["refs"])}
                continue
            for pasta, r in a["refs"]:
                if not r:
                    continue
                rel = achar(pasta + B + r)
                if rel is None:
                    nao_achados += 1
                    continue
                citados.setdefault(rel, set()).add(quem)
    so_ponteiro = set(citados)
    pub, fontes_pub, contagem_pub = publicados()
    pub_no_indice = {por_nc[nc(r)] for r in pub if nc(r) in por_nc}
    if len(pub_no_indice) != len(pub):
        raise SystemExit(f"RECUSA: {len(pub) - len(pub_no_indice)} publicados fora do indice ACOM")
    for rel in pub_no_indice:
        citados.setdefault(rel, set()).add(MARCA_PUB)
    saida = {"regra": __doc__, "criado": time.strftime("%Y-%m-%d %H:%M:%S"),
             "indice_acom": str(INDICE), "indice_acom_sha256": sha256(INDICE),
             "fontes": {str(f): sha256(f) for f in ENTRADAS + fontes_pub},
             "publicados_por_fonte": contagem_pub,
             "n_citados": len(citados), "n_por_ponteiro": len(so_ponteiro), "n_publicados": len(pub_no_indice),
             "refs_sem_arquivo_no_indice": nao_achados,
             "excluidos_como_inventario": excluidos, "citados": {}}
    for rel, q in sorted(citados.items()):
        p, _, r = rel.partition(B)
        saida["citados"].setdefault(p, {})[r] = sorted(q)
    tmp = SAIDA.with_suffix(".json.tmp")
    with open(tmp, "w", encoding="utf-8") as fp:
        json.dump(saida, fp, ensure_ascii=False, indent=1)
    os.replace(tmp, SAIDA)
    gb = lambda s: round(sum(tam[x] for x in s) / 2**30, 2)
    print(f"ficam no lugar: {len(citados)} arquivos, {gb(citados)} GB "
          f"(por ponteiro {len(so_ponteiro)} / {gb(so_ponteiro)} GB; publicados {len(pub_no_indice)} / "
          f"{gb(pub_no_indice)} GB; nos dois {len(so_ponteiro & pub_no_indice)})")
    for p in ALVOS:
        s = {r for r in citados if r.split(B, 1)[0] == p}
        print(f"  {p}: {len(s)} arquivos, {gb(s)} GB")
    print(f"inventarios postos de lado: {len(excluidos)} arquivos; refs sem arquivo no indice: {nao_achados}")
    for quem, v in sorted(excluidos.items(), key=lambda kv: -kv[1]["refs"])[:12]:
        print(f"  {v['refs']:6d}  {v['motivo'][:48]:48s}  {quem}")
    print(f"gravado {SAIDA} ({sha256(SAIDA)[:16]})")


if __name__ == "__main__":
    sys.exit(main())
