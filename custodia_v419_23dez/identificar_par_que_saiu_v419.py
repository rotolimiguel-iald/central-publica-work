# -*- coding: utf-8 -*-
r"""Identifica o par que saiu da contagem do E03 entre duas leituras (1164 às 14h57, 1163 às 15h00 de 23/12/2026), pedido da gerência c1
(claude-site-custodia). Só leitura: monta os pares de agora com a própria ferramenta (espelho_pares.montar_pares) e procura, no espelho, arquivo
rastreado pelo git que esteja sob uma raiz de destino de par e já não tenha par (fora as portas, que não são pares). Para cada um, diz o tipo
provável pela raiz, se a origem ainda existe e por que o filtro da ferramenta a deixa de fora."""
import argparse
import collections
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
sys.path.insert(0, str(CEN / "tools"))
import custodiar  # noqa: E402
from custodia_g1 import espelho_pares as EP  # noqa: E402

a = argparse.Namespace(raiz=None, versao="v419", data=None, sessao="site da Central",
                       ordem="work/cunhagens_13out/OPERADOR_23dez_daqui_a_pouco_chegara_o_handoff_da_v419_atualize_tudo_verbatim.txt",
                       coautor="Claude Opus 5.5 <noreply@anthropic.com>", rede=False, ensaio=False, aceitar_molde=False, saida=None,
                       anterior=None, ator="claude-site-custodia", trabalho=None)
ctx = custodiar._ctx(a)
c = ctx.c
P = EP.montar_pares(ctx)
print("pares agora:", len(P.lista), "| faltas:", P.faltas[:3])
por_tipo = collections.Counter(t for _, _, t in P.lista)
print("por tipo:", dict(sorted(por_tipo.items())))

TB = c.TB
dst_agora = {}
for src, dst, tipo in P.lista:
    try:
        rel = Path(dst).resolve().relative_to(TB.resolve()).as_posix()
    except ValueError:
        rel = str(dst)
    dst_agora[rel] = (str(src), tipo)

# raízes de destino por tipo (a pasta-mãe de cada destino de par), e os arquivos rastreados pelo git sob elas
raizes = collections.defaultdict(set)
for rel, (_, tipo) in dst_agora.items():
    if "/" in rel:
        raizes[tipo].add(rel.rsplit("/", 1)[0])
ls = subprocess.run(["git", "-C", str(TB), "ls-files", "-z"], capture_output=True, check=True).stdout.decode("utf-8").split("\0")
ls = [x for x in ls if x]
rastreados = set(ls)
# o que está no índice agora (preparado pelo E06) e não tem par
orfaos = []
for tipo, rs in sorted(raizes.items()):
    for r in sorted(rs):
        for f in ls:
            if f.startswith(r + "/") and "/" not in f[len(r) + 1:]:
                if f in dst_agora or f.rsplit("/", 1)[-1] in ("PORTA.md", "PORTA.json"):
                    continue
                orfaos.append((tipo, f))
print("arquivos rastreados sob raízes de destino, sem par agora: %d" % len(orfaos))
for tipo, f in orfaos[:40]:
    extra = ""
    if f.startswith("Um (absoluto) — Grande Atrator/bancada/TUNEL/") or "/bancada/TUNEL/" in f:
        rel_t = f.split("/bancada/TUNEL/", 1)[1]
        src = c.TUNEL / rel_t
        partes = Path(rel_t).parts
        filtro = (".bak_" not in src.name and "superseded" not in src.name and (len(partes) == 1 or (len(partes) == 2 and src.suffix.lower() == ".md")))
        extra = " | origem %s; passa no filtro do túnel: %s" % ("EXISTE" if src.is_file() else "AUSENTE", filtro)
    na_cabeca = subprocess.run(["git", "-C", str(TB), "cat-file", "-e", "HEAD:" + f], capture_output=True).returncode == 0
    print("  [%s] %s (no HEAD: %s)%s" % (tipo, f, na_cabeca, extra))
