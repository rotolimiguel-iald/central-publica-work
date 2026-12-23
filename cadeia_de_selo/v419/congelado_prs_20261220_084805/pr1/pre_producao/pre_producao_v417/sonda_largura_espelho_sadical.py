#!/usr/bin/env python3
"""
Sonda de Largura Mínima Real de Espelho |F|*(n) — estilo SaDiCaL (exata).

Mede, sem solver externo (biblioteca padrão Python 3), a largura mínima exata
de inversão de paridade |F|*(n) de Espelhos Condicionais PR (S = J * Δ^(1/2))
em 3-SAT aleatório na transição de fase (m/n = 4.26) para n ∈ {20, 30, 40, 48, 60},
com controle de calibração em PHP_5 embaralhado e controle negativo fail-closed.

Motores integrados:
  1. Sub-busca exata SaDiCaL (meta-CNF + contador sequencial de Sinz + CDCL interno)
     cobrindo todo o espectro 1 <= |F| <= n (ou provando SEM_ESPELHO).
  2. Branch-and-bound exato com BCP multipasso para larguras baixas (|F| <= 4),
     checando se BCP multipasso reduz |F|* abaixo da cota SaDiCaL 0-passo.
  3. Verificador independente fail-closed (`verificar_espelho_pr`), 1-para-1 com
     `TGLExt/OEspelhoCondicionalPR.lean`.

Estatuto: [REAL — medição empírica da largura de Δ^(1/2); beta_TGL em runtime;
           AFronteiraNaLinguaClassica.AFronteira segue OPEN].
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import statistics
import time
from typing import Dict, List, Optional, Sequence, Set, Tuple

# Constante de estrutura fina CODATA 2018 (INPUT [KNOWN]); beta_TGL nunca é literal.
SEALED_CODATA_ALPHA: float = 7.2973525693e-3


def beta_tgl_runtime() -> float:
    return SEALED_CODATA_ALPHA * math.sqrt(math.e)


def theta_m_runtime(beta: Optional[float] = None) -> float:
    b = beta_tgl_runtime() if beta is None else beta
    return math.asin(math.sqrt(b))


# ---------------------------------------------------------------------------
# Utilitários de literais, cláusulas e Luby
# ---------------------------------------------------------------------------

def _to_lit(dl: int) -> int:
    return (dl << 1) if dl > 0 else ((-dl) << 1) | 1


def _limpar_clausula(cl: Sequence[int]) -> Optional[List[int]]:
    vistos: Set[int] = set()
    limpa: List[int] = []
    for dl in cl:
        if dl == 0:
            continue
        if -dl in vistos:
            return None
        if dl not in vistos:
            vistos.add(dl)
            limpa.append(dl)
    return limpa


def _luby(i: int) -> int:
    k = 1
    while (1 << k) - 1 < i:
        k += 1
    if i == (1 << k) - 1:
        return 1 << (k - 1)
    return _luby(i - (1 << (k - 1)) + 1)


# ---------------------------------------------------------------------------
# Motor CDCL interno autocontido (2WL + 1-UIP + minimização + EVSIDS + Luby)
# ---------------------------------------------------------------------------

class _VarHeap:
    def __init__(self, n_vars: int, activity: List[float]) -> None:
        self.activity = activity
        self.heap: List[int] = []
        self.pos: List[int] = [-1] * (n_vars + 1)

    def _sift_up(self, idx: int) -> None:
        heap, pos, act = self.heap, self.pos, self.activity
        v = heap[idx]
        av = act[v]
        while idx > 0:
            parent = (idx - 1) >> 1
            vp = heap[parent]
            if av <= act[vp]:
                break
            heap[idx] = vp
            pos[vp] = idx
            idx = parent
        heap[idx] = v
        pos[v] = idx

    def _sift_down(self, idx: int) -> None:
        heap, pos, act = self.heap, self.pos, self.activity
        n = len(heap)
        v = heap[idx]
        av = act[v]
        while True:
            left = (idx << 1) + 1
            if left >= n:
                break
            right = left + 1
            best = right if (right < n and act[heap[right]] > act[heap[left]]) else left
            vb = heap[best]
            if av >= act[vb]:
                break
            heap[idx] = vb
            pos[vb] = idx
            idx = best
        heap[idx] = v
        pos[v] = idx

    def push(self, v: int) -> None:
        if self.pos[v] == -1:
            idx = len(self.heap)
            self.heap.append(v)
            self.pos[v] = idx
            self._sift_up(idx)

    def increase_key(self, v: int) -> None:
        idx = self.pos[v]
        if idx != -1:
            self._sift_up(idx)

    def pop_max(self) -> int:
        heap, pos = self.heap, self.pos
        v_max = heap[0]
        last = heap.pop()
        pos[v_max] = -1
        if heap:
            heap[0] = last
            pos[last] = 0
            self._sift_down(0)
        return v_max

    def __bool__(self) -> bool:
        return bool(self.heap)


class _CDCLInterno:
    def __init__(self, cnf: Sequence[Sequence[int]], n_vars: Optional[int] = None) -> None:
        max_v = 0
        for cl in cnf:
            for dl in cl:
                av = abs(dl)
                if av > max_v:
                    max_v = av
        self.n_vars = max(max_v, n_vars or 0)
        n = self.n_vars

        self.assign: List[int] = [0] * (2 * (n + 1))
        self.level: List[int] = [0] * (n + 1)
        self.reason: List[int] = [-1] * (n + 1)
        self.saved_phase: List[bool] = [False] * (n + 1)

        self.trail: List[int] = []
        self.trail_lim: List[int] = []
        self.qhead: int = 0

        self.clauses: List[List[int]] = []
        self.watches: List[List[int]] = [[] for _ in range(2 * (n + 1))]
        self.activity: List[float] = [0.0] * (n + 1)
        self.var_inc: float = 1.0
        self.var_decay: float = 0.95
        self.seen: bytearray = bytearray(n + 1)

        self.conflitos: int = 0
        self.unsat_nivel0: bool = False

        beta = beta_tgl_runtime()
        pos_w = [0.0] * (n + 1)
        neg_w = [0.0] * (n + 1)
        unitarias: List[Tuple[int, int]] = []

        for cl_raw in cnf:
            limpa = _limpar_clausula(cl_raw)
            if limpa is None:
                continue
            if not limpa:
                self.unsat_nivel0 = True
                self.clauses.append([])
                continue
            lits = [_to_lit(dl) for dl in limpa]
            cid = len(self.clauses)
            self.clauses.append(lits)
            peso = 2.0 ** (-min(len(lits), 12))
            for dl in limpa:
                v = abs(dl)
                if dl > 0:
                    pos_w[v] += peso
                else:
                    neg_w[v] += peso
            if len(lits) == 1:
                unitarias.append((lits[0], cid))
            else:
                self.watches[lits[0]].append(cid)
                self.watches[lits[1]].append(cid)

        for v in range(1, n + 1):
            self.activity[v] = (pos_w[v] + neg_w[v]) + beta * min(pos_w[v], neg_w[v])
            # Fase inicial conservadora: prefere False (ajuda em meta-CNF de cardinalidade!)
            self.saved_phase[v] = False

        self.heap = _VarHeap(n, self.activity)
        for v in range(1, n + 1):
            self.heap.push(v)

        if not self.unsat_nivel0:
            for lit, cid in unitarias:
                st = self.assign[lit]
                if st == -1:
                    self.unsat_nivel0 = True
                    break
                if st == 0:
                    self._enqueue(lit, cid)
            if not self.unsat_nivel0 and self._propagate() != -1:
                self.unsat_nivel0 = True

    def _enqueue(self, lit: int, reason_cid: int) -> None:
        self.assign[lit] = 1
        self.assign[lit ^ 1] = -1
        v = lit >> 1
        self.level[v] = len(self.trail_lim)
        self.reason[v] = reason_cid
        self.trail.append(lit)

    def _propagate(self) -> int:
        assign, clauses, watches, trail = self.assign, self.clauses, self.watches, self.trail
        while self.qhead < len(trail):
            p = trail[self.qhead]
            self.qhead += 1
            fl = p ^ 1
            ws = watches[fl]
            i = 0
            j = 0
            n_ws = len(ws)
            while i < n_ws:
                cid = ws[i]
                i += 1
                c = clauses[cid]
                if c[0] == fl:
                    c[0], c[1] = c[1], fl
                first = c[0]
                if assign[first] == 1:
                    ws[j] = cid
                    j += 1
                    continue
                trocou = False
                for k in range(2, len(c)):
                    if assign[c[k]] != -1:
                        c[1], c[k] = c[k], fl
                        watches[c[1]].append(cid)
                        trocou = True
                        break
                if trocou:
                    continue
                ws[j] = cid
                j += 1
                if assign[first] == -1:
                    while i < n_ws:
                        ws[j] = ws[i]
                        j += 1
                        i += 1
                    del ws[j:]
                    self.qhead = len(trail)
                    return cid
                else:
                    self._enqueue(first, cid)
            del ws[j:]
        return -1

    def _bump(self, v: int) -> None:
        self.activity[v] += self.var_inc
        if self.activity[v] > 1e100:
            for i in range(1, self.n_vars + 1):
                self.activity[i] *= 1e-100
            self.var_inc *= 1e-100
        self.heap.increase_key(v)

    def _lit_redundante(self, lit: int, extra_seen: List[int]) -> bool:
        v0 = lit >> 1
        if self.reason[v0] == -1:
            return False
        pilha = [v0]
        local: List[int] = []
        clauses, reason, level, seen = self.clauses, self.reason, self.level, self.seen
        while pilha:
            v = pilha.pop()
            rc = reason[v]
            if rc == -1:
                for u in local:
                    seen[u] = 0
                return False
            c = clauses[rc]
            for k in range(1, len(c)):
                u = c[k] >> 1
                if level[u] == 0 or seen[u]:
                    continue
                if reason[u] == -1:
                    for w in local:
                        seen[w] = 0
                    return False
                seen[u] = 1
                local.append(u)
                pilha.append(u)
        extra_seen.extend(local)
        return True

    def _analyze_1uip(self, conflict_cid: int) -> Tuple[List[int], int]:
        cur_lv = len(self.trail_lim)
        seen, level, reason, clauses, trail = (
            self.seen, self.level, self.reason, self.clauses, self.trail
        )
        learned: List[int] = [0]
        seen_vars: List[int] = []
        counter = 0
        p = -1
        confl = conflict_cid
        idx = len(trail) - 1

        while True:
            c = clauses[confl]
            ini = 0 if p == -1 else 1
            for k in range(ini, len(c)):
                lit = c[k]
                v = lit >> 1
                if not seen[v] and level[v] > 0:
                    seen[v] = 1
                    seen_vars.append(v)
                    self._bump(v)
                    if level[v] == cur_lv:
                        counter += 1
                    else:
                        learned.append(lit)
            while not seen[trail[idx] >> 1]:
                idx -= 1
            p = trail[idx]
            idx -= 1
            vp = p >> 1
            seen[vp] = 0
            counter -= 1
            if counter == 0:
                break
            confl = reason[vp]

        learned[0] = p ^ 1
        extra_seen: List[int] = []
        min_l: List[int] = [learned[0]]
        for lit in learned[1:]:
            if not self._lit_redundante(lit, extra_seen):
                min_l.append(lit)
        for v in seen_vars:
            seen[v] = 0
        for v in extra_seen:
            seen[v] = 0

        if len(min_l) == 1:
            return min_l, 0
        max_i = 1
        max_lv = level[min_l[1] >> 1]
        for i in range(2, len(min_l)):
            lv = level[min_l[i] >> 1]
            if lv > max_lv:
                max_lv = lv
                max_i = i
        if max_i != 1:
            min_l[1], min_l[max_i] = min_l[max_i], min_l[1]
        return min_l, max_lv

    def _backtrack(self, target_lv: int) -> None:
        if len(self.trail_lim) <= target_lv:
            return
        lim = self.trail_lim[target_lv]
        assign, reason, saved_phase, trail, heap = (
            self.assign, self.reason, self.saved_phase, self.trail, self.heap
        )
        while len(trail) > lim:
            lit = trail.pop()
            v = lit >> 1
            assign[lit] = 0
            assign[lit ^ 1] = 0
            reason[v] = -1
            saved_phase[v] = (lit & 1) == 0
            heap.push(v)
        del self.trail_lim[target_lv:]
        self.qhead = len(trail)

    def solve(self, max_conflitos: int = 80_000) -> Tuple[str, Optional[Dict[int, bool]]]:
        if self.unsat_nivel0:
            return "UNSAT", None
        r_idx = 1
        r_left = 100 * _luby(r_idx)
        while True:
            conf = self._propagate()
            if conf != -1:
                self.conflitos += 1
                if not self.trail_lim:
                    return "UNSAT", None
                if self.conflitos >= max_conflitos:
                    return "LIMITE", None
                learned, bt_lv = self._analyze_1uip(conf)
                self._backtrack(bt_lv)
                cid = len(self.clauses)
                self.clauses.append(learned)
                if len(learned) >= 2:
                    self.watches[learned[0]].append(cid)
                    self.watches[learned[1]].append(cid)
                self._enqueue(learned[0], cid)
                self.var_inc /= self.var_decay
                r_left -= 1
            else:
                if r_left <= 0:
                    self._backtrack(0)
                    r_idx += 1
                    r_left = 100 * _luby(r_idx)
                lit = -1
                while self.heap:
                    v = self.heap.pop_max()
                    if self.assign[v << 1] == 0:
                        lit = (v << 1) if self.saved_phase[v] else ((v << 1) | 1)
                        break
                if lit == -1:
                    mod = {v: (self.assign[v << 1] == 1) for v in range(1, self.n_vars + 1)}
                    return "SAT", mod
                self.trail_lim.append(len(self.trail))
                self._enqueue(lit, -1)


# ---------------------------------------------------------------------------
# Banco de cláusulas + BCP indexado + Verificador PR independente fail-closed
# ---------------------------------------------------------------------------

class _BancoPR:
    def __init__(self, cnf: Sequence[Sequence[int]]) -> None:
        self.db: List[List[int]] = []
        self.occ: Dict[int, List[int]] = {}
        self.unitarias: List[int] = []
        self.tem_vazia: bool = False
        self.n_vars: int = 0

        for cl_raw in cnf:
            limpa = _limpar_clausula(cl_raw)
            if limpa is None:
                continue
            cid = len(self.db)
            self.db.append(limpa)
            if not limpa:
                self.tem_vazia = True
            elif len(limpa) == 1:
                self.unitarias.append(limpa[0])
                self.occ.setdefault(limpa[0], []).append(cid)
                self.n_vars = max(self.n_vars, abs(limpa[0]))
            else:
                for l in limpa:
                    self.occ.setdefault(l, []).append(cid)
                    av = abs(l)
                    if av > self.n_vars:
                        self.n_vars = av

    def bcp(self, suposicoes: Dict[int, bool]) -> Tuple[bool, Dict[int, bool]]:
        if self.tem_vazia:
            return True, dict(suposicoes)
        val: Dict[int, bool] = {}
        fila: List[int] = []
        for v, b in suposicoes.items():
            val[v] = b
            fila.append(v if b else -v)
        for u in self.unitarias:
            v = abs(u)
            b = u > 0
            if v in val:
                if val[v] != b:
                    return True, val
            else:
                val[v] = b
                fila.append(u)

        db, occ = self.db, self.occ
        q = 0
        while q < len(fila):
            lt = fila[q]
            q += 1
            cids = occ.get(-lt)
            if not cids:
                continue
            for cid in cids:
                cl = db[cid]
                sat = False
                livre = 0
                n_livres = 0
                for l in cl:
                    bv = val.get(abs(l))
                    if bv is not None:
                        if (l > 0 and bv) or (l < 0 and not bv):
                            sat = True
                            break
                    else:
                        n_livres += 1
                        livre = l
                        if n_livres > 1:
                            break
                if sat:
                    continue
                if n_livres == 0:
                    return True, val
                if n_livres == 1:
                    val[abs(livre)] = livre > 0
                    fila.append(livre)
        return False, val


def verificar_espelho_pr(
    banco: _BancoPR,
    clausula: Sequence[int],
    omega: Optional[Dict[int, bool]],
) -> Tuple[bool, str, int]:
    """
    Verificador PR independente fail-closed (1-para-1 com OEspelhoCondicionalPR.lean).
    Retorna `(valido, modo, largura_F)`.
    """
    alpha: Dict[int, bool] = {}
    for l in clausula:
        v = abs(l)
        desejado = l < 0
        if v in alpha and alpha[v] != desejado:
            return True, "tautologia", 0
        alpha[v] = desejado

    conf_a, val_a = banco.bcp(alpha)
    if conf_a:
        return True, "RUP", 0
    if omega is None:
        return False, "RUP falhou sem omega", 0

    # Axioma 1: inversão estrita de paridade (ω satisfaz C -> jamais é cópia)
    if not any(
        abs(l) in omega and ((l > 0 and omega[abs(l)]) or (l < 0 and not omega[abs(l)]))
        for l in clausula
    ):
        return False, "omega não satisfaz C (sem inversão de paridade)", 0

    # Largura real |F| de inversão frente a val_a
    largura_F = sum(
        1 for v, b in omega.items() if (v not in val_a or val_a[v] != b)
    )

    # Axioma 2: toda cláusula tocada por ω tem resíduo absorvido por BCP sob val_a
    tocadas: Set[int] = set()
    for v, b in omega.items():
        cids = banco.occ.get(-v if b else v)
        if cids:
            tocadas.update(cids)

    for cid in tocadas:
        cl = banco.db[cid]
        sat_w = False
        res: List[int] = []
        for l in cl:
            bw = omega.get(abs(l))
            if bw is not None:
                if (l > 0 and bw) or (l < 0 and not bw):
                    sat_w = True
                    break
            else:
                res.append(l)
        if sat_w:
            continue
        if not res:
            return False, f"cláusula {cl} falsificada por omega", largura_F

        if any(
            abs(l) in val_a and ((l > 0 and val_a[abs(l)]) or (l < 0 and not val_a[abs(l)]))
            for l in res
        ):
            continue

        sup = dict(val_a)
        conf_dir = False
        for l in res:
            v = abs(l)
            desejado = l < 0
            if v in sup:
                if sup[v] != desejado:
                    conf_dir = True
                    break
            else:
                sup[v] = desejado
        if conf_dir:
            continue
        conf_res, _ = banco.bcp(sup)
        if not conf_res:
            return False, f"resíduo {res} não fechou por BCP", largura_F

    return True, "PR", largura_F


# ---------------------------------------------------------------------------
# MOTOR 1: Sub-busca Exata SaDiCaL (meta-CNF + contador de Sinz + CDCL)
# ---------------------------------------------------------------------------

def _adicionar_sinz_at_most(
    base_cnf: List[List[int]],
    flip_vars: Sequence[int],
    bound: int,
    next_var: int,
) -> Tuple[List[List[int]], int]:
    """
    Constrói CNF para `base_cnf ∧ (sum(flip_vars) <= bound)` via
    contador sequencial de Sinz (2005) — O(n * bound) cláusulas exatas.
    """
    cnf = [list(c) for c in base_cnf]
    n = len(flip_vars)
    if bound >= n:
        return cnf, next_var - 1
    if bound <= 0:
        for x in flip_vars:
            cnf.append([-x])
        return cnf, next_var - 1

    # s[i][j] para 0 <= i < n - 1, 0 <= j < bound
    s: List[List[int]] = []
    cur = next_var
    for _ in range(n - 1):
        row = list(range(cur, cur + bound))
        cur += bound
        s.append(row)

    # i = 0
    cnf.append([-flip_vars[0], s[0][0]])
    for j in range(1, bound):
        cnf.append([-s[0][j]])

    # 1 <= i <= n - 2
    for i in range(1, n - 1):
        xi = flip_vars[i]
        cnf.append([-xi, s[i][0]])
        cnf.append([-s[i - 1][0], s[i][0]])
        for j in range(1, bound):
            cnf.append([-xi, -s[i - 1][j - 1], s[i][j]])
            cnf.append([-s[i - 1][j], s[i][j]])
        cnf.append([-xi, -s[i - 1][bound - 1]])

    # i = n - 1
    cnf.append([-flip_vars[n - 1], -s[n - 2][bound - 1]])
    return cnf, cur - 1


def codificar_meta_cnf_sadical(
    banco: _BancoPR,
    clausula: Sequence[int],
    val_alpha: Dict[int, bool],
    n_vars: int,
) -> Dict[str, object]:
    """
    Codificação exata estilo SaDiCaL de Ψ_PR(φ, C):
      - `D = dom(val_alpha)`: 1 meta-variável `flip[v]` (ω(v) = ¬val_alpha[v]).
      - `U = {1..n} \\ D`: 3 meta-variáveis `(pos[v], neg[v], flip[v])`.
      - Toda solução M de Ψ_PR corresponde exatamente a um espelho PR válido ω
        com absorção 0-passo por val_alpha e largura exata |F(ω)| = sum(M[flip[v]]).
    """
    meta_cnf: List[List[int]] = []
    flip_var: Dict[int, int] = {}
    pos_var: Dict[int, int] = {}
    neg_var: Dict[int, int] = {}
    next_v = 1

    for v in range(1, n_vars + 1):
        fv = next_v
        next_v += 1
        flip_var[v] = fv
        if v not in val_alpha:
            pv = next_v
            nv = next_v + 1
            next_v += 2
            pos_var[v] = pv
            neg_var[v] = nv
            # Mutex e equivalência flip[v] <-> (pos[v] v neg[v])
            meta_cnf.append([-pv, -nv])
            meta_cnf.append([-pv, fv])
            meta_cnf.append([-nv, fv])
            meta_cnf.append([-fv, pv, nv])

    def sat_meta(lit: int) -> Optional[int]:
        v = abs(lit)
        if v in val_alpha:
            # Só pode satisfazer via flip se lit era FALSE em val_alpha
            val_ok = (lit > 0 and val_alpha[v]) or (lit < 0 and not val_alpha[v])
            return None if val_ok else flip_var[v]
        return pos_var[v] if lit > 0 else neg_var[v]

    def fals_meta(lit: int) -> Optional[int]:
        v = abs(lit)
        if v in val_alpha:
            # Só falsifica via flip se lit era TRUE em val_alpha
            val_ok = (lit > 0 and val_alpha[v]) or (lit < 0 and not val_alpha[v])
            return flip_var[v] if val_ok else None
        return neg_var[v] if lit > 0 else pos_var[v]

    # Axioma 1: ω satisfaz C (todos l ∈ C são falsos em val_alpha -> flip[|l|])
    meta_cnf.append([flip_var[abs(l)] for l in clausula])

    # Axioma 2: absorção 0-passo sob val_alpha para toda cláusula c ∈ φ
    for cl in banco.db:
        T_c: List[int] = []
        U_c: List[int] = []
        S_c_pairs: List[Tuple[int, int]] = []

        for l in cl:
            v = abs(l)
            if v in val_alpha:
                if (l > 0 and val_alpha[v]) or (l < 0 and not val_alpha[v]):
                    T_c.append(l)
                else:
                    S_c_pairs.append((v, flip_var[v]))
            else:
                U_c.append(l)
                sm = sat_meta(l)
                if sm is not None:
                    S_c_pairs.append((v, sm))

        S_c_all = [ml for _, ml in S_c_pairs]
        if T_c:
            # Se algum l ∈ T_c não for flipado, val_alpha absorve c; caso contrário, ω deve satisfazer c
            meta_cnf.append([-flip_var[abs(l)] for l in T_c] + S_c_all)
        else:
            # Nenhum l ∈ T_c: se ω falsificar algum l ∈ U_c, ω deve satisfazer outro literal de c
            for l in U_c:
                fm = fals_meta(l)
                if fm is not None:
                    v_l = abs(l)
                    s_outros = [ml for v_s, ml in S_c_pairs if v_s != v_l]
                    meta_cnf.append([-fm] + s_outros)

    return {
        "meta_cnf": meta_cnf,
        "flip_var": flip_var,
        "pos_var": pos_var,
        "neg_var": neg_var,
        "next_v": next_v,
    }


def _reconstruir_omega(
    modelo: Dict[int, bool],
    val_alpha: Dict[int, bool],
    flip_var: Dict[int, int],
    pos_var: Dict[int, int],
    neg_var: Dict[int, int],
    n_vars: int,
) -> Dict[int, bool]:
    omega: Dict[int, bool] = {}
    for v in range(1, n_vars + 1):
        if v in val_alpha:
            if modelo.get(flip_var[v], False):
                omega[v] = not val_alpha[v]
        else:
            if modelo.get(pos_var[v], False):
                omega[v] = True
            elif modelo.get(neg_var[v], False):
                omega[v] = False
    return omega


def buscar_espelho_sadical_exato(
    banco: _BancoPR,
    clausula: Sequence[int],
    val_alpha: Dict[int, bool],
    n_vars: int,
    max_conflitos_sub: int = 40_000,
) -> Dict[str, object]:
    """
    Busca EXATA da largura mínima |F|*_SaDiCaL em [1, n_vars] (ou prova SEM_ESPELHO).
    Retorna limites certificados `[F_lb, F_ub]`, `exato` e o espelho ω auditado.
    """
    t0 = time.perf_counter()
    enc = codificar_meta_cnf_sadical(banco, clausula, val_alpha, n_vars)
    meta_cnf: List[List[int]] = enc["meta_cnf"]  # type: ignore[assignment]
    flip_var: Dict[int, int] = enc["flip_var"]   # type: ignore[assignment]
    pos_var: Dict[int, int] = enc["pos_var"]     # type: ignore[assignment]
    neg_var: Dict[int, int] = enc["neg_var"]     # type: ignore[assignment]
    next_v: int = enc["next_v"]                  # type: ignore[assignment]
    flip_list = [flip_var[v] for v in range(1, n_vars + 1)]

    # 1) Teste sem restrição de cardinalidade: decide existência em [1, n]
    st0, mod0 = _CDCLInterno(meta_cnf, n_vars=next_v - 1).solve(max_conflitos=max_conflitos_sub)
    if st0 == "UNSAT":
        return {
            "existe": False,
            "exato": True,
            "status": "SEM_ESPELHO",
            "F_lb": None,
            "F_ub": None,
            "omega": None,
            "verificado": True,
            "tempo_s": round(time.perf_counter() - t0, 5),
        }
    if st0 != "SAT" or mod0 is None:
        return {
            "existe": None,
            "exato": False,
            "status": "LIMITE_EXISTENCIA",
            "F_lb": 1,
            "F_ub": n_vars,
            "omega": None,
            "verificado": False,
            "tempo_s": round(time.perf_counter() - t0, 5),
        }

    melhor_omega = _reconstruir_omega(mod0, val_alpha, flip_var, pos_var, neg_var, n_vars)
    hi = len(melhor_omega)
    lo = 1
    exato = True

    # 2) Varredura rápida para larguras muito baixas (B = 1..min(3, hi-1))
    for b_peq in range(1, min(4, hi)):
        cnf_b, nv_b = _adicionar_sinz_at_most(meta_cnf, flip_list, b_peq, next_v)
        st, mod = _CDCLInterno(cnf_b, n_vars=nv_b).solve(max_conflitos=max_conflitos_sub)
        if st == "SAT" and mod is not None:
            melhor_omega = _reconstruir_omega(mod, val_alpha, flip_var, pos_var, neg_var, n_vars)
            hi = len(melhor_omega)
            break
        elif st == "UNSAT":
            lo = b_peq + 1
        else:
            exato = False
            break

    # 3) Busca binária exata no intervalo [lo, hi]
    while exato and lo < hi:
        mid = (lo + hi) // 2
        cnf_m, nv_m = _adicionar_sinz_at_most(meta_cnf, flip_list, mid, next_v)
        st, mod = _CDCLInterno(cnf_m, n_vars=nv_m).solve(max_conflitos=max_conflitos_sub)
        if st == "SAT" and mod is not None:
            melhor_omega = _reconstruir_omega(mod, val_alpha, flip_var, pos_var, neg_var, n_vars)
            hi = len(melhor_omega)
        elif st == "UNSAT":
            lo = mid + 1
        else:
            exato = False
            break

    # 4) Auditoria independente fail-closed do menor espelho encontrado
    ok, modo, larg = verificar_espelho_pr(banco, clausula, melhor_omega)
    if not ok or larg != hi:
        raise RuntimeError(
            f"FALHA FAIL-CLOSED: espelho SaDiCaL rejeitado (ok={ok}, modo={modo}, larg={larg}, hi={hi})"
        )

    return {
        "existe": True,
        "exato": exato and (lo == hi),
        "status": "EXATO" if (exato and lo == hi) else "INTERVALO",
        "F_lb": lo,
        "F_ub": hi,
        "omega": melhor_omega,
        "verificado": True,
        "tempo_s": round(time.perf_counter() - t0, 5),
    }


# ---------------------------------------------------------------------------
# MOTOR 2: Branch-and-Bound Exato com BCP Multipasso (larguras baixas <= 4)
# ---------------------------------------------------------------------------

def buscar_espelho_bcp_exato(
    banco: _BancoPR,
    clausula: Sequence[int],
    val_alpha: Dict[int, bool],
    max_F: int = 4,
    max_nos: int = 2500,
) -> Dict[str, object]:
    """
    Busca exata com aprofundamento iterativo B = 1..max_F permitindo absorção
    BCP multipasso (além de 0-passo do SaDiCaL), graças à monotonicidade do RUP:
    toda cláusula quebrada só pode ser reparada satisfazendo um literal de `c|_ω`.
    """
    nos = 0
    abortado = False

    def encontrar_quebrada_mrv(omega: Dict[int, bool]) -> Tuple[str, Optional[List[int]]]:
        """Retorna ('OK', None), ('MORTO', None) ou ('QUEBRADA', menor_res)."""
        tocadas: Set[int] = set()
        for v, b in omega.items():
            cids = banco.occ.get(-v if b else v)
            if cids:
                tocadas.update(cids)

        melhor_res: Optional[List[int]] = None
        for cid in tocadas:
            cl = banco.db[cid]
            sat_w = False
            res: List[int] = []
            for l in cl:
                bw = omega.get(abs(l))
                if bw is not None:
                    if (l > 0 and bw) or (l < 0 and not bw):
                        sat_w = True
                        break
                else:
                    res.append(l)
            if sat_w:
                continue
            if not res:
                return "MORTO", None
            # 0-passo por val_alpha
            if any(
                abs(l) in val_alpha
                and ((l > 0 and val_alpha[abs(l)]) or (l < 0 and not val_alpha[abs(l)]))
                for l in res
            ):
                continue
            # BCP multipasso sob val_alpha ∧ ¬res
            sup = dict(val_alpha)
            conf_dir = False
            for l in res:
                v = abs(l)
                desejado = l < 0
                if v in sup:
                    if sup[v] != desejado:
                        conf_dir = True
                        break
                else:
                    sup[v] = desejado
            if conf_dir:
                continue
            conf_bcp, _ = banco.bcp(sup)
            if conf_bcp:
                continue
            if melhor_res is None or len(res) < len(melhor_res):
                melhor_res = res
                if len(melhor_res) == 1:
                    break

        if melhor_res is None:
            return "OK", None
        return "QUEBRADA", melhor_res

    def dfs(omega: Dict[int, bool], resto: int) -> Optional[Dict[int, bool]]:
        nonlocal nos, abortado
        nos += 1
        if nos > max_nos:
            abortado = True
            return None
        est, res = encontrar_quebrada_mrv(omega)
        if est == "OK":
            return dict(omega)
        if est == "MORTO" or resto == 0 or res is None:
            return None
        for l in res:
            v = abs(l)
            omega[v] = l > 0
            ans = dfs(omega, resto - 1)
            del omega[v]
            if ans is not None:
                return ans
            if abortado:
                return None
        return None

    for B in range(1, max_F + 1):
        for l in clausula:
            omega0 = {abs(l): (l > 0)}
            ans = dfs(omega0, B - 1)
            if ans is not None:
                ok, _, larg = verificar_espelho_pr(banco, clausula, ans)
                if not ok or larg != B:
                    raise RuntimeError("FALHA FAIL-CLOSED no branch-and-bound BCP.")
                return {"encontrou": True, "F_bcp": B, "omega": ans, "abortado": False, "nos": nos}
            if abortado:
                return {"encontrou": False, "F_bcp": None, "omega": None, "abortado": True, "nos": nos}

    return {"encontrou": False, "F_bcp": None, "omega": None, "abortado": False, "nos": nos}


# ---------------------------------------------------------------------------
# Geradores, amostragem de cláusulas candidatas e regressão de escala
# ---------------------------------------------------------------------------

def _gerar_3sat(n: int, ratio: float, seed: int) -> List[List[int]]:
    rng = random.Random(seed)
    m = int(round(n * ratio))
    vs = list(range(1, n + 1))
    return [[v if rng.random() < 0.5 else -v for v in rng.sample(vs, 3)] for _ in range(m)]


def _gerar_php_embaralhado(buracos: int, seed: int) -> List[List[int]]:
    rng = random.Random(seed)
    pombos = buracos + 1
    perm = list(range(1, pombos * buracos + 1))
    rng.shuffle(perm)
    v = lambda p, h: perm[p * buracos + h]
    cnf: List[List[int]] = []
    for p in range(pombos):
        cl = [v(p, h) for h in range(buracos)]
        rng.shuffle(cl)
        cnf.append(cl)
    for h in range(buracos):
        for p1 in range(pombos):
            for p2 in range(p1 + 1, pombos):
                cl = [-v(p1, h), -v(p2, h)]
                rng.shuffle(cl)
                cnf.append(cl)
    rng.shuffle(cnf)
    return cnf


def _amostrar_candidatas(
    cnf: Sequence[Sequence[int]],
    n_vars: int,
    por_tipo: int,
    seed: int,
) -> List[Tuple[str, List[int]]]:
    rng = random.Random(seed)
    cands: List[Tuple[str, List[int]]] = []

    # 1) Unitárias (|C| = 1)
    vs = list(range(1, n_vars + 1))
    rng.shuffle(vs)
    for v in vs[:por_tipo]:
        cands.append(("C1", [v if rng.random() < 0.5 else -v]))

    # 2) Binárias co-ocorrentes no contorno B^T B (|C| = 2)
    pares: List[Tuple[int, int]] = []
    vistos: Set[Tuple[int, int]] = set()
    for cl in cnf:
        if len(cl) >= 2:
            a, b = abs(cl[0]), abs(cl[1])
            par = (a, b) if a < b else (b, a)
            if par not in vistos:
                vistos.add(par)
                pares.append(par)
    rng.shuffle(pares)
    for u, v in pares[:por_tipo]:
        su = 1 if rng.random() < 0.5 else -1
        sv = 1 if rng.random() < 0.5 else -1
        cands.append(("C2", [su * u, sv * v]))

    # 3) Ternárias obtidas invertendo 1 literal de uma cláusula original (|C| = 3)
    cl_copy = [list(c) for c in cnf if len(c) == 3]
    rng.shuffle(cl_copy)
    for cl in cl_copy[:por_tipo]:
        cands.append(("C3", [-cl[0], cl[1], cl[2]]))

    return cands


def _medir_instancia(
    cnf: Sequence[Sequence[int]],
    n_vars: int,
    cands: Sequence[Tuple[str, List[int]]],
    bb_max_F: int = 4,
    max_conflitos_sub: int = 40_000,
) -> List[Dict[str, object]]:
    banco = _BancoPR(cnf)
    registros: List[Dict[str, object]] = []

    for tipo_c, cl in cands:
        alpha = {abs(l): (l < 0) for l in cl}
        conf_a, val_a = banco.bcp(alpha)
        if conf_a:
            registros.append({
                "tipo_C": tipo_c,
                "clausula": cl,
                "modo": "RUP",
                "F_star": 0,
                "F_lb": 0,
                "F_ub": 0,
                "exato": True,
                "bcp_bateu_sadical": False,
            })
            continue

        # 1) Exato SaDiCaL em [1, n_vars]
        r_sad = buscar_espelho_sadical_exato(
            banco, cl, val_a, n_vars=n_vars, max_conflitos_sub=max_conflitos_sub
        )

        # 2) Refino BCP multipasso para larguras baixas <= bb_max_F
        #    Só roda se SaDiCaL não achou F <= 1 (e com teto abaixo do ub de SaDiCaL)
        limite_bb = bb_max_F
        if r_sad["F_ub"] is not None:
            limite_bb = min(bb_max_F, int(r_sad["F_ub"]) - 1)  # type: ignore[arg-type]

        bcp_bateu = False
        f_bcp: Optional[int] = None
        if limite_bb >= 1:
            r_bb = buscar_espelho_bcp_exato(banco, cl, val_a, max_F=limite_bb)
            if r_bb["encontrou"]:
                f_bcp = int(r_bb["F_bcp"])  # type: ignore[arg-type]
                bcp_bateu = True

        if f_bcp is not None:
            registros.append({
                "tipo_C": tipo_c,
                "clausula": cl,
                "modo": "PR_BCP_MULTIPASSO",
                "F_star": f_bcp,
                "F_lb": f_bcp,
                "F_ub": f_bcp,
                "exato": True,
                "bcp_bateu_sadical": True,
                "sadical_status": r_sad["status"],
                "sadical_F_ub": r_sad["F_ub"],
            })
        elif r_sad["existe"] is False:
            registros.append({
                "tipo_C": tipo_c,
                "clausula": cl,
                "modo": "SEM_ESPELHO_SADICAL",
                "F_star": None,
                "F_lb": None,
                "F_ub": None,
                "exato": True,
                "bcp_bateu_sadical": False,
            })
        else:
            registros.append({
                "tipo_C": tipo_c,
                "clausula": cl,
                "modo": "PR_SADICAL" if r_sad["existe"] else r_sad["status"],
                "F_star": r_sad["F_ub"] if r_sad["exato"] else None,
                "F_lb": r_sad["F_lb"],
                "F_ub": r_sad["F_ub"],
                "exato": r_sad["exato"],
                "bcp_bateu_sadical": False,
            })

    return registros


def _ajuste_linear_vs_log(xs: Sequence[float], ys: Sequence[float]) -> Dict[str, object]:
    """Compara erro quadrático médio (RMSE) de modelo linear a*n+b vs logarítmico c*ln(n)+d."""
    if len(xs) < 2:
        return {"insuficiente": True}

    def ols(u: Sequence[float], v: Sequence[float]) -> Tuple[float, float, float]:
        mu = sum(u) / len(u)
        mv = sum(v) / len(v)
        num = sum((ui - mu) * (vi - mv) for ui, vi in zip(u, v))
        den = sum((ui - mu) ** 2 for ui in u)
        slope = (num / den) if den > 1e-12 else 0.0
        intercept = mv - slope * mu
        rmse = math.sqrt(sum((vi - (slope * ui + intercept)) ** 2 for ui, vi in zip(u, v)) / len(u))
        return slope, intercept, rmse

    a_lin, b_lin, rmse_lin = ols(xs, ys)
    lxs = [math.log(x) for x in xs]
    c_log, d_log, rmse_log = ols(lxs, ys)
    return {
        "linear": {"a": round(a_lin, 4), "b": round(b_lin, 4), "rmse": round(rmse_lin, 4)},
        "logaritmico": {"c": round(c_log, 4), "d": round(d_log, 4), "rmse": round(rmse_log, 4)},
        "melhor_ajuste": "LINEAR" if rmse_lin < rmse_log else "LOGARITMICO",
    }


def executar_sonda(
    ns: Sequence[int] = (20, 30, 40, 48, 60),
    instancias_por_classe: int = 2,
    por_tipo_c: int = 2,
    max_conflitos_sub: int = 40_000,
) -> Dict[str, object]:
    t_ini = time.perf_counter()
    beta = beta_tgl_runtime()

    print(
        f"Sonda SaDiCaL |F|*(n) | beta_TGL={beta:.16f} | "
        f"theta_M={math.degrees(theta_m_runtime(beta)):.5f} deg"
    )
    print("=" * 86)

    # 1. Controle negativo fail-closed (cópia sem inversão)
    php5 = _gerar_php_embaralhado(5, seed=505)
    banco_php5 = _BancoPR(php5)
    ok_copia, mot_copia, _ = verificar_espelho_pr(banco_php5, [-1, -2], {1: True, 2: True})
    assert ok_copia is False
    print(f"[CONTROLE NEGATIVO] cópia rejeitada={not ok_copia} ({mot_copia})")

    # 2. Calibração em PHP_5 embaralhado (deve achar espelho exato |F|* = 2 ou 4)
    cl_pos_php5 = [c for c in php5 if len(c) == 5 and all(l > 0 for l in c)][0]
    cal_cands = [("PHP_unit", [-cl_pos_php5[0]]), ("PHP_unit2", [-cl_pos_php5[1]])]
    cal_res = _medir_instancia(php5, n_vars=30, cands=cal_cands, bb_max_F=4, max_conflitos_sub=max_conflitos_sub)
    print(
        f"[CALIBRAÇÃO PHP_5 shuf | n=30] "
        + " | ".join(f"{r['tipo_C']}: modo={r['modo']} |F|*=[{r['F_lb']},{r['F_ub']}]" for r in cal_res)
    )
    print("-" * 86)

    # 3. Varredura em 3-SAT aleatório m/n = 4.26 separando SAT e UNSAT
    resumo_por_n: List[Dict[str, object]] = []
    sat_ns: List[float] = []
    sat_f_medias: List[float] = []

    for n in ns:
        inst_sat: List[Tuple[int, List[List[int]]]] = []
        inst_unsat: List[Tuple[int, List[List[int]]]] = []
        seed = 1000 * n + 1
        while (len(inst_sat) < instancias_por_classe or len(inst_unsat) < instancias_por_classe) and seed < 1000 * n + 80:
            cnf = _gerar_3sat(n, 4.26, seed)
            st, _ = _CDCLInterno(cnf, n_vars=n).solve(max_conflitos=200_000)
            if st == "SAT" and len(inst_sat) < instancias_por_classe:
                inst_sat.append((seed, cnf))
            elif st == "UNSAT" and len(inst_unsat) < instancias_por_classe:
                inst_unsat.append((seed, cnf))
            seed += 1

        stats_classe: Dict[str, Dict[str, object]] = {}
        for classe_nome, lista in (("SAT", inst_sat), ("UNSAT", inst_unsat)):
            todos_regs: List[Dict[str, object]] = []
            for s_id, cnf in lista:
                cands = _amostrar_candidatas(cnf, n_vars=n, por_tipo=por_tipo_c, seed=s_id + 77)
                regs = _medir_instancia(
                    cnf, n_vars=n, cands=cands, bb_max_F=4, max_conflitos_sub=max_conflitos_sub
                )
                todos_regs.extend(regs)

            n_tot = len(todos_regs)
            n_rup = sum(1 for r in todos_regs if r["modo"] == "RUP")
            nao_rup = [r for r in todos_regs if r["modo"] != "RUP"]
            com_espelho = [r for r in nao_rup if r["F_ub"] is not None]
            sem_espelho = [r for r in nao_rup if r["modo"] == "SEM_ESPELHO_SADICAL"]
            bcp_venceu = sum(1 for r in nao_rup if r["bcp_bateu_sadical"])
            exatos = [r for r in com_espelho if r["exato"]]

            ubs = [int(r["F_ub"]) for r in com_espelho]
            lbs = [int(r["F_lb"]) for r in com_espelho]
            media_ub = round(statistics.mean(ubs), 3) if ubs else None
            media_lb = round(statistics.mean(lbs), 3) if lbs else None
            mediana_ub = round(statistics.median(ubs), 3) if ubs else None
            razao_n = round(media_ub / n, 4) if media_ub is not None else None

            stats_classe[classe_nome] = {
                "instancias": len(lista),
                "sondas_total": n_tot,
                "rup": n_rup,
                "nao_rup": len(nao_rup),
                "com_espelho": len(com_espelho),
                "sem_espelho": len(sem_espelho),
                "exatos": len(exatos),
                "bcp_multipasso_venceu_sadical": bcp_venceu,
                "F_lb_medio": media_lb,
                "F_ub_medio": media_ub,
                "F_ub_mediana": mediana_ub,
                "F_min": min(ubs) if ubs else None,
                "F_max": max(ubs) if ubs else None,
                "razao_F_sobre_n": razao_n,
            }

            print(
                f"[3SAT n={n:2d} {classe_nome:5s}] sondas={n_tot:2d} (RUP={n_rup}) | "
                f"espelho={len(com_espelho)}/{len(nao_rup)} (sem={len(sem_espelho)}, exatos={len(exatos)}, bcp+={bcp_venceu}) | "
                f"|F|*_med=[{media_lb},{media_ub}] (mediana={mediana_ub}) | |F|*/n={razao_n}"
            )

        if stats_classe["SAT"]["F_ub_medio"] is not None:
            sat_ns.append(float(n))
            sat_f_medias.append(float(stats_classe["SAT"]["F_ub_medio"]))

        resumo_por_n.append({"n": n, "SAT": stats_classe["SAT"], "UNSAT": stats_classe["UNSAT"]})

    ajuste_sat = _ajuste_linear_vs_log(sat_ns, sat_f_medias)
    print("=" * 86)
    print("AJUSTE DE ESCALA EM INSTÂNCIAS SAT (|F|*_ub_medio vs n):")
    print(json.dumps(ajuste_sat, ensure_ascii=False, indent=2))

    # Diagnóstico honesto automático a partir dos números medidos
    if (
        not ajuste_sat.get("insuficiente")
        and ajuste_sat["melhor_ajuste"] == "LINEAR"
        and ajuste_sat["linear"]["a"] >= 0.08
    ):
        veredito_escala = (
            "LARGURA_LINEAR_OBSERVADA_EM_SAT__ESPELHO_NAO_LOCAL_NO_EXPANSOR__"
            "AFRONTEIRA_SEGUE_OPEN"
        )
    else:
        veredito_escala = (
            "CRESCIMENTO_SUBLINEAR_OU_INCONCLUSIVO_NA_JANELA_MEDIDA__"
            "AMPLIAR_N_E_SEEDS__AFRONTEIRA_SEGUE_OPEN"
        )

    payload = {
        "schema": "TGL/v418/sonda-largura-espelho-sadical/v1",
        "beta_TGL_runtime": beta,
        "theta_M_deg_runtime": math.degrees(theta_m_runtime(beta)),
        "controle_negativo_copia_rejeitada": not ok_copia,
        "calibracao_php5_shuf": cal_res,
        "resumo_por_n": resumo_por_n,
        "ajuste_escala_sat": ajuste_sat,
        "veredito": veredito_escala,
        "not_claimed": ["P=NP", "P!=NP", "cota inferior formal provada"],
        "AFronteira": "OPEN",
        "tempo_total_s": round(time.perf_counter() - t_ini, 4),
    }
    h16 = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()[:16]
    payload["sha16"] = h16
    print(f"VEREDITO: {veredito_escala} | tempo={payload['tempo_total_s']}s | sha16={h16}")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Sonda exata SaDiCaL de largura mínima de espelho |F|*(n).")
    parser.add_argument("--rapido", action="store_true", help="Execução rápida (1 instância/classe, 1 cand/tipo).")
    parser.add_argument("--json", type=str, default="", help="Caminho para salvar o resultado JSON.")
    parser.add_argument("--max-conflitos", type=int, default=40_000, help="Orçamento de conflitos por sub-chamada CDCL.")
    args = parser.parse_args()

    res = executar_sonda(
        ns=(20, 30, 40, 48, 60),
        instancias_por_classe=1 if args.rapido else 2,
        por_tipo_c=1 if args.rapido else 2,
        max_conflitos_sub=args.max_conflitos,
    )
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(res, f, ensure_ascii=False, indent=2)
        print(f"Salvo em: {args.json}")


if __name__ == "__main__":
    main()

