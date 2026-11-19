# -*- coding: utf-8 -*-
"""acom_frio — pack cold work folders into ACOM archive containers, verify, restore-test, then prune.

Operator's order (14/11/2026): «concordo com a regra para não encher de novo. pode prosseguir», answering
«Quer que eu rode o ACOM nas três pastas frias esta noite?». The folders: work\\rite394_20261015,
work\\fecho_objetivo_o25, work\\v388_kernel.

Design (no step deletes anything until every earlier step has passed):
  inventario  walk the folders (links never followed), hash every file whose size is shared, and keep each
              content ONCE (the same 16.5 GB KiDS catalogue sits three times in rite394; mathlib five times).
              Contents are split into parts by contiguous path ranges, balanced by estimated packing time.
  empacotar   one ACOM archive container per part, written by the device's own pack_stream (acom_archive,
              BR102025026951-1), in parallel workers at background priority (the native training owns the
              machine). Each part is verified in the same worker: every entry decompressed and hashed against
              the manifest, and every original re-read from disk and hashed against the same manifest.
  indice      the global index (every original file: size, mtime_ns, sha256, part or "copy of"), plus the
              empty folders; written as INDICE.json.xz and also packed as part 000 (readable by acom_pack).
  ensaiar     full restore of the set into a scratch folder outside C:\\IALD, using the same code shipped as
              restaurar_acom_frio.py; then every file is checked (count, size, mtime, sha256 chain) and a
              sample is compared byte by byte against the original. The scratch restore is then removed.
  instalar    move the verified set from the build folder (C:\\t, not mirrored) into
              work\\_ACOM_FRIO_14nov (same volume: a rename), re-check every container's sha256.
  podar       delete the originals that are in the index and unchanged since the inventory, except files cited
              elsewhere (they stay in place); write LEIA_ACOM.md/json in each folder (the door to the set).
              The citations come from citacoes_refinadas.py (14/11 19:25): pointers (memory, routes, scripts,
              the bench, the ACOM memory) plus every file published in central-publica-work; inventories that
              list everything they saw do not count. Refuses links pointing in from outside, and a scan older
              than the index.

Nothing here writes to D:. The mirror sees the result on its next run (needs one released run).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import ctypes
import hashlib
import importlib.util
import io
import json
import lzma
import os
import random
import shutil
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_E = os.environ.get                               # overrides exist only for the synthetic test
BASE = Path(_E("ACOM_FRIO_BASE", r"C:\IALD\Central de Patentes\work"))
PASTAS = _E("ACOM_FRIO_PASTAS", "rite394_20261015,fecho_objetivo_o25,v388_kernel").split(",")
BUILD = Path(_E("ACOM_FRIO_BUILD", r"C:\t\acom_frio_14nov"))   # outside C:\IALD: the mirror never sees partial work
ENSAIO = Path(_E("ACOM_FRIO_ENSAIO", r"C:\t\acom_frio_14nov_ensaio"))
DESTINO_SET = BASE / "_ACOM_FRIO_14nov"
DISPOSITIVO = Path(r"C:\IALD\Central de Patentes\patents\BR102025026951-1_ACOM\dispositivo")
# (14/11/2026 19:25) the refined citations (citacoes_refinadas.py): pointers + every file published in central-publica-work;
# the raw scan also counted inventories (ja_vistos, the public index, the date-anchor manifest) and missed files > 20 MB
CITACOES = Path(_E("ACOM_FRIO_CITACOES", str(AQUI / "referencias_frias_refinadas.json")))
RECIBOS = Path(_E("ACOM_FRIO_RECIBOS", str(AQUI / "recibos")))
CAP = 64 * 1024 * 1024
DEDUP_MIN = 4096                                  # tiny files are packed as they are (cost nothing)
VEL_PEQ = 1.0 * 2**20                             # bytes/s measured 14/11 (device codec path)
VEL_GRANDE = 2.3 * 2**20                          # bytes/s measured 14/11 (streamed LZMA path)
ALVO_PARTE_S = float(_E("ACOM_FRIO_ALVO_S", "1500"))   # ~25 min per part at the measured speed
INDICE_NOME = "__acom_frio_indice__.json"


# ───────────────────────────────────────────────────────── helpers
def carregar_arquivo():
    if str(DISPOSITIVO) not in sys.path:
        sys.path.insert(0, str(DISPOSITIVO))
    if "acom_archive" in sys.modules:
        return sys.modules["acom_archive"]
    spec = importlib.util.spec_from_file_location("acom_archive", str(DISPOSITIVO / "acom_archive.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["acom_archive"] = mod
    spec.loader.exec_module(mod)
    return mod


def prioridade_de_fundo():
    """Background mode: lower CPU, I/O and memory priority (Windows). Falls back to IDLE class."""
    try:
        k = ctypes.windll.kernel32
        h = k.GetCurrentProcess()
        if not k.SetPriorityClass(h, 0x00100000):    # PROCESS_MODE_BACKGROUND_BEGIN
            k.SetPriorityClass(h, 0x00000040)        # IDLE_PRIORITY_CLASS
    except Exception:
        pass


def sha256_arquivo(p, bufsize=8 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as fp:
        for b in iter(lambda: fp.read(bufsize), b""):
            h.update(b)
    return h.hexdigest()


def sha256_e_tamanho(p):
    return sha256_arquivo(p)


def salvar_json(p, obj, xz=False):
    p = Path(p)
    tmp = p.with_name(p.name + ".tmp")
    data = json.dumps(obj, ensure_ascii=False, indent=None if xz else 1).encode("utf-8")
    if xz:
        data = lzma.compress(data, preset=6)
    with open(tmp, "wb") as fp:
        fp.write(data)
        fp.flush()
        os.fsync(fp.fileno())
    os.replace(tmp, p)


def ler_json(p):
    p = Path(p)
    data = p.read_bytes()
    if p.suffix == ".xz":
        data = lzma.decompress(data)
    return json.loads(data.decode("utf-8"))


def log(msg, arquivo=None):
    linha = time.strftime("%Y-%m-%d %H:%M:%S ") + msg
    try:
        print(linha, flush=True)
    except Exception:
        pass
    with open(arquivo or (BUILD / "acom_frio.log"), "a", encoding="utf-8") as fp:
        fp.write(linha + "\n")


def custo(tam):
    return tam / (VEL_PEQ if tam <= CAP else VEL_GRANDE)


# ───────────────────────────────────────────────────────── inventario
def caminhar(raiz: Path):
    arquivos, vazias, elos = [], [], []
    pilha = [raiz]
    while pilha:
        d = pilha.pop()
        vazio = True
        with os.scandir(d) as it:
            for e in it:
                vazio = False
                if e.is_symlink() or e.is_junction():
                    elos.append([os.path.relpath(e.path, BASE), os.readlink(e.path)])
                elif e.is_dir(follow_symlinks=False):
                    pilha.append(e.path)
                else:
                    st = e.stat(follow_symlinks=False)
                    arquivos.append((os.path.relpath(e.path, BASE), st.st_size, st.st_mtime_ns))
        if vazio and Path(d) != raiz:
            vazias.append(os.path.relpath(d, BASE))
    return arquivos, vazias, elos


def _hash_um(rel):
    return rel, sha256_arquivo(BASE / rel)


def citados_existentes():
    """Files (not folders) cited from outside the three folders; they stay unpacked in place."""
    if not CITACOES.exists():
        raise SystemExit("RECUSA: falta referencias_frias.json (rode referencias_frias.py antes)")
    dados = ler_json(CITACOES)
    out = set()
    for pasta, rels in dados.get("citados", {}).items():
        for rel in rels:
            p = BASE / pasta / rel if rel else BASE / pasta
            if p.is_file():
                out.add(os.path.relpath(p, BASE))
    return out


MARCA_PUB = "PUBLICADO: central-publica-work (INDICE_PUBLICO)"     # written by citacoes_refinadas.py


def citados_publicados():
    """The cited files whose only reason to stay is being published (citacoes_refinadas.py marks them)."""
    dados = ler_json(CITACOES)
    out = set()
    for pasta, rels in dados.get("citados", {}).items():
        for rel, quem in rels.items():
            if rel and quem == [MARCA_PUB]:
                out.add(pasta + "\\" + rel)
    return out


def cmd_inventario(a):
    BUILD.mkdir(parents=True, exist_ok=True)
    if any(BUILD.glob("parte_*.acom*")):
        raise SystemExit(f"RECUSA: {BUILD} ja tem partes; use outra pasta ou limpe-a de proposito")
    prioridade_de_fundo()
    t0 = time.time()
    arquivos, vazias, elos = [], [], []
    for nome in PASTAS:
        r = BASE / nome
        if not r.is_dir():
            raise SystemExit(f"RECUSA: pasta ausente: {r}")
        f, v, e = caminhar(r)
        arquivos += f
        vazias += v
        elos += e
    if elos:
        raise SystemExit(f"RECUSA: ha elos (junction/symlink) nas pastas, nao previstos: {elos[:5]}")
    arquivos.sort(key=lambda t: t[0].casefold())
    log(f"inventario: {len(arquivos)} arquivos, {sum(t[1] for t in arquivos) / 2**30:.2f} GB, "
        f"{len(vazias)} pastas vazias, {time.time() - t0:.0f}s")

    # hash every file whose size is shared (candidates for duplicate content)
    por_tam = {}
    for rel, tam, _m in arquivos:
        if tam >= DEDUP_MIN:
            por_tam.setdefault(tam, []).append(rel)
    candidatos = [rel for rels in por_tam.values() if len(rels) > 1 for rel in rels]
    log(f"hash dos candidatos a copia: {len(candidatos)} arquivos, "
        f"{sum((BASE / r).stat().st_size for r in candidatos) / 2**30:.2f} GB")
    shas = {}
    with cf.ProcessPoolExecutor(max_workers=a.workers, initializer=prioridade_de_fundo) as ex:
        for rel, h in ex.map(_hash_um, candidatos, chunksize=64):
            shas[rel] = h
    log(f"hash pronto, {time.time() - t0:.0f}s")

    canon_de_sha = {}
    copia_de = {}
    for rel, tam, _m in arquivos:              # sorted: the first path of each content is the canonical one
        h = shas.get(rel)
        if h is None:
            continue
        if h in canon_de_sha:
            copia_de[rel] = canon_de_sha[h]
        else:
            canon_de_sha[h] = rel

    conteudos = [(rel, tam, m) for rel, tam, m in arquivos if rel not in copia_de]
    # contiguous ranges, cut by estimated time; a big file may fill a part alone
    total = sum(custo(t) for _r, t, _m in conteudos)
    alvo = max(ALVO_PARTE_S, min(4 * ALVO_PARTE_S, total / (a.workers * 3)))
    partes, atual, acum = [], [], 0.0
    for item in conteudos:
        c = custo(item[1])
        if atual and acum + c > alvo:
            partes.append(atual)
            atual, acum = [], 0.0
        atual.append(item)
        acum += c
        if len(atual) >= 200_000:               # far below the archive's 500k backstop
            partes.append(atual)
            atual, acum = [], 0.0
    if atual:
        partes.append(atual)

    plano = {
        "criado": time.strftime("%Y-%m-%d %H:%M:%S"),
        "ordem": "operador 14/11/2026: «concordo com a regra para não encher de novo. pode prosseguir»",
        "base": str(BASE), "pastas": PASTAS, "dedup_min_bytes": DEDUP_MIN,
        "arquivos": [{"rel": rel, "tam": tam, "mtime_ns": m, "sha256": shas.get(rel),
                      "copia_de": copia_de.get(rel)} for rel, tam, m in arquivos],
        "pastas_vazias": vazias,
        "partes": [{"n": i + 1, "arquivos": [r for r, _t, _m in p], "bytes": sum(t for _r, t, _m in p),
                    "custo_estimado_s": round(sum(custo(t) for _r, t, _m in p))} for i, p in enumerate(partes)],
    }
    salvar_json(BUILD / "PLANO.json.xz", plano, xz=True)
    bytes_tot = sum(t for _r, t, _m in arquivos)
    bytes_copias = sum(t for rel, t, _m in arquivos if rel in copia_de)
    resumo = {
        "arquivos": len(arquivos), "gb_total": round(bytes_tot / 2**30, 2),
        "copias": len(copia_de), "gb_copias_guardadas_uma_vez": round(bytes_copias / 2**30, 2),
        "conteudos_a_empacotar": len(conteudos),
        "gb_a_empacotar": round((bytes_tot - bytes_copias) / 2**30, 2),
        "partes": len(partes), "custo_total_estimado_h_1_worker": round(total / 3600, 1),
        "pastas_vazias": len(vazias),
        "plano_sha256": sha256_arquivo(BUILD / "PLANO.json.xz"),
    }
    salvar_json(BUILD / "PLANO_RESUMO.json", resumo)
    log("inventario pronto: " + json.dumps({k: v for k, v in resumo.items() if k != "citados_ficam_no_lugar"},
                                           ensure_ascii=False))


# ───────────────────────────────────────────────────────── empacotar + verificar (one part per worker)
def _stream_xz_sha(fp, off, length):
    """sha256 of an xz record decompressed in chunks (big files never sit whole in RAM)."""
    fp.seek(off)
    d = lzma.LZMADecompressor()
    h = hashlib.sha256()
    n = 0
    resto = length
    while resto > 0:
        bloco = fp.read(min(8 << 20, resto))
        if not bloco:
            raise ValueError("record truncado")
        resto -= len(bloco)
        out = d.decompress(bloco)
        h.update(out)
        n += len(out)
        while not d.needs_input and not d.eof:
            out = d.decompress(b"")
            h.update(out)
            n += len(out)
    if not d.eof:
        raise ValueError("stream xz incompleto")
    return h.hexdigest(), n


def ler_manifesto(arch, caminho):
    with open(caminho, "rb") as fp:
        header = arch._read_header(fp)
        manifest, _m = arch._load_manifest(fp, header, None)
    return header, manifest


def verificar_conteiner(arch, caminho, esperados):
    """Every entry decompressed and hashed against the manifest; returns {rel: sha256}."""
    header, manifest = ler_manifesto(arch, caminho)
    entradas = manifest.get("entries", [])
    if len(entradas) != len(esperados):
        raise ValueError(f"contagem {len(entradas)} != {len(esperados)}")
    out = {}
    with open(caminho, "rb") as fp:
        for e, rel in zip(entradas, esperados):
            if e["path"] != rel.replace("\\", "/"):
                raise ValueError(f"ordem/caminho divergente: {e['path']} != {rel}")
            if e["method"] == arch.M_XZ and e.get("size") is None:
                h, _n = _stream_xz_sha(fp, e["off"], e["len"])
                if h != e["sha256"]:
                    raise ValueError(f"SHA-256 nao confere (xz): {rel}")
            else:
                arch._extract_one(fp, e, None, None)    # raises if the hash differs
            out[rel] = e["sha256"]
    return header, manifest, out


def _empacotar_parte(args):
    n, rels, plano_info = args
    prioridade_de_fundo()
    arch = carregar_arquivo()
    tmp = BUILD / f"parte_{n:03d}.acom.tmp"
    final = BUILD / f"parte_{n:03d}.acom"
    recibo = BUILD / f"parte_{n:03d}.recibo.json"
    if final.exists() and recibo.exists():
        return ler_json(recibo)
    t0 = time.time()

    def entradas():
        for rel in rels:
            p = BASE / rel
            yield (rel.replace("\\", "/"), (lambda f=p: open(f, "rb")), plano_info[rel][0])

    meta = {"source": "acom_frio_14nov", "parte": n, "base": str(BASE),
            "ordem": "operador 14/11/2026 (pastas frias do work)"}
    with open(tmp, "wb") as out:
        rep = arch.pack_stream(entradas(), out, meta=meta, untrusted=False)
    t1 = time.time()
    _h, manifest, shas = verificar_conteiner(arch, tmp, rels)
    divergencias = []
    for rel in rels:                                      # the originals, re-read now, against the manifest
        p = BASE / rel
        st = p.stat()
        tam, mt, sha_plano = plano_info[rel]
        if st.st_size != tam or st.st_mtime_ns != mt:
            divergencias.append({"rel": rel, "motivo": "mudou desde o inventario"})
            continue
        h = sha256_arquivo(p)
        if h != shas[rel] or (sha_plano and h != sha_plano):
            divergencias.append({"rel": rel, "motivo": "sha256 do original difere do contêiner"})
    metodos = {}
    for e in manifest["entries"]:
        metodos[e["method"]] = metodos.get(e["method"], 0) + 1
    os.replace(tmp, final)
    r = {"parte": n, "arquivos": len(rels), "bytes_entrada": sum(plano_info[x][0] for x in rels),
         "bytes_conteiner": final.stat().st_size, "sha256_conteiner": sha256_arquivo(final),
         "meta_chain": rep["meta_chain"], "metodos": metodos, "shas": shas,
         "divergencias": divergencias, "verificado": not divergencias,
         "s_empacotar": round(t1 - t0), "s_verificar": round(time.time() - t1)}
    salvar_json(recibo, r)
    return r


def cmd_empacotar(a):
    plano = ler_json(BUILD / "PLANO.json.xz")
    info = {f["rel"]: (f["tam"], f["mtime_ns"], f["sha256"]) for f in plano["arquivos"]}
    partes = plano["partes"]
    if a.so:
        partes = [p for p in partes if p["n"] in set(a.so)]
    # longest first: the big catalogue starts at once
    partes = sorted(partes, key=lambda p: -p["custo_estimado_s"])
    log(f"empacotar: {len(partes)} partes, {a.workers} workers em prioridade de fundo")
    falhas = 0
    with cf.ProcessPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(_empacotar_parte, (p["n"], p["arquivos"], {r: info[r] for r in p["arquivos"]})): p["n"]
                for p in partes}
        feitas = 0
        for fu in cf.as_completed(futs):
            n = futs[fu]
            feitas += 1
            try:
                r = fu.result()
                ok = r["verificado"]
                falhas += 0 if ok else 1
                log(f"parte {n:03d} {'OK' if ok else 'DIVERGENCIAS ' + str(len(r['divergencias']))}: "
                    f"{r['arquivos']} arq {r['bytes_entrada'] / 2**30:.2f} GB -> {r['bytes_conteiner'] / 2**30:.2f} GB "
                    f"({r['s_empacotar']}s + {r['s_verificar']}s)  [{feitas}/{len(partes)}]")
            except Exception as ex_:
                falhas += 1
                log(f"parte {n:03d} FALHOU: {type(ex_).__name__}: {ex_}  [{feitas}/{len(partes)}]")
    log(f"empacotar fim: {len(partes) - falhas} ok, {falhas} com falha")
    return 1 if falhas else 0


# ───────────────────────────────────────────────────────── indice
def cmd_indice(a):
    arch = carregar_arquivo()
    plano = ler_json(BUILD / "PLANO.json.xz")
    parte_de, sha_de = {}, {}
    for p in plano["partes"]:
        rec = BUILD / f"parte_{p['n']:03d}.recibo.json"
        if not (BUILD / f"parte_{p['n']:03d}.acom").exists() or not rec.exists():
            raise SystemExit(f"RECUSA: parte {p['n']} sem contêiner/recibo")
        r = ler_json(rec)
        if not r["verificado"]:
            raise SystemExit(f"RECUSA: parte {p['n']} com divergencias")
        for rel in p["arquivos"]:
            parte_de[rel] = p["n"]
            sha_de[rel] = r["shas"][rel]
    arquivos = []
    for f in plano["arquivos"]:
        rel = f["rel"]
        if f["copia_de"]:
            c = f["copia_de"]
            if sha_de[c] != f["sha256"]:
                raise SystemExit(f"RECUSA: copia {rel} nao confere com o canonico {c}")
            arquivos.append({"rel": rel, "tam": f["tam"], "mtime_ns": f["mtime_ns"], "sha256": f["sha256"],
                             "copia_de": c})
        else:
            arquivos.append({"rel": rel, "tam": f["tam"], "mtime_ns": f["mtime_ns"], "sha256": sha_de[rel],
                             "parte": parte_de[rel]})
    partes = []
    for p in plano["partes"]:
        r = ler_json(BUILD / f"parte_{p['n']:03d}.recibo.json")
        partes.append({"n": p["n"], "arquivo": f"parte_{p['n']:03d}.acom", "arquivos": r["arquivos"],
                       "bytes_entrada": r["bytes_entrada"], "bytes_conteiner": r["bytes_conteiner"],
                       "sha256": r["sha256_conteiner"], "meta_chain": r["meta_chain"],
                       "primeiro": p["arquivos"][0], "ultimo": p["arquivos"][-1]})
    indice = {"formato": "ACOM_FRIO_INDICE", "versao": 1, "criado": time.strftime("%Y-%m-%d %H:%M:%S"),
              "ordem": plano["ordem"], "base": plano["base"], "pastas": plano["pastas"],
              "codigo": {"acom_archive.py": sha256_arquivo(DISPOSITIVO / "acom_archive.py"),
                         "acom_codec.py": sha256_arquivo(DISPOSITIVO / "acom_codec.py"),
                         "acom_auto.py": (sha256_arquivo(DISPOSITIVO / "acom_auto.py")
                                          if (DISPOSITIVO / "acom_auto.py").exists() else None)},
              "partes": partes, "arquivos": arquivos, "pastas_vazias": plano["pastas_vazias"]}
    salvar_json(BUILD / "INDICE.json.xz", indice, xz=True)
    data = json.dumps(indice, ensure_ascii=False).encode("utf-8")
    tmp = BUILD / "parte_000.acom.tmp"
    # passed as a stream with its size: above 64 MB the archive takes its streamed LZMA path, never the codec
    with open(tmp, "wb") as out:
        arch.pack_stream(iter([(INDICE_NOME, (lambda: io.BytesIO(data)), len(data))]), out,
                         meta={"source": "acom_frio_14nov", "parte": 0, "conteudo": "indice"}, untrusted=False)
    verificar_conteiner(arch, tmp, [INDICE_NOME])
    os.replace(tmp, BUILD / "parte_000.acom")
    shutil.copy2(AQUI / "restaurar_acom_frio.py", BUILD / "restaurar_acom_frio.py")
    log(f"indice: {len(arquivos)} arquivos, {len(partes)} partes; INDICE.json.xz e parte_000.acom gravados")


# ───────────────────────────────────────────────────────── ensaiar (full restore test)
def cmd_ensaiar(a):
    if ENSAIO.exists() and any(ENSAIO.iterdir()):
        raise SystemExit(f"RECUSA: {ENSAIO} nao esta vazio")
    sys.path.insert(0, str(BUILD))       # the copy shipped with the set is the one tested (workers import it by name)
    sys.modules.pop("restaurar_acom_frio", None)
    rest = importlib.import_module("restaurar_acom_frio")
    if Path(rest.__file__).resolve() != (BUILD / "restaurar_acom_frio.py").resolve():
        raise SystemExit(f"RECUSA: importou outro restaurar_acom_frio: {rest.__file__}")
    t0 = time.time()
    rel_rest = rest.restaurar(BUILD, ENSAIO, workers=a.workers, log=log)
    log(f"ensaio: restauracao em {time.time() - t0:.0f}s: {json.dumps(rel_rest, ensure_ascii=False)[:400]}")
    indice = ler_json(BUILD / "INDICE.json.xz")
    faltas, difs = [], []
    for f in indice["arquivos"]:
        p = ENSAIO / f["rel"]
        try:
            st = p.stat()
        except FileNotFoundError:
            faltas.append(f["rel"])
            continue
        if st.st_size != f["tam"] or st.st_mtime_ns != f["mtime_ns"]:
            difs.append({"rel": f["rel"], "tam": [st.st_size, f["tam"]], "mtime_ns": [st.st_mtime_ns, f["mtime_ns"]]})
    vazias_ok = all((ENSAIO / v).is_dir() for v in indice["pastas_vazias"])
    # independent byte-by-byte comparison: every big file + a random sample of the rest
    rnd = random.Random(20261114)
    grandes = [f for f in indice["arquivos"] if f["tam"] > CAP]
    resto = [f for f in indice["arquivos"] if f["tam"] <= CAP]
    amostra = grandes + rnd.sample(resto, min(3000, len(resto)))
    bytes_dif = []
    for f in amostra:
        if not _iguais(BASE / f["rel"], ENSAIO / f["rel"]):
            bytes_dif.append(f["rel"])
    # sha chain: restored sha (verified while writing) == index sha == original sha (verified at packing)
    sha_dif = [r for r in rel_rest.get("sha_divergentes", [])]
    ok = not faltas and not difs and vazias_ok and not bytes_dif and not sha_dif and \
        rel_rest["arquivos"] == len(indice["arquivos"])
    r = {"ok": ok, "arquivos_indice": len(indice["arquivos"]), "arquivos_restaurados": rel_rest["arquivos"],
         "faltas": faltas[:50], "n_faltas": len(faltas), "diferencas": difs[:50], "n_diferencas": len(difs),
         "pastas_vazias_ok": vazias_ok, "amostra_byte_a_byte": len(amostra), "amostra_divergente": bytes_dif[:50],
         "sha_divergentes": sha_dif[:50], "s_total": round(time.time() - t0)}
    salvar_json(BUILD / "ENSAIO.json", r)
    log(f"ensaio {'OK' if ok else 'FALHOU'}: " + json.dumps({k: v for k, v in r.items()
                                                              if not isinstance(v, list)}, ensure_ascii=False))
    if ok and not a.manter:
        shutil.rmtree(ENSAIO)
        log(f"ensaio removido: {ENSAIO}")
    return 0 if ok else 1


def _iguais(a_, b_):
    with open(a_, "rb") as fa, open(b_, "rb") as fb:
        while True:
            x = fa.read(8 << 20)
            y = fb.read(8 << 20)
            if x != y:
                return False
            if not x:
                return True


# ───────────────────────────────────────────────────────── instalar + podar
def cmd_instalar(a):
    if not (BUILD / "ENSAIO.json").exists() or not ler_json(BUILD / "ENSAIO.json")["ok"]:
        raise SystemExit("RECUSA: ensaio de restauracao ausente ou falho")
    if DESTINO_SET.exists():
        raise SystemExit(f"RECUSA: {DESTINO_SET} ja existe")
    indice = ler_json(BUILD / "INDICE.json.xz")
    os.replace(BUILD, DESTINO_SET)                       # same volume: a rename, no data copied
    BUILD.mkdir(parents=True, exist_ok=True)             # the log keeps going in the build folder
    erros = []
    for p in indice["partes"]:
        f = DESTINO_SET / p["arquivo"]
        if not f.exists() or f.stat().st_size != p["bytes_conteiner"] or sha256_arquivo(f) != p["sha256"]:
            erros.append(p["arquivo"])
    log(f"instalar: conjunto em {DESTINO_SET}; conferencia das partes: {'OK' if not erros else erros}")
    return 0 if not erros else 1


VAULTS_VIVOS = [r"C:\IALD\TGL_IALD_NATIVE_QWEN5090\05_lora_adapters"]   # never listed (live training; c1 14/11)


def elos_para_dentro(alvos, raizes=(r"C:\IALD", r"C:\t")):
    """Links (junction/symlink) anywhere under `raizes` whose real target falls inside one of `alvos`.

    Suggested by the gerencia c1 (14/11): a citation scan does not see a junction from OUTSIDE pointing INSIDE.
    Links are never followed; the folders being pruned and the live training vaults are not descended into."""
    alvos_n = [os.path.normcase(os.path.realpath(str(x))) for x in alvos]
    pular = {os.path.normcase(str(x)) for x in alvos} | {os.path.normcase(v) for v in VAULTS_VIVOS}
    achados = []
    for raiz in raizes:
        pilha = [raiz]
        while pilha:
            d = pilha.pop()
            if os.path.normcase(d) in pular:
                continue
            try:
                it = os.scandir(d)
            except OSError:
                continue
            with it:
                for e in it:
                    try:
                        if e.is_symlink() or e.is_junction():
                            alvo = os.path.normcase(os.path.realpath(e.path))
                            if any(alvo == x or alvo.startswith(x + os.sep) for x in alvos_n):
                                achados.append([e.path, alvo])
                        elif e.is_dir(follow_symlinks=False):
                            pilha.append(e.path)
                    except OSError:
                        continue
    return achados


def cmd_podar(a):
    if not (DESTINO_SET / "ENSAIO.json").exists() or not ler_json(DESTINO_SET / "ENSAIO.json")["ok"]:
        raise SystemExit("RECUSA: conjunto nao instalado ou ensaio falho")
    elos = elos_para_dentro([BASE / n for n in PASTAS])
    if elos:
        raise SystemExit(f"RECUSA: ha elos de fora apontando para dentro das pastas: {elos[:10]}")
    log("podar: nenhum elo de fora aponta para dentro das pastas (C:\\IALD e C:\\t varridos)")
    indice = ler_json(DESTINO_SET / "INDICE.json.xz")
    for p in indice["partes"]:
        f = DESTINO_SET / p["arquivo"]
        if not f.exists() or f.stat().st_size != p["bytes_conteiner"]:
            raise SystemExit(f"RECUSA: parte ausente/alterada: {f}")
    # the citations are read now, from a scan made after the packing (references may appear meanwhile)
    if not CITACOES.exists() or CITACOES.stat().st_mtime < (DESTINO_SET / "INDICE.json.xz").stat().st_mtime:
        raise SystemExit("RECUSA: rode referencias_frias.py de novo (a varredura tem de ser posterior ao indice)")
    citados = citados_existentes()
    if not a.executar:
        n = sum(1 for f in indice["arquivos"] if f["rel"] not in citados)
        log(f"podar (ENSAIO A SECO): apagaria {n} arquivos; ficam {len(citados)} citados")
        return 0
    livre0 = shutil.disk_usage("C:\\").free
    rec_path = RECIBOS / time.strftime("%Y%m%d_%H%M%S_acom_frio_PODA.jsonl")
    rec_path.parent.mkdir(parents=True, exist_ok=True)
    apagados = mantidos = mudaram = 0
    b_apagados = 0
    with open(rec_path, "w", encoding="utf-8") as rec:
        rec.write(json.dumps({"evento": "inicio", "indice_sha256": sha256_arquivo(DESTINO_SET / "INDICE.json.xz"),
                              "citacoes": str(CITACOES), "citacoes_sha256": sha256_arquivo(CITACOES),
                              "citados_no_lugar": len(citados), "livre_C_gb": round(livre0 / 2**30, 1)},
                             ensure_ascii=False) + "\n")
        for f in indice["arquivos"]:
            p = BASE / f["rel"]
            if f["rel"] in citados:
                mantidos += 1
                continue
            try:
                st = p.stat()
            except FileNotFoundError:
                rec.write(json.dumps({"evento": "ja_ausente", "rel": f["rel"]}, ensure_ascii=False) + "\n")
                continue
            if st.st_size != f["tam"] or st.st_mtime_ns != f["mtime_ns"]:
                mudaram += 1
                rec.write(json.dumps({"evento": "mudou_fica", "rel": f["rel"]}, ensure_ascii=False) + "\n")
                continue
            try:
                try:
                    os.remove(p)
                except PermissionError:
                    os.chmod(p, 0o666)
                    os.remove(p)
            except OSError as ex:                       # in use by another process: it stays, recorded
                mudaram += 1
                rec.write(json.dumps({"evento": "nao_apagou_fica", "rel": f["rel"], "erro": str(ex)},
                                     ensure_ascii=False) + "\n")
                continue
            apagados += 1
            b_apagados += f["tam"]
        # empty folders, bottom-up, only inside the three folders
        for nome in indice["pastas"]:
            raiz = BASE / nome
            for dp, _dn, _fn in sorted(os.walk(raiz), key=lambda t: -len(t[0])):
                if Path(dp) == raiz:
                    continue
                try:
                    os.rmdir(dp)
                except OSError:
                    pass
        livre1 = shutil.disk_usage("C:\\").free
        rec.write(json.dumps({"evento": "fim", "apagados": apagados, "gb_apagados": round(b_apagados / 2**30, 2),
                              "citados_mantidos": mantidos, "mudaram_e_ficaram": mudaram,
                              "livre_C_gb": round(livre1 / 2**30, 1)}, ensure_ascii=False) + "\n")
    log(f"podar: {apagados} apagados ({b_apagados / 2**30:.1f} GB), {mantidos} citados mantidos, {mudaram} mudaram e "
        f"ficaram; C: livre {livre0 / 2**30:.0f} -> {livre1 / 2**30:.0f} GB; recibo {rec_path}")
    cmd_leia(a)
    return 0


def cmd_leia(a):
    """The door: LEIA_ACOM.md/json in the set and in each packed folder; every hash read from the artifact."""
    indice = ler_json(DESTINO_SET / "INDICE.json.xz")
    ensaio = ler_json(DESTINO_SET / "ENSAIO.json")
    sha_indice = sha256_arquivo(DESTINO_SET / "INDICE.json.xz")
    sha_p0 = sha256_arquivo(DESTINO_SET / "parte_000.acom")
    sha_rest = sha256_arquivo(DESTINO_SET / "restaurar_acom_frio.py")
    cmd = (f'python "{DESTINO_SET / "restaurar_acom_frio.py"}" "{DESTINO_SET}" <destino> --pasta <nome da pasta>')
    tot_b = sum(f["tam"] for f in indice["arquivos"])
    tot_c = sum(p["bytes_conteiner"] for p in indice["partes"]) + (DESTINO_SET / "parte_000.acom").stat().st_size
    n_copias = sum(1 for f in indice["arquivos"] if f.get("copia_de"))
    linhas = [
        "# LEIA_ACOM — conjunto ACOM das pastas frias do work (14/11/2026)", "",
        "Ordem do operador (14/11/2026): «concordo com a regra para não encher de novo. pode prosseguir», "
        "respondendo a «Quer que eu rode o ACOM nas três pastas frias esta noite?». Feito pela sessão "
        "central-de-patentes-be (gerente central do LAR MIGUEL).", "",
        f"- Pastas: {', '.join(indice['pastas'])} (em `{indice['base']}`).",
        f"- {len(indice['arquivos'])} arquivos, {tot_b / 2**30:.2f} GB; {n_copias} cópias de conteúdo repetido "
        f"guardadas uma vez só; contêineres somam {tot_c / 2**30:.2f} GB.",
        "- Formato: ACOM_ARCHIVE v1 do dispositivo ACOM (BR 10 2025 026951-1), `acom_archive.py`, sem cifra.",
        f"- Ensaio de restauração completo antes de apagar: {'OK' if ensaio['ok'] else 'FALHOU'} "
        f"({ensaio['arquivos_restaurados']} arquivos; {ensaio['amostra_byte_a_byte']} comparados byte a byte).",
        f"- Ficaram nas pastas, no lugar, os arquivos citados pela regra de `{CITACOES}` "
        f"(sha256 {sha256_arquivo(CITACOES)}): apontados por memória, rotas, scripts ou bancada, e os publicados "
        f"no repositório público central-publica-work. Inventários (listas de tudo o que se viu) não contam.",
        "", "## Restaurar", "", "```", cmd, "```", "",
        "Sem `--pasta`, restaura as três. O `acom_pack.py unpack` também lê cada parte, mas sem recriar as "
        "cópias nem as datas originais.", "",
        "## Arquivos do conjunto (sha256 lido do arquivo)", "",
        f"- `INDICE.json.xz` — {sha_indice}", f"- `parte_000.acom` (o índice empacotado) — {sha_p0}",
        f"- `restaurar_acom_frio.py` — {sha_rest}"]
    for p in indice["partes"]:
        linhas.append(f"- `{p['arquivo']}` — {p['sha256']} — {p['arquivos']} arquivos, "
                      f"{p['bytes_entrada'] / 2**30:.2f} → {p['bytes_conteiner'] / 2**30:.2f} GB — "
                      f"de `{p['primeiro']}` a `{p['ultimo']}`")
    (DESTINO_SET / "LEIA_ACOM.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    salvar_json(DESTINO_SET / "LEIA_ACOM.json", {
        "conjunto": str(DESTINO_SET), "ordem": indice["ordem"], "pastas": indice["pastas"],
        "arquivos": len(indice["arquivos"]), "bytes": tot_b, "bytes_conteineres": tot_c, "copias": n_copias,
        "indice_sha256": sha_indice, "parte_000_sha256": sha_p0, "restaurar_sha256": sha_rest,
        "ensaio_ok": ensaio["ok"], "restaurar": cmd,
        "partes": [{k: p[k] for k in ("arquivo", "sha256", "arquivos", "bytes_entrada", "bytes_conteiner")}
                   for p in indice["partes"]]})
    todos_citados = citados_existentes()
    so_publicados = citados_publicados()
    sha_cit = sha256_arquivo(CITACOES)
    for nome in indice["pastas"]:
        mine = [f for f in indice["arquivos"] if f["rel"].split("\\", 1)[0] == nome]
        citados = sorted(r for r in todos_citados if r.split("\\", 1)[0] == nome)
        por_ponteiro = [r for r in citados if r not in so_publicados]
        publicados = [r for r in citados if r in so_publicados]
        md = [f"# LEIA_ACOM — {nome}", "",
              f"Esta pasta foi guardada comprimida pelo ACOM em 14/11/2026, por ordem do operador. "
              f"Os {len(mine)} arquivos ({sum(f['tam'] for f in mine) / 2**30:.2f} GB) estão no conjunto "
              f"`{DESTINO_SET}` (ver o LEIA_ACOM.md de lá), com sha256 e data de cada arquivo.", "",
              "Para trazer esta pasta de volta:", "", "```",
              cmd.replace("<nome da pasta>", nome), "```", "",
              f"Ficaram aqui, no lugar, {len(citados)} arquivos, pela regra de `{CITACOES.name}` "
              f"(sha256 {sha_cit}): os que memória, rotas, scripts ou a bancada apontam, e os publicados no "
              f"repositório público central-publica-work (se a origem sumisse, a próxima atualização pública "
              f"os tiraria do GitHub).", "",
              f"Publicados que ficaram: {len(publicados)} (lista completa em LEIA_ACOM.json).", "",
              f"Apontados por memória, rotas, scripts ou bancada: {len(por_ponteiro)}:", ""]
        md += [f"- `{r}`" for r in por_ponteiro] or ["- (nenhum)"]
        alvo = BASE / nome
        alvo.mkdir(exist_ok=True)
        (alvo / "LEIA_ACOM.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        salvar_json(alvo / "LEIA_ACOM.json", {"pasta": nome, "conjunto": str(DESTINO_SET),
                                              "indice_sha256": sha_indice, "arquivos": len(mine),
                                              "bytes": sum(f["tam"] for f in mine),
                                              "citacoes": str(CITACOES), "citacoes_sha256": sha_cit,
                                              "citados_no_lugar": citados, "apontados": por_ponteiro,
                                              "publicados": publicados,
                                              "restaurar": cmd.replace("<nome da pasta>", nome)})
    log("leia: LEIA_ACOM.md/json gravados no conjunto e nas pastas")


def main():
    ap = argparse.ArgumentParser(prog="acom_frio")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("inventario"); p.add_argument("--workers", type=int, default=12)
    p = sub.add_parser("empacotar"); p.add_argument("--workers", type=int, default=12)
    p.add_argument("--so", type=int, nargs="*")
    sub.add_parser("indice")
    p = sub.add_parser("ensaiar"); p.add_argument("--workers", type=int, default=12)
    p.add_argument("--manter", action="store_true")
    sub.add_parser("instalar")
    p = sub.add_parser("podar"); p.add_argument("--executar", action="store_true")
    sub.add_parser("leia")
    p = sub.add_parser("tudo"); p.add_argument("--workers", type=int, default=12)
    p = sub.add_parser("continuar"); p.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    if a.cmd in ("tudo", "continuar"):                    # [inventory ->] pack -> index -> restore test; stops there
        a.so = None
        a.manter = False
        if a.cmd == "tudo":
            cmd_inventario(a)
        if cmd_empacotar(a):
            log("PARADO: houve parte com falha; nada foi apagado")
            return 1
        cmd_indice(a)
        return cmd_ensaiar(a)
    return {"inventario": cmd_inventario, "empacotar": cmd_empacotar, "indice": cmd_indice,
            "ensaiar": cmd_ensaiar, "instalar": cmd_instalar, "podar": cmd_podar,
            "leia": cmd_leia}[a.cmd](a) or 0


if __name__ == "__main__":
    sys.exit(main())
