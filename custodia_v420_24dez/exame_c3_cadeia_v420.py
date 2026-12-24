# -*- coding: utf-8 -*-
"""Exame da guarda de +-50% do C3 (v420): o que entrou na cadeia de selo copiada, por pasta, contra o handoff, e o que ficou fora da cópia.

Só lê. Saída: exame_c3_cadeia_v420.json (na mesma pasta) e um resumo no stdout.
"""
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v420_24dez"
CAD = CEN / "work" / "cadeia_de_selo" / "v420"
CAND = W / "C3_CADEIA_FORA_DA_FAIXA_v420_candidato.json"
HANDOFF = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v420_CUSTODIA.md")
VAZIO = "congelado_prs_20261223_vazio"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    cand = json.loads(CAND.read_text(encoding="utf-8"))
    lst = cand["lista"]
    assert len(lst) == cand["arquivos_no_cofre"]
    h = hashlib.sha256("\n".join(sorted(lst)).encode("utf-8")).hexdigest()
    assert h == cand["lista_sha256"], "lista_sha256 do candidato não confere"
    hand = HANDOFF.read_text(encoding="utf-8")
    por = defaultdict(lambda: {"arquivos": 0, "bytes": 0})
    faltam, maior, total = [], ("", -1), 0
    for rel in lst:
        p = CAD / rel
        k = rel.split("/")[0] if "/" in rel else "(primeiro nivel)"
        if not p.is_file():
            faltam.append(rel)
            continue
        n = p.stat().st_size
        por[k]["arquivos"] += 1
        por[k]["bytes"] += n
        total += n
        if n > maior[1]:
            maior = (rel, n)
    # o que está na pasta da cadeia e não foi copiado (a regra do C3: a pasta kernel e os arquivos grandes ficam fora, com registro)
    no_disco = sorted(p.relative_to(CAD).as_posix() for p in CAD.rglob("*") if p.is_file())
    fora = sorted(set(no_disco) - set(lst))
    fora_por = defaultdict(lambda: {"arquivos": 0, "bytes": 0})
    for rel in fora:
        k = rel.split("/")[0] if "/" in rel else "(primeiro nivel) " + rel
        fora_por[k]["arquivos"] += 1
        fora_por[k]["bytes"] += (CAD / rel).stat().st_size
    # o instantâneo vazio das PRs: o manifesto contra o sha16 que o handoff cita
    mp = CAD / VAZIO / "MANIFESTO_PRS.json"
    m = re.search(r"`%s` \(`MANIFESTO_PRS\.json`, sha16 `([0-9a-f]{16})`\)" % VAZIO, hand)
    vazio = {"manifesto_sha16": sha(mp)[:16] if mp.is_file() else None, "handoff_cita": m.group(1) if m else None}
    citadas = {k: (k in hand) for k in por if k != "(primeiro nivel)"}
    prim = [r for r in lst if "/" not in r]
    out = {"versao": "v420", "arquivos_no_cofre": len(lst), "lista_sha256": h, "bytes": total,
           "maior": {"rel": maior[0], "bytes": maior[1]}, "faltam_no_disco": faltam,
           "por_pasta": dict(sorted(por.items())), "pastas_citadas_no_handoff": citadas,
           "primeiro_nivel": {"arquivos": len(prim), "citados_no_handoff": sum(1 for r in prim if r in hand)},
           "na_pasta_da_cadeia": len(no_disco), "fora_da_copia": {"arquivos": len(fora), "por": dict(sorted(fora_por.items()))},
           "instantaneo_vazio": vazio, "handoff_sha16": sha(HANDOFF)[:16], "candidato_sha16": sha(CAND)[:16]}
    dst = W / "exame_c3_cadeia_v420.json"
    tmp = dst.with_name(dst.name + ".tmp")
    tmp.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tmp.replace(dst)
    print(json.dumps({k: v for k, v in out.items() if k != "faltam_no_disco"}, ensure_ascii=False, indent=1))
    print("faltam_no_disco:", len(faltam), "| exame sha16", sha(dst)[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main())
