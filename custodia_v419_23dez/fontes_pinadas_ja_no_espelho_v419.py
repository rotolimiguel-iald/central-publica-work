# -*- coding: utf-8 -*-
r"""Para cada fonte pinada (o mapa que espelho_pares._fontes_pinadas monta), diz se ela é par agora ou se conta como «já no espelho» por
haver um arquivo RASTREADO pelo git do espelho com os mesmos bytes; e, nesse caso, se esse arquivo está no HEAD (v418) ou só no índice
(preparado pelo git add -A do E06). A fonte que é «já no espelho» só por causa do índice era par antes do E06 e deixou de ser depois: é o par
que saiu da contagem do E03 entre as leituras das 14h57 e das 15h00. Só leitura (claude-site-custodia, pedido da gerência c1)."""
import argparse
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
sys.path.insert(0, str(CEN / "tools"))
import custodiar  # noqa: E402
from custodia_g1 import espelho_pares as EP  # noqa: E402

a = argparse.Namespace(raiz=None, versao="v419", data=None, sessao="site da Central", ordem=None, coautor=None, rede=False, ensaio=False,
                       aceitar_molde=False, saida=None, anterior=None, ator="claude-site-custodia", trabalho=None)
ctx = custodiar._ctx(a)
c = ctx.c
P = EP.montar_pares(ctx)
TB = c.TB


def no_head(rel):
    return subprocess.run(["git", "-C", str(TB), "cat-file", "-e", "HEAD:" + rel], capture_output=True).returncode == 0


pares_fonte = [(s, d, t) for s, d, t in P.lista if t in ("FONTE", "FONTE_TUNEL")]
print("pares FONTE/FONTE_TUNEL agora: %d" % len(pares_fonte))
for s, d, t in pares_fonte:
    print("   [%s] %s -> %s" % (t, s, Path(d).relative_to(TB).as_posix()))
print("entradas no mapa das fontes pinadas: %d" % len(P.fontes_mapa))
so_no_indice = []
for e in P.fontes_mapa:
    if not e.get("ja_no_espelho"):
        continue
    cam = e["caminho_no_espelho"]
    if not no_head(cam):
        so_no_indice.append(e)
print("«já no espelho» por arquivo que NÃO está no HEAD (só no índice, preparado pelo E06): %d" % len(so_no_indice))
for e in so_no_indice:
    tipo = "FONTE_TUNEL" if "\\Chatgpt\\" in str(e["caminho_exigido_pelo_um_py"]) else "FONTE"
    print("   tipo que teria como par: %s" % tipo)
    print("     dicionário %s, chave %s" % (e["dicionario"], e["chave"]))
    print("     origem exigida pelo um.py: %s" % e["caminho_exigido_pelo_um_py"])
    print("     no espelho: %s (%s B, sha16 %s)" % (e["caminho_no_espelho"], e.get("bytes"), str(e.get("sha256"))[:16]))
