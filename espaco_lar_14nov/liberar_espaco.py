# -*- coding: utf-8 -*-
"""Free space on C: (14/11/2026), stage by stage, with checks and receipts.

Gerente central do LAR, por pedido do operador de 14/11/2026 («veja o que podemos fazer para
liberar espaço imediatamente»). Nothing runs without --executar; without it, prints the plan.

Stages:
  modelos  Deletes from C: the old model files whose copy on D: has the SAME sha256
           (verified beforehand in conferencia_modelos_C_D.json). Before each delete it
           re-checks size and mtime on C: and size on D:. The D: copy is never touched; the
           mirror later moves it to D:\\_ARQUIVO_MORTO, where nothing is ever deleted.
  t        Deletes the Lean sandboxes C:\\t\\k392..k403c and k405c..k409c. k404c STAYS: its
           final\\.lake\\packages is the target of the junctions of k405c..k411c (finding of the
           c1, 14/11). Before deleting: copies the files that the c1 manifest says are cited by
           the memories, removes only the links (junctions/symlinks), and checks after each
           folder that the mathlib of k404c is intact (same file count and bytes).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CONF = AQUI / "conferencia_modelos_C_D.json"
RECIBOS = AQUI / "recibos"
PRESERVADOS = AQUI / "preservados_C_t"
MANIFESTO_C1 = Path(r"C:\IALD\Central de Patentes\work\espaco_c_t_14nov\REFERENCIAS_AOS_SANDBOXES_k392_k409c.json")
K404_PACKAGES = Path(r"C:\t\k404c\final\.lake\packages")

MODELOS_RAIZES = (
    "c:\\iald\\models\\",
    "c:\\iald\\tgl_iald_native_qwen5090\\05_lora_adapters\\iald_native_qwen3-14b_r16-merged\\",
    "c:\\iald\\tgl_iald_native_qwen5090\\05_lora_adapters\\iald_native_qwen3-32b_r16-merged\\",
    "c:\\iald\\tgl_iald_native_qwen5090\\05_lora_adapters\\iald_native_qwen3.6-35b-a3b_r16-merged\\",
    "c:\\iald\\tgl_iald_native_qwen5090\\05_lora_adapters\\iald_native_v3_qwen3.6-35b-a3b_r32-merged\\",
)
MODELOS_NUNCA = {  # live or registered in models_registry.json
    "c:\\iald\\models\\iald-native-v4-qwen3.6-35b-a3b-q4_k_m.gguf",
    "c:\\iald\\models\\iald-native-v3-qwen3.6-35b-a3b-q4_k_m.gguf",
    "c:\\iald\\models\\iald-native-v2-qwen3.6-35b-a3b-q4_k_m.gguf",
    "c:\\iald\\models\\mmproj-qwen3.6-35b-a3b-f16.gguf",
    "c:\\iald\\models\\iald-qlora-adapter.gguf",
}
MODELOS_PASTAS = [
    r"C:\IALD\models\backup", r"C:\IALD\models\iald-qlora-merged", r"C:\IALD\models\iald-qlora-merged-v2",
    r"C:\IALD\models\iald-qlora-merged-v4", r"C:\IALD\models\iald-v5-qlora-merged", r"C:\IALD\models\Qwen3-32B",
    r"C:\IALD\models\Qwen3-32B-GGUF", r"C:\IALD\models\Qwen3.5-122B",
    r"C:\IALD\TGL_IALD_NATIVE_QWEN5090\05_lora_adapters\iald_native_Qwen3-14B_r16-merged",
    r"C:\IALD\TGL_IALD_NATIVE_QWEN5090\05_lora_adapters\iald_native_Qwen3-32B_r16-merged",
    r"C:\IALD\TGL_IALD_NATIVE_QWEN5090\05_lora_adapters\iald_native_Qwen3.6-35B-A3B_r16-merged",
    r"C:\IALD\TGL_IALD_NATIVE_QWEN5090\05_lora_adapters\iald_native_v3_Qwen3.6-35B-A3B_r32-merged",
]
T_ALVOS = ["k392", "k393", "k394", "k394d", "k395", "k395c", "k396", "k396c", "k397c", "k398", "k398b", "k398c",
           "k399", "k399c", "k400c", "k401", "k401c", "k402", "k402c", "k402x", "k403c",
           "k405c", "k406c", "k407c", "k408c", "k409c"]
T_NUNCA = {"k404c", "k410c", "k411c"}


def livre_gb() -> float:
    return round(shutil.disk_usage("C:\\").free / 1024**3, 1)


def agora() -> str:
    return time.strftime("%Y-%m-%d %H:%M:%S")


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fp:
        for b in iter(lambda: fp.read(8 << 20), b""):
            h.update(b)
    return h.hexdigest()


def e_elo(entry: os.DirEntry) -> bool:
    return entry.is_symlink() or entry.is_junction()


def medir_sem_elos(raiz: Path) -> tuple[int, int]:
    """(files, bytes) under raiz, never following links."""
    n = b = 0
    pilha = [raiz]
    while pilha:
        d = pilha.pop()
        with os.scandir(d) as it:
            for e in it:
                if e_elo(e):
                    continue
                if e.is_dir(follow_symlinks=False):
                    pilha.append(Path(e.path))
                else:
                    n += 1
                    b += e.stat(follow_symlinks=False).st_size
    return n, b


def tamanho_sem_elos(raiz: Path) -> int:
    return medir_sem_elos(raiz)[1] if raiz.exists() else 0


class Recibo:
    def __init__(self, etapa: str, executar: bool):
        RECIBOS.mkdir(exist_ok=True)
        tag = "EXECUCAO" if executar else "PLANO"
        self.path = RECIBOS / f"{time.strftime('%Y%m%d_%H%M%S')}_{etapa}_{tag}.jsonl"
        self.fp = open(self.path, "a", encoding="utf-8")

    def __call__(self, **kw):
        kw["hora"] = agora()
        self.fp.write(json.dumps(kw, ensure_ascii=False) + "\n")
        self.fp.flush()

    def close(self):
        self.fp.close()


def etapa_modelos(executar: bool) -> int:
    conf = json.load(open(CONF, encoding="utf-8"))
    rec = Recibo("modelos", executar)
    rec(evento="inicio", livre_gb=livre_gb(), conferencia=str(CONF), conferencia_sha256=sha256(CONF))
    apagar, recusados = [], []
    for r in conf["registros"]:
        c = r["c"]
        cl = c.lower()
        if not r.get("igual"):
            recusados.append((c, "sem copia identica no D:"))
            continue
        if cl in MODELOS_NUNCA or not cl.startswith(MODELOS_ROOTS_LOWER):
            recusados.append((c, "fora do escopo"))
            continue
        apagar.append(r)
    total = sum(r["bytes"] for r in apagar)
    print(f"modelos: {len(apagar)} arquivos, {total / 1024**3:.1f} GB com copia identica no D:; recusados: {len(recusados)}")
    for c, m in recusados:
        print("  RECUSADO:", c, "-", m)
        rec(evento="recusado", c=c, motivo=m)
    if not executar:
        for r in apagar:
            print(f"  {r['bytes'] / 1024**3:7.2f} GB  {r['c']}")
        rec(evento="fim_plano", arquivos=len(apagar), gb=round(total / 1024**3, 2))
        rec.close()
        return 0
    feitos = falhas = 0
    for r in apagar:
        c, d = Path(r["c"]), Path(r["d"])
        try:
            sc, sd = c.stat(), d.stat()
            mt = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(sc.st_mtime))
            if sc.st_size != r["bytes"] or sd.st_size != r["bytes"] or mt != r["mtime_c"]:
                raise RuntimeError("mudou desde a conferencia (tamanho ou data)")
            os.chmod(c, stat.S_IWRITE)
            os.remove(c)
            feitos += 1
            rec(evento="apagado", c=str(c), d=str(d), bytes=r["bytes"], sha256=r["sha_c"], sha256_d=r["sha_d"])
        except Exception as ex:  # fail-closed: the file stays
            falhas += 1
            rec(evento="falha", c=str(c), erro=f"{type(ex).__name__}: {ex}")
            print("  FALHA:", c, ex)
    for pasta in MODELOS_PASTAS:  # remove only folders left empty
        p = Path(pasta)
        if not p.exists():
            continue
        for raiz, dirs, files in os.walk(p, topdown=False):
            if not dirs and not files:
                try:
                    os.rmdir(raiz)
                except OSError:
                    pass
            elif not os.listdir(raiz):
                try:
                    os.rmdir(raiz)
                except OSError:
                    pass
        rec(evento="pasta", pasta=pasta, existe_ainda=p.exists(),
            sobrou_gb=round(tamanho_sem_elos(p) / 1024**3, 2) if p.exists() else 0)
    rec(evento="fim", apagados=feitos, falhas=falhas, livre_gb=livre_gb())
    rec.close()
    print(f"modelos: {feitos} apagados, {falhas} falhas; C: livre agora {livre_gb()} GB; recibo {rec.path}")
    return 0 if falhas == 0 else 2


MODELOS_ROOTS_LOWER = MODELOS_RAIZES


def preservar_citados(rec: Recibo) -> int:
    man = json.load(open(MANIFESTO_C1, encoding="utf-8"))
    falhas = 0
    for it in man["itens"]:
        if it.get("tipo") != "arquivo":
            continue
        src = Path(it["caminho"])
        if not src.exists():
            rec(evento="citado_ausente", caminho=str(src))
            continue
        rel = Path(*src.parts[1:])  # drop the drive: t\kNNN\...
        dst = PRESERVADOS / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        h = sha256(dst)
        ok = h == it.get("sha256")
        falhas += 0 if ok else 1
        rec(evento="preservado", origem=str(src), destino=str(dst), sha256=h, confere_manifesto=ok, citado_por=it.get("citado_por"))
    return falhas


def apagar_arvore(raiz: Path, rec: Recibo) -> None:
    # 1) links first: remove the link itself, never what it points to
    pilha = [raiz]
    while pilha:
        d = pilha.pop()
        with os.scandir(d) as it:
            for e in it:
                if e_elo(e):
                    alvo = os.readlink(e.path) if e.is_symlink() else "(juncao)"
                    if e.is_junction() or e.is_dir(follow_symlinks=False):
                        os.rmdir(e.path)
                    else:
                        os.unlink(e.path)
                    rec(evento="elo_removido", elo=e.path, alvo=alvo)
                elif e.is_dir(follow_symlinks=False):
                    pilha.append(Path(e.path))

    # 2) the tree itself (Python >= 3.8 does not descend into junctions on Windows)
    def _onexc(func, path, exc):
        os.chmod(path, stat.S_IWRITE)
        func(path)

    shutil.rmtree(raiz, onexc=_onexc)


def etapa_t(executar: bool) -> int:
    rec = Recibo("t", executar)
    base = medir_sem_elos(K404_PACKAGES)
    mathlib = (K404_PACKAGES / "mathlib").is_dir()
    rec(evento="inicio", livre_gb=livre_gb(), k404c_packages_arquivos=base[0], k404c_packages_bytes=base[1], mathlib=mathlib)
    if not mathlib:
        print("RECUSA: C:\\t\\k404c\\final\\.lake\\packages\\mathlib nao existe; nada sera apagado.")
        rec(evento="recusa", motivo="mathlib do k404c ausente")
        rec.close()
        return 3
    alvos = []
    for nome in T_ALVOS:
        if nome in T_NUNCA:
            raise SystemExit("guarda: " + nome)
        p = Path("C:\\t") / nome
        if p.exists():
            alvos.append((p, tamanho_sem_elos(p)))
    total = sum(b for _p, b in alvos)
    print(f"t: {len(alvos)} sandboxes, {total / 1024**3:.1f} GB (sem contar o que as juncoes apontam); "
          f"k404c packages: {base[0]} arquivos, {base[1] / 1024**3:.2f} GB")
    if not executar:
        for p, b in alvos:
            print(f"  {b / 1024**3:6.1f} GB  {p}")
        rec(evento="fim_plano", sandboxes=len(alvos), gb=round(total / 1024**3, 1))
        rec.close()
        return 0
    falhas_pres = preservar_citados(rec)
    if falhas_pres:
        print("RECUSA: copia dos arquivos citados nao confere com o manifesto da c1; nada sera apagado.")
        rec(evento="recusa", motivo="preservacao nao confere", falhas=falhas_pres)
        rec.close()
        return 4
    feitos = 0
    for p, b in alvos:
        try:
            apagar_arvore(p, rec)
        except Exception as ex:
            rec(evento="falha", pasta=str(p), erro=f"{type(ex).__name__}: {ex}")
            print("  FALHA:", p, ex)
        agora_k404 = medir_sem_elos(K404_PACKAGES)
        if agora_k404 != base:
            rec(evento="PARADA", motivo="k404c mudou", antes=base, depois=agora_k404)
            print("PARADA: o k404c mudou depois de", p, "- antes", base, "depois", agora_k404)
            rec.close()
            return 5
        feitos += 0 if p.exists() else 1
        rec(evento="apagado" if not p.exists() else "sobrou", pasta=str(p), bytes=b, k404c_intacto=True)
    rec(evento="fim", apagados=feitos, livre_gb=livre_gb())
    rec.close()
    print(f"t: {feitos} de {len(alvos)} apagados; k404c intacto; C: livre agora {livre_gb()} GB; recibo {rec.path}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("etapa", choices=["modelos", "t"])
    ap.add_argument("--executar", action="store_true")
    a = ap.parse_args()
    if sys.version_info < (3, 12):
        raise SystemExit("precisa de Python 3.12+ (DirEntry.is_junction)")
    return etapa_modelos(a.executar) if a.etapa == "modelos" else etapa_t(a.executar)


if __name__ == "__main__":
    raise SystemExit(main())
