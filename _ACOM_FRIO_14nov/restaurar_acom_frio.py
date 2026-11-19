# -*- coding: utf-8 -*-
"""restaurar_acom_frio — restore a cold-folder ACOM set (made by acom_frio.py, 14/11/2026).

The set is a folder with parte_NNN.acom containers (ACOM archive format of the device BR102025026951-1),
INDICE.json.xz (every original file: path, size, mtime, sha256, which part holds it, or which file it is a
copy of) and parte_000.acom (the same index, packed). Each content is stored once; copies are recreated here.

USE
  python restaurar_acom_frio.py <set_folder> <destination> [--pasta NAME] [--prefixo REL] [--workers N]
  e.g. restore only the v388 kernel into a scratch folder:
  python restaurar_acom_frio.py "C:\\IALD\\Central de Patentes\\work\\_ACOM_FRIO_14nov" C:\\t\\v388 --pasta v388_kernel

Every file is checked against its sha256 while it is written; its modification time is put back; empty folders
are recreated. A file already at the destination with the same size and time is left as it is (the files cited
by the memory stayed in place); a different one is refused unless --sobrescrever.

The standard tool also reads each container (python tools\\acom_pack.py unpack parte_NNN.acom <dest>), but it
restores only the stored contents, without the copies and without the original modification times.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import ctypes
import hashlib
import importlib.util
import json
import lzma
import os
import shutil
import sys
import time
from pathlib import Path

DISPOSITIVO_PADRAO = r"C:\IALD\Central de Patentes\patents\BR102025026951-1_ACOM\dispositivo"
INDICE_NOME = "__acom_frio_indice__.json"


def _arquivo_acom(dispositivo=None):
    d = Path(dispositivo or os.environ.get("ACOM_DISPOSITIVO") or DISPOSITIVO_PADRAO)
    if "acom_archive" in sys.modules:
        return sys.modules["acom_archive"]
    if str(d) not in sys.path:
        sys.path.insert(0, str(d))
    spec = importlib.util.spec_from_file_location("acom_archive", str(d / "acom_archive.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["acom_archive"] = mod
    spec.loader.exec_module(mod)
    return mod


def _fundo():
    try:
        k = ctypes.windll.kernel32
        h = k.GetCurrentProcess()
        if not k.SetPriorityClass(h, 0x00100000):
            k.SetPriorityClass(h, 0x00000040)
    except Exception:
        pass


def carregar_indice(conjunto: Path, dispositivo=None):
    p = conjunto / "INDICE.json.xz"
    if p.exists():
        return json.loads(lzma.decompress(p.read_bytes()).decode("utf-8"))
    arch = _arquivo_acom(dispositivo)        # fallback: the index packed as part 000
    with open(conjunto / "parte_000.acom", "rb") as fp:
        header = arch._read_header(fp)
        manifest, _m = arch._load_manifest(fp, header, None)
        e = manifest["entries"][0]
        return json.loads(arch._extract_one(fp, e, None, None).decode("utf-8"))


_PASTAS_CONFERIDAS = set()     # per process: destination folders already checked for links


def _alvo(dest: Path, rel: str) -> Path:
    """Target of `rel` under `dest`, checked lexically and against links.

    Not Path.resolve(): on Windows, realpath of a path whose folder another worker is creating at that moment can
    come back with the \\\\?\\ prefix (the error code changes between its two lookups), and the target then looks as
    if it escaped the destination (ensaio of 14/11/2026, fecho_objetivo_o25; 13,269 of 23,082 folders are written
    by more than one part). The lexical check cannot race; the link check keeps what resolve() was guarding."""
    if (not rel or os.path.isabs(rel) or os.path.splitdrive(rel)[0] or rel.startswith(("\\", "/"))
            or ".." in Path(rel).parts):
        raise ValueError(f"caminho invalido no indice: {rel}")
    d = os.path.abspath(dest)
    t = os.path.abspath(os.path.join(d, rel))
    dn = os.path.normcase(d)
    if not os.path.normcase(t).startswith(dn + os.sep):
        raise ValueError(f"caminho escapa do destino: {rel}")
    pendentes = []
    p = os.path.dirname(t)
    while os.path.normcase(p) != dn and p not in _PASTAS_CONFERIDAS:
        pendentes.append(p)
        p = os.path.dirname(p)
    for q in pendentes:                      # a folder that does not exist yet is neither (we create it, real)
        if os.path.islink(q) or os.path.isjunction(q):
            raise ValueError(f"elo no caminho de destino: {q}")
    _PASTAS_CONFERIDAS.update(q for q in pendentes if os.path.isdir(q))
    if os.path.islink(t) or os.path.isjunction(t):
        raise ValueError(f"o proprio alvo e um elo: {t}")
    return Path(t)


def _ja_presente(t: Path, f: dict) -> bool:
    try:
        st = t.stat()
    except FileNotFoundError:
        return False
    return st.st_size == f["tam"] and st.st_mtime_ns == f["mtime_ns"]


def _copiar_com_hash(src: Path, dst: Path):
    h = hashlib.sha256()
    with open(src, "rb") as fs, open(dst, "wb") as fd:
        for b in iter(lambda: fs.read(8 << 20), b""):
            h.update(b)
            fd.write(b)
    return h.hexdigest()


def _extrair_stream_xz(fp, off, length, dst: Path):
    fp.seek(off)
    d = lzma.LZMADecompressor()
    h = hashlib.sha256()
    resto = length
    with open(dst, "wb") as out:
        while resto > 0:
            bloco = fp.read(min(8 << 20, resto))
            if not bloco:
                raise ValueError("record truncado")
            resto -= len(bloco)
            o = d.decompress(bloco)
            h.update(o)
            out.write(o)
            while not d.needs_input and not d.eof:
                o = d.decompress(b"")
                h.update(o)
                out.write(o)
    if not d.eof:
        raise ValueError("stream xz incompleto")
    return h.hexdigest()


def _restaurar_parte(args):
    conjunto, arquivo_parte, trabalhos, dest, sobrescrever, fundo, dispositivo = args
    if fundo:
        _fundo()
    arch = _arquivo_acom(dispositivo)
    dest = Path(dest)
    n_arq = n_bytes = 0
    sha_div, presentes = [], 0
    with open(Path(conjunto) / arquivo_parte, "rb") as fp:
        header = arch._read_header(fp)
        manifest, _m = arch._load_manifest(fp, header, None)
        por_caminho = {e["path"]: e for e in manifest["entries"]}
        for canon_rel, alvos in trabalhos:          # alvos: index records to write with this content
            e = por_caminho[canon_rel.replace("\\", "/")]
            primeiro = None
            for f in alvos:
                t = _alvo(dest, f["rel"])
                if t.exists():
                    if _ja_presente(t, f):
                        presentes += 1
                        if primeiro is None:
                            primeiro = t
                        continue
                    if not sobrescrever:
                        raise FileExistsError(f"ja existe e difere: {t}")
                t.parent.mkdir(parents=True, exist_ok=True)
                if primeiro is None:
                    if e["method"] == arch.M_XZ and e.get("size") is None:
                        h = _extrair_stream_xz(fp, e["off"], e["len"], t)
                    else:
                        data = arch._extract_one(fp, e, None, None)   # raises if the sha256 differs
                        with open(t, "wb") as w:
                            w.write(data)
                        h = e["sha256"]
                    primeiro = t
                else:
                    h = _copiar_com_hash(primeiro, t)
                if h != f["sha256"] or h != e["sha256"]:
                    sha_div.append(f["rel"])
                os.utime(t, ns=(f["mtime_ns"], f["mtime_ns"]))
                n_arq += 1
                n_bytes += f["tam"]
    return n_arq, n_bytes, sha_div, presentes


def restaurar(conjunto, destino, *, pasta=None, prefixo=None, workers=8, sobrescrever=False, fundo=True,
              dispositivo=None, log=print):
    conjunto, destino = Path(conjunto), Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    indice = carregar_indice(conjunto, dispositivo)
    arch = _arquivo_acom(dispositivo)
    try:
        cod = hashlib.sha256(Path(arch.__file__).read_bytes()).hexdigest()
        if indice.get("codigo", {}).get("acom_archive.py") not in (None, cod):
            log(f"[aviso] acom_archive.py difere do usado no empacotamento ({cod[:16]})")
    except Exception:
        pass

    def escolhido(rel):
        r = rel.replace("/", "\\")
        if pasta and not (r == pasta or r.startswith(pasta + "\\")):
            return False
        if prefixo and not r.startswith(prefixo.replace("/", "\\")):
            return False
        return True

    por_rel = {f["rel"]: f for f in indice["arquivos"]}
    alvos_de = {}                                   # canonical rel -> index records to write
    for f in indice["arquivos"]:
        if not escolhido(f["rel"]):
            continue
        canon = f.get("copia_de") or f["rel"]
        alvos_de.setdefault(canon, []).append(f)
    por_parte = {}
    for canon, alvos in alvos_de.items():
        n = por_rel[canon]["parte"]
        # the canonical first, if it is wanted, so copies are made from it
        alvos.sort(key=lambda x: 0 if x["rel"] == canon else 1)
        por_parte.setdefault(n, []).append((canon, alvos))
    arquivo_de = {p["n"]: p["arquivo"] for p in indice["partes"]}
    tot_arq = tot_bytes = tot_pres = 0
    sha_div = []
    tarefas = [(str(conjunto), arquivo_de[n], trab, str(destino), sobrescrever, fundo, dispositivo)
               for n, trab in sorted(por_parte.items())]
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        for i, (a, b, s, pres) in enumerate(ex.map(_restaurar_parte, tarefas), 1):
            tot_arq += a
            tot_bytes += b
            tot_pres += pres
            sha_div += s
            if i % 5 == 0 or i == len(tarefas):
                log(f"  restaurar: {i}/{len(tarefas)} partes, {tot_arq} arquivos, {tot_bytes / 2**30:.1f} GB")
    vazias = 0
    for v in indice.get("pastas_vazias", []):
        if escolhido(v):
            _alvo(destino, v).mkdir(parents=True, exist_ok=True)
            vazias += 1
    return {"arquivos": tot_arq + tot_pres, "escritos": tot_arq, "ja_presentes": tot_pres,
            "bytes": tot_bytes, "pastas_vazias": vazias, "sha_divergentes": sha_div}


def main():
    ap = argparse.ArgumentParser(prog="restaurar_acom_frio")
    ap.add_argument("conjunto")
    ap.add_argument("destino")
    ap.add_argument("--pasta")
    ap.add_argument("--prefixo")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--sobrescrever", action="store_true")
    ap.add_argument("--prioridade-normal", action="store_true")
    ap.add_argument("--dispositivo")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    t0 = time.time()
    r = restaurar(a.conjunto, a.destino, pasta=a.pasta, prefixo=a.prefixo, workers=a.workers,
                  sobrescrever=a.sobrescrever, fundo=not a.prioridade_normal, dispositivo=a.dispositivo)
    print(json.dumps(r, ensure_ascii=False)[:2000])
    print(f"{time.time() - t0:.0f}s; {'TODOS OS SHA-256 CONFERIDOS' if not r['sha_divergentes'] else 'HA DIVERGENCIAS'}")
    return 0 if not r["sha_divergentes"] else 1


if __name__ == "__main__":
    sys.exit(main())
