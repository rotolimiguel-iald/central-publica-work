# -*- coding: utf-8 -*-
"""podar_sandboxes_lean — the operator's rule for C:\\t (agreed 14/11/2026: «concordo com a regra para não
encher de novo. pode prosseguir»): keep only the two newest Lean sandboxes kNNN*, plus whatever another folder
still points to (k404c holds the real mathlib; newer sandboxes reach it through final\\.lake\\packages).

When (gerencia c1, 14/11): only after the FINAL custody receipt of a version, never when the next sandbox is born:
during the chain of v(N+1) the sandbox kN is the origin and k(N-1) the only way back. The tool finds by itself the
newest custody whose work\\custodia_vNNN_*\\CONFERENCIA_FINAL_vNNN.json passed (ok == total > 0); with that version V
it keeps every sandbox >= V-1 and proposes the older ones.

Protection is measured, not named (c1, 14/11): a candidate is refused if any junction or symlink anywhere under
C:\\IALD or C:\\t (outside the candidates and the live training vaults) resolves inside it. k404c is also kept by
name, as a second belt, and is measured before and after every deletion. A sandbox written to in the last 12 hours
is left alone. Dry run by default; --executar deletes (links inside a candidate are removed as links, never
followed). Receipts in recibos\\. Runs at the end of each custody, by the custody session or the LAR manager.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from liberar_espaco import K404_PACKAGES, Recibo, apagar_arvore, livre_gb, medir_sem_elos  # noqa: E402
from acom_frio import elos_para_dentro  # noqa: E402

RAIZ = Path(r"C:\t")
SEMPRE = "k404c"
PADRAO = re.compile(r"^k(\d{3})[a-z]?$")
JANELA_S = 12 * 3600
CUSTODIAS = r"C:\IALD\Central de Patentes\work\custodia_v*_*\CONFERENCIA_FINAL_v*.json"


def ultima_custodia_final():
    """(version, path) of the newest custody whose final conference passed; (None, None) if none."""
    melhor = (None, None)
    for p in glob.glob(CUSTODIAS):
        m = re.search(r"CONFERENCIA_FINAL_v(\d{3})\.json$", p)
        if not m:
            continue
        try:
            j = json.load(open(p, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if j.get("total") and j.get("ok") == j.get("total") and j.get("versao") == "v" + m.group(1):
            v = int(m.group(1))
            if melhor[0] is None or v > melhor[0]:
                melhor = (v, p)
    return melhor


def ultima_escrita(raiz: Path) -> float:
    ultima = 0.0
    pilha = [raiz]
    while pilha:
        d = pilha.pop()
        try:
            it = os.scandir(d)
        except OSError:
            continue
        with it:
            for e in it:
                try:
                    if e.is_symlink() or e.is_junction():
                        continue
                    st = e.stat(follow_symlinks=False)
                    ultima = max(ultima, st.st_mtime)
                    if e.is_dir(follow_symlinks=False):
                        pilha.append(Path(e.path))
                except OSError:
                    pass
    return ultima


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--executar", action="store_true")
    ap.add_argument("--forcar-recente", action="store_true", help="apaga mesmo com escrita nas ultimas 12 h")
    a = ap.parse_args()
    v_cust, p_cust = ultima_custodia_final()
    if v_cust is None:
        print("RECUSA: nenhuma CONFERENCIA_FINAL_vNNN.json aprovada encontrada; nada a decidir")
        return 2
    sandboxes = {}
    for e in os.scandir(RAIZ):
        m = PADRAO.match(e.name)
        if m and e.is_dir(follow_symlinks=False) and not e.is_junction():
            sandboxes.setdefault(int(m.group(1)), []).append(Path(e.path))
    candidatos = [p for v, ps in sandboxes.items() if v < v_cust - 1 for p in ps if p.name != SEMPRE]
    print(f"custodia final mais nova: v{v_cust} ({p_cust}); ficam as sandboxes >= k{v_cust - 1} e {SEMPRE}")
    print(f"sandboxes: {sorted(p.name for ps in sandboxes.values() for p in ps)}")
    if not candidatos:
        print("nada a podar: a regra ja vale")
        return 0
    rec = Recibo("t_regra", a.executar)
    if not (K404_PACKAGES / "mathlib").is_dir():
        rec(evento="recusa", motivo="mathlib do k404c ausente")
        print("RECUSA: mathlib do k404c ausente; nada apagado")
        return 3
    elos = elos_para_dentro(candidatos)                       # measured protection
    protegidos = set()
    for elo, alvo in elos:
        for c in candidatos:
            cn = os.path.normcase(os.path.realpath(str(c)))
            if alvo == cn or alvo.startswith(cn + os.sep):
                protegidos.add(c)
                rec(evento="protegido_por_elo", pasta=str(c), elo=elo, alvo=alvo)
                print(f"  fica (apontada por {elo}): {c}")
    base = medir_sem_elos(K404_PACKAGES)
    rec(evento="inicio", livre_gb=livre_gb(), custodia=p_cust, k404c_packages=base,
        candidatos=[str(p) for p in candidatos], protegidos=[str(p) for p in protegidos])
    feitos = 0
    for p in sorted(set(candidatos) - protegidos):
        idade = time.time() - ultima_escrita(p)
        if idade < JANELA_S and not a.forcar_recente:
            print(f"  fica (escrita ha {idade / 3600:.1f} h): {p}")
            rec(evento="fica_recente", pasta=str(p), horas=round(idade / 3600, 1))
            continue
        n, b = medir_sem_elos(p)
        if not a.executar:
            print(f"  apagaria {b / 2**30:6.2f} GB ({n} arquivos): {p}")
            rec(evento="apagaria", pasta=str(p), arquivos=n, bytes=b)
            continue
        apagar_arvore(p, rec)
        agora = medir_sem_elos(K404_PACKAGES)
        if agora != base:
            rec(evento="PARADA", motivo="k404c mudou", antes=base, depois=agora)
            print("PARADA: o k404c mudou depois de", p)
            rec.close()
            return 5
        feitos += 0 if p.exists() else 1
        rec(evento="apagado" if not p.exists() else "sobrou", pasta=str(p), arquivos=n, bytes=b)
    rec(evento="fim", apagados=feitos, livre_gb=livre_gb())
    rec.close()
    print(f"{'apagadas' if a.executar else 'ensaio a seco;'} {feitos if a.executar else 'ver acima'}; "
          f"C: livre {livre_gb()} GB; recibo {rec.path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
