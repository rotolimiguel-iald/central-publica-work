# -*- coding: utf-8 -*-
"""Por que 403? Mesma URL com cabeçalhos diferentes (só leitura, 5 pedidos)."""
import time, urllib.error, urllib.request

U = "https://teoriadagravitacaoluminodinamica.com/llms.txt"
variantes = [
    ("sem cabeçalho (UA do urllib)", {}),
    ("UA tgl-site-v3-llms", {"User-Agent": "tgl-site-v3-llms"}),
    ("UA iald-custodia-g1, sem Cache-Control", {"User-Agent": "iald-custodia-g1"}),
    ("UA de navegador", {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"}),
    ("Range 0-65535 (como o leitor R1)", {"User-Agent": "tgl-site-v3-llms", "Range": "bytes=0-65535"}),
]
print(time.strftime("%H:%M:%S"))
for nome, h in variantes:
    try:
        r = urllib.request.urlopen(urllib.request.Request(U, headers=h), timeout=60)
        print("%-42s HTTP %s  %d bytes  server=%s" % (nome, r.status, len(r.read()), r.headers.get("Server")))
    except urllib.error.HTTPError as e:
        corpo = e.read()[:300]
        print("%-42s HTTP %s  server=%s  corpo=%r" % (nome, e.code, e.headers.get("Server"), corpo[:160]))
    except Exception as e:
        print("%-42s ERRO %r" % (nome, e))
    time.sleep(1)
