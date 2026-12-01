# -*- coding: utf-8 -*-
"""Gerencia c1, 22/11/2026: insumos isolados da rodada B do modo completo.
  preparar          manifesto das origens (so' leitura), copia fisica em C:\\t\\um_completo_22nov, conferencia por sha256
  manifesto <nome>  refaz o manifesto das tres origens e compara com o de 'antes' (criterio 7)
Nao segue juncao, nao apaga nada, nao lanca o motor, nao para servico."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
MAN = AQUI / "manifestos"
BASE = "C:\\IALD\\Artigo\\Haja_Luz\\A Ponte e o Um"
ORIGENS = {"nos": BASE + "\\Nós", "cache": BASE + "\\cache", "doador": BASE + "\\tgl_kernel\\.lake\\packages"}
RAIZ = r"C:\t\um_completo_22nov"
DESTINOS = {"cache": RAIZ + r"\cache", "doador": RAIZ + r"\doador\.lake\packages"}
PILAR = "checkpoints/quantum_pillar/"
LONGO = "\\\\?\\"


def ligacao(p):
    return os.path.islink(p) or os.path.isjunction(p)


def listar(raiz):
    arquivos, ligacoes = [], {}
    pilha = [LONGO + raiz]
    n = len(LONGO + raiz) + 1
    while pilha:
        d = pilha.pop()
        with os.scandir(d) as it:
            for e in it:
                rel = e.path[n:].replace("\\", "/")
                if e.is_symlink() or e.is_junction():
                    ligacoes[rel] = os.readlink(e.path)
                elif e.is_dir(follow_symlinks=False):
                    pilha.append(e.path)
                else:
                    arquivos.append((rel, e.path))
    return arquivos, ligacoes


def digest(item):
    rel, p = item
    h = hashlib.sha256()
    n = 0
    try:
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 22), b""):
                h.update(b)
                n += len(b)
    except OSError as e:
        return rel, {"erro": repr(e)}
    return rel, {"bytes": n, "sha256": h.hexdigest()}


def manifesto(raiz):
    t0 = time.time()
    arquivos, ligacoes = listar(raiz)
    with ThreadPoolExecutor(16) as ex:
        itens = dict(ex.map(digest, arquivos))
    return {"raiz": raiz, "arquivos": itens, "ligacoes": ligacoes, "n": len(itens), "bytes": sum(v.get("bytes", 0) for v in itens.values()),
            "erros": sorted(k for k, v in itens.items() if "erro" in v), "segundos": round(time.time() - t0, 1)}


def gravar(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    b = json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=True).encode("utf-8")
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    return hashlib.sha256(b).hexdigest()


def medir(nome):
    M = {}
    for k, raiz in ORIGENS.items():
        M[k] = manifesto(raiz)
        s = gravar(MAN / ("%s_%s.json" % (nome, k)), M[k])
        print("%s %s: %d arquivos, %.2f GiB, %d ligacoes, %d erros, %.0f s, sha16 %s" % (
            nome, k, M[k]["n"], M[k]["bytes"] / 2**30, len(M[k]["ligacoes"]), len(M[k]["erros"]), M[k]["segundos"], s[:16]), flush=True)
    return M


def preparar():
    assert not os.path.exists(RAIZ), "destino ja' existe: nao sobrescrevo"
    M = medir("antes")
    for k in DESTINOS:
        assert not M[k]["erros"], "origem ilegivel: " + k
        assert not M[k]["ligacoes"], "origem com ligacao: %s %s" % (k, list(M[k]["ligacoes"])[:5])
    precisa = sum(M[k]["bytes"] for k in DESTINOS)
    livre = shutil.disk_usage("C:\\").free
    print("copia %.2f GiB; livres %.0f GiB" % (precisa / 2**30, livre / 2**30), flush=True)
    assert livre - precisa > 500 * 2**30, "disco sem folga"
    recibo = {"inicio": time.strftime("%Y-%m-%d %H:%M:%S"), "raiz": RAIZ, "saida_planejada": "apagar esta raiz, por este caminho exato, depois dos recibos da rodada B", "copias": {}}
    for k, dst in DESTINOS.items():
        os.makedirs(dst)
        cmd = ["robocopy", ORIGENS[k], dst, "/E", "/XJ", "/COPY:DAT", "/DCOPY:T", "/MT:16", "/R:1", "/W:2", "/NFL", "/NDL", "/NJH", "/NP"]
        if k == "cache":
            cmd += ["/XD", ORIGENS[k] + r"\checkpoints\quantum_pillar"]
        r = subprocess.run(cmd, capture_output=True)
        assert r.returncode < 8, "robocopy %s rc %d" % (k, r.returncode)
        C = manifesto(dst)
        esperado = {a: v for a, v in M[k]["arquivos"].items() if not (k == "cache" and a.startswith(PILAR))}
        igual = esperado == C["arquivos"]
        fisica = not C["ligacoes"] and os.path.normcase(os.path.realpath(dst)) == os.path.normcase(dst)
        recibo["copias"][k] = {"destino": dst, "n": C["n"], "bytes": C["bytes"], "igual_por_sha256": igual, "fisica_sem_ligacao": fisica,
                               "excluidos": M[k]["n"] - len(esperado), "robocopy_rc": r.returncode,
                               "manifesto_sha256": gravar(MAN / ("copia_%s.json" % k), C)}
        print("copia %s: %d arquivos, igual=%s, fisica=%s, excluidos=%d" % (k, C["n"], igual, fisica, M[k]["n"] - len(esperado)), flush=True)
        assert igual and fisica, "copia divergente: " + k
    assert not os.path.exists(DESTINOS["cache"] + r"\checkpoints\quantum_pillar"), "o pilar entrou na copia"
    recibo["fim"] = time.strftime("%Y-%m-%d %H:%M:%S")
    print("RECIBO", gravar(AQUI / "RECIBO_INSUMOS_B.json", recibo)[:16])
    print("INSUMOS_PRONTOS")


def conferir(nome):
    assert nome != "antes", "o manifesto de antes nao se reescreve"
    M = medir(nome)
    ruim = 0
    for k in ORIGENS:
        a = json.loads((MAN / ("antes_%s.json" % k)).read_text(encoding="utf-8"))
        x, y = a["arquivos"], M[k]["arquivos"]
        dif = sorted(p for p in set(x) | set(y) if x.get(p) != y.get(p))
        igual = not dif and a["ligacoes"] == M[k]["ligacoes"]
        ruim += not igual
        print("criterio 7, %s: %s %s" % (k, "IDENTICO" if igual else "MUDOU", dif[:15]))
    sys.exit(1 if ruim else 0)


if __name__ == "__main__":
    if sys.argv[1:] == ["preparar"]:
        preparar()
    elif len(sys.argv) == 3 and sys.argv[1] == "manifesto":
        conferir(sys.argv[2])
    else:
        sys.exit("uso: preparar | manifesto <nome>")
