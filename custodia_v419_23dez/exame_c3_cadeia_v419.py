"""Exame da guarda de +-50% do C3 (v419): o que entrou na cadeia de selo copiada, por pasta, contra o handoff.

Só lê. Saída: exame_c3_cadeia_v419.json (na mesma pasta) e um resumo no stdout.
"""
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v419_23dez"
CAD = CEN / "work" / "cadeia_de_selo" / "v419"
CAND = W / "C3_CADEIA_FORA_DA_FAIXA_v419_candidato.json"
HANDOFF = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v419_CUSTODIA.md")
SNAPS = ["congelado_prs_20261220_084805", "congelado_prs_20261220_212630", "congelado_prs_20261220_222517"]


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
    faltam, maior = [], ("", -1)
    total = 0
    hashes = {}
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
        if k in SNAPS:
            hashes[rel] = sha(p)
    # os três congelados: sobreposição por caminho relativo dentro de cada um e igualdade de bytes
    sub = {}
    for s in SNAPS:
        sub[s] = {r[len(s) + 1:]: hashes[r] for r in hashes if r.startswith(s + "/")}
    comp = {}
    for i in range(len(SNAPS)):
        for j in range(i + 1, len(SNAPS)):
            a, b = sub[SNAPS[i]], sub[SNAPS[j]]
            comuns = set(a) & set(b)
            iguais = sum(1 for r in comuns if a[r] == b[r])
            comp["%s x %s" % (SNAPS[i], SNAPS[j])] = {
                "so_no_primeiro": len(set(a) - set(b)), "so_no_segundo": len(set(b) - set(a)),
                "comuns": len(comuns), "comuns_identicos": iguais}
    # cada pasta de primeiro nível citada no handoff?
    citadas = {k: (k in hand) for k in por if k != "(primeiro nivel)"}
    prim = [r for r in lst if "/" not in r]
    prim_citados = sum(1 for r in prim if r in hand)
    manif = {}
    for s in SNAPS:
        mp = CAD / s / "MANIFESTO_PRS.json"
        manif[s] = sha(mp)[:16] if mp.is_file() else None
    out = {"versao": "v419", "arquivos_no_cofre": len(lst), "lista_sha256": h, "bytes": total,
           "maior": {"rel": maior[0], "bytes": maior[1]}, "faltam_no_disco": faltam,
           "por_pasta": dict(sorted(por.items())), "congelados": comp, "manifesto_prs_sha16": manif,
           "pastas_citadas_no_handoff": citadas, "primeiro_nivel": {"arquivos": len(prim), "citados_no_handoff": prim_citados},
           "handoff_sha16": sha(HANDOFF)[:16]}
    (W / "exame_c3_cadeia_v419.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "faltam_no_disco"}, ensure_ascii=False, indent=1))
    print("faltam_no_disco:", len(faltam))
    return 0


if __name__ == "__main__":
    sys.exit(main())
