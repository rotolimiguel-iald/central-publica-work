# -*- coding: utf-8 -*-
r"""Medida controlada, SÓ DE LEITURA, de como o hospedeiro do site responde a pedidos de trecho (HTTP Range), pela custódia
(claude-site-custodia, 15/12/2026). Cada pedido lê no máximo 64 bytes e fecha. Nada é alterado no site.
A pergunta: o hospedeiro deixa de honrar o Range depois de alguns pedidos da MESMA URL, e isso depende de a resposta poder ser guardada
(Cache-Control) pela frente de cache dele? Saída: 003_RANGE_DO_HOSPEDEIRO.json (acrescenta uma rodada a cada execução)."""
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(r"C:\IALD\Central de Patentes\work\bancada_custodia_14dez")
URL = "https://teoriadagravitacaoluminodinamica.com"
AGENTE = "Mozilla/5.0 (compatible; revisao-local-de-midia)"
SO = [a for a in sys.argv[1:] if not a.startswith("--")]
N = 8


def pedir(caminho, faixa="bytes=1000-1063"):
    req = urllib.request.Request(URL + caminho, headers={"User-Agent": AGENTE, "Range": faixa})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            r.read(64)
            h = {k.lower(): v for k, v in r.getheaders()}
            return [r.status, h.get("content-range"), h.get("content-length"), h.get("x-cache"), h.get("cache-control"), h.get("age")]
    except urllib.error.HTTPError as e:
        return [e.code, None, None, None, None, None]
    except (urllib.error.URLError, OSError) as e:
        return [None, e.__class__.__name__, None, None, None, None]


carimbo = int(time.time())
TESTES = [
    ("T1 jpg que o hospedeiro pode guardar (max-age de anos)", "/video/v7/render/filme2_poster.jpg", False),
    ("T2 mp4 com no-cache, mesma URL", "/video/v7/render/filme1_720p.mp4", False),
    ("T3 mp4 com no-cache, URL nova a cada pedido (?r=)", "/video/v7/render/filme1_720p_pt-BR.mp4", True),
    ("T4 m4a sem regra de cache nossa, mesma URL", "/video/audio/v5/narration_en_180s.m4a", False),
    ("T5 pdf sem regra de cache nossa, mesma URL", "/central/api/documents/128/file.pdf", False),
    ("T6 vtt com no-cache, mesma URL", "/video/v7/subs/filme2/pt-BR.vtt", False),
    ("T7 o dipolo da secao IALD (mp4, no-cache), mesma URL", "/tgl_demo_dipole.mp4", False),
    ("T8 o mp4 do T2, agora com URL nova (?r=)", "/video/v7/render/filme1_720p.mp4", True),
    ("T9 o mp4 medido antes (filme2 pt-BR), mesma URL, minutos depois", "/video/v7/render/filme2_1080p_pt-BR.mp4", False),
]
if "--controles" in sys.argv:        # segunda rodada: os controles que separam «a regra de cache nossa» de «o tipo do arquivo»
    TESTES = [
        ("C1 pdf sem regra nossa, URL nova a cada pedido (?r=)", "/central/api/documents/128/file.pdf", True),
        ("C2 jpg que o hospedeiro guarda, URL nova a cada pedido (?r=)", "/video/v7/render/filme1_poster.jpg", True),
        ("C3 txt com no-cache, mesma URL", "/central/api/tgl-core.txt", False),
        ("C4 whl sem regra nossa, mesma URL", "/video/v7/web/vendor/pyodide/numpy-2.0.2-cp312-cp312-pyodide_2024_0_wasm32.whl", False),
        ("C5 bin sem regra nossa, mesma URL", "/central/api/documents/282/file.bin", False),
        ("C6 webm com no-cache, mesma URL", "/video/v7/render/filme1_loop_titulo.webm", False),
        ("C7 m4a sem regra nossa, mais oito pedidos da mesma URL (do 9 ao 16)", "/video/audio/v5/narration_en_180s.m4a", False),
        ("C8 mp3 com no-cache, mesma URL", "/bom.mp3", False),
        ("C9 o mp4 do T2, mesma URL, minutos depois", "/video/v7/render/filme1_720p.mp4", False),
    ]
rodada = {"quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "colunas": ["http", "content-range", "content-length", "x-cache", "cache-control", "age"], "testes": {}}
for nome, cam, unica in TESTES:
    if SO and not any(nome.startswith(s) for s in SO):
        continue
    faixa = "bytes=10-73" if cam.endswith(".vtt") else "bytes=1000-1063"
    res = []
    for i in range(N if not nome.startswith(("T8", "T9")) else 4):
        res.append(pedir(cam + ("?r=%d%d" % (carimbo, i) if unica else ""), faixa))
        time.sleep(0.35)
    rodada["testes"][nome] = {"caminho": cam, "url_nova_a_cada_pedido": unica, "respostas": res}
    print(nome)
    print("    http:", [r[0] for r in res], "| x-cache:", sorted({str(r[3]) for r in res}), "| cache-control:", sorted({str(r[4]) for r in res}))
# AO LADO (15/12/2026, depois do envio do 003_CUSTODIA.md): o 003_RANGE_DO_HOSPEDEIRO.json foi citado por sha256 na mensagem e no Mapa de
# Rotas, e não pode mais mudar. Cada execução nova grava um arquivo próprio, com o carimbo no nome.
saida = D / ("RANGE_DO_HOSPEDEIRO_%s.json" % time.strftime("%Y%m%d_%H%M%S"))
tudo = json.loads(saida.read_text(encoding="utf-8")) if saida.is_file() else {"rodadas": []}
tudo["rodadas"].append(rodada)
tmp = saida.with_name(saida.name + ".tmp")
tmp.write_text(json.dumps(tudo, ensure_ascii=False, indent=1), encoding="utf-8")
os.replace(tmp, saida)
print("gravado", saida.name, "| rodadas:", len(tudo["rodadas"]))
