# -*- coding: utf-8 -*-
r"""Medida, SÓ DE LEITURA, da pasta dos filmes do Um DEPOIS de subida (claude-site-custodia, 15/12/2026). Não é para rodar antes da subida.
Confere, contra o manifesto de subida gravado pelo integrar_filmes_um.py:
  1. cada arquivo pequeno (< 2 MB): HTTP 200, bytes e sha256 iguais aos locais, tipo e regra de cache;
  2. cada MP4: N pedidos de trecho sucessivos na MESMA URL, sem parâmetro de consulta, do começo a 96% do arquivo: HTTP 206, Content-Range
     certo e os bytes do trecho iguais aos do arquivo local; a sequência atravessa o quinto pedido (onde a regra antiga perdia o 206);
  3. a leitura de volta do MP4 inteiro por sha256 fica com o subir_site.py (verificação pós-subida); aqui só se relê o que ele gravou.
Cada pedido de trecho lê no máximo 64 KiB; se o servidor responder 200 com o arquivo inteiro, lê 64 bytes e fecha.
Uso: python medir_filmes_um_no_ar.py <manifesto de subida .json> [--n 12] [--pausa 0.4]"""
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(r"C:\IALD\Central de Patentes\work\bancada_custodia_14dez")
AGENTE = "Mozilla/5.0 (compatible; revisao-local-de-midia)"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if len(args) != 1:
    sys.exit(__doc__)


def opc(nome, padrao):
    return type(padrao)(sys.argv[sys.argv.index(nome) + 1]) if nome in sys.argv else padrao


N, PAUSA = opc("--n", 12), opc("--pausa", 0.4)
man = json.loads(Path(args[0]).read_bytes())
BASE, URL = Path(man["base"]), man["url_base"]
JANELA = 64 * 1024


def pedir(caminho, faixa=None, ler=None):
    req = urllib.request.Request(URL + caminho, headers={"User-Agent": AGENTE})
    if faixa:
        req.add_header("Range", faixa)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            h = {k.lower(): v for k, v in r.getheaders()}
            corpo = r.read(ler) if ler is not None else r.read()
            return r.status, h, corpo
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in e.headers.items()}, b""
    except (urllib.error.URLError, OSError) as e:
        return None, {"erro": e.__class__.__name__}, b""


R = {"quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "manifesto": str(args[0]), "manifesto_sha256": hashlib.sha256(Path(args[0]).read_bytes()).hexdigest(),
     "n_por_mp4": N, "pequenos": {}, "mp4": {}, "falhas": []}
for a in man["arquivos"]:
    cam = a["caminho"]
    if os.path.basename(cam).startswith(".ht"):
        st, h, _ = pedir(cam, ler=0)
        R["pequenos"][cam] = {"http": st, "esperado": 403}
        if st != 403:
            R["falhas"].append("%s: HTTP %s (esperado 403)" % (cam, st))
        continue
    if a["bytes"] < 2 * 1024 * 1024:
        st, h, corpo = pedir(cam)
        ok = st == 200 and len(corpo) == a["bytes"] and hashlib.sha256(corpo).hexdigest() == a["sha256"]
        R["pequenos"][cam] = {"http": st, "ok": ok, "content-type": h.get("content-type"), "cache-control": h.get("cache-control"), "expires": h.get("expires"), "x-cache": h.get("x-cache")}
        if not ok:
            R["falhas"].append("%s: HTTP %s, bytes ou sha256 diferentes" % (cam, st))
        continue
    local = BASE / cam.replace("/", os.sep)
    tam = a["bytes"]
    fracs = [0.0, 0.8, 0.2, 0.5, 0.96, 0.35, 0.65, 0.1, 0.9] + [((i * 37) % 100) / 100 for i in range(max(0, N - 9))]
    linhas = []
    with open(local, "rb") as f:
        for i, fr in enumerate(fracs[:N]):
            ini = min(int(tam * fr), tam - JANELA)
            fim = ini + JANELA - 1
            st, h, corpo = pedir(cam, "bytes=%d-%d" % (ini, fim), ler=JANELA if True else None)
            f.seek(ini)
            esperado = f.read(JANELA)
            if st == 206:
                ok = h.get("content-range") == "bytes %d-%d/%d" % (ini, fim, tam) and corpo == esperado
            else:
                ok = False
            linhas.append({"pedido": i + 1, "inicio": ini, "http": st, "content-range": h.get("content-range"), "content-length": h.get("content-length"),
                           "bytes_conferem": ok, "cache-control": h.get("cache-control"), "expires": h.get("expires"), "x-cache": h.get("x-cache"), "age": h.get("age"),
                           "content-type": h.get("content-type"), "accept-ranges": h.get("accept-ranges")})
            time.sleep(PAUSA)
    aberto = pedir(cam, "bytes=%d-" % int(tam * 0.8), ler=JANELA)        # o pedido que o navegador faz ao saltar: aberto até o fim
    R["mp4"][cam] = {"bytes": tam, "pedidos": linhas, "todos_206_com_bytes_certos": all(x["bytes_conferem"] for x in linhas),
                     "http_em_ordem": [x["http"] for x in linhas],
                     "aberto_a_80": {"http": aberto[0], "content-range": aberto[1].get("content-range"), "x-cache": aberto[1].get("x-cache")}}
    if not R["mp4"][cam]["todos_206_com_bytes_certos"] or aberto[0] != 206:
        R["falhas"].append("%s: pedidos de trecho %s; aberto a 80%%: %s" % (cam, R["mp4"][cam]["http_em_ordem"], aberto[0]))
    print(cam, "| http:", R["mp4"][cam]["http_em_ordem"], "| aberto a 80%:", aberto[0], "| x-cache:", sorted({str(x["x-cache"]) for x in linhas}),
          "| cache-control:", sorted({str(x["cache-control"]) for x in linhas}))
R["veredito"] = "TRECHOS_ATENDIDOS_EM_TODOS_OS_PEDIDOS" if not R["falhas"] else "HA_FALHAS"
saida = D / ("FILMES_UM_NO_AR_%s.json" % time.strftime("%Y%m%d_%H%M%S"))
tmp = saida.with_name(saida.name + ".tmp")
tmp.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
os.replace(tmp, saida)
print("pequenos: %d conferidos, %d com problema" % (len(R["pequenos"]), sum(1 for v in R["pequenos"].values() if v.get("ok") is False or (v.get("esperado") and v["http"] != v["esperado"]))))
print("VEREDITO:", R["veredito"], "|", saida.name)
for x in R["falhas"]:
    print("  FALHA:", x)
sys.exit(0 if not R["falhas"] else 1)
