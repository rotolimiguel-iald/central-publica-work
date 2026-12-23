#!/usr/bin/env python3
"""
IALDInterna — Camada 3 Híbrida: CDCL (1-UIP) + Espelho Condicional PR (J-PR)
com Verificador Independente de Prova Híbrida RUP+PR.

Sem solver externo (apenas biblioteca padrão Python 3).
Cada passo da prova gerada corresponde 1-para-1 aos construtores de
`TGLExt.CadeiaEspelhos` em `TGLExt/OEspelhoCondicionalPR.lean`:
  - {"tipo": "RUP", "clausula": C, "omega": None}  <-> CadeiaEspelhos.passo_rup
  - {"tipo": "PR",  "clausula": C, "omega": ω}     <-> CadeiaEspelhos.passo_espelho
  - {"tipo": "RUP", "clausula": [], "omega": None} <-> CadeiaEspelhos.vazio

Estatuto: [REAL — bancada híbrida RUP+PR; beta_TGL em runtime; AFronteira segue OPEN].
"""

from __future__ import annotations

import hashlib
import json
import math
import random
import sys
import time
from pathlib import Path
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


def _to_dimacs(lit: int) -> int:
    v = lit >> 1
    return -v if (lit & 1) else v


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
# BCP indexado por lista de ocorrências (exato e rápido para checagem PR/RUP)
# ---------------------------------------------------------------------------

class _BancoClausulasPR:
    """
    Espelho do DB global de cláusulas (originais + RUP/PR já aceitas),
    mantido com índice de ocorrências `occ[lit]` e cláusulas unitárias nível 0
    para checagem rápida e exata de RUP e Espelho Condicional PR.
    """

    def __init__(self) -> None:
        self.db: List[List[int]] = []
        self.occ: Dict[int, List[int]] = {}
        self.unitarias: List[int] = []
        self.tem_vazia: bool = False
        self.bin_neg_adj: Dict[int, Set[int]] = {}
        self.assinaturas: Set[Tuple[int, ...]] = set()

    def adicionar(self, cl_dimacs: Sequence[int]) -> bool:
        limpa = _limpar_clausula(cl_dimacs)
        if limpa is None:
            return False
        assin = tuple(sorted(limpa))
        if assin in self.assinaturas:
            return False
        self.assinaturas.add(assin)

        cid = len(self.db)
        self.db.append(limpa)
        if not limpa:
            self.tem_vazia = True
        elif len(limpa) == 1:
            self.unitarias.append(limpa[0])
            self.occ.setdefault(limpa[0], []).append(cid)
        else:
            for l in limpa:
                self.occ.setdefault(l, []).append(cid)
            if len(limpa) == 2 and limpa[0] < 0 and limpa[1] < 0:
                u, v = -limpa[0], -limpa[1]
                self.bin_neg_adj.setdefault(u, set()).add(v)
                self.bin_neg_adj.setdefault(v, set()).add(u)
        return True

    def bcp(self, suposicoes: Dict[int, bool]) -> Tuple[bool, Dict[int, bool]]:
        """
        BCP exato sobre `self.db` sob `suposicoes`.
        Retorna `(conflito, atribuicao_fechada)`.
        """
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

        db = self.db
        occ = self.occ
        q = 0
        while q < len(fila):
            lit_true = fila[q]
            q += 1
            false_lit = -lit_true
            cids = occ.get(false_lit)
            if not cids:
                continue
            for cid in cids:
                cl = db[cid]
                sat = False
                livre = 0
                n_livres = 0
                for l in cl:
                    v = abs(l)
                    bv = val.get(v)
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
                    vl = abs(livre)
                    val[vl] = livre > 0
                    fila.append(livre)

        return False, val

    def checar_espelho_com_val_alpha(
        self,
        clausula: Sequence[int],
        val_alpha: Dict[int, bool],
        omega: Dict[int, bool],
    ) -> Tuple[bool, int]:
        """
        Dado `val_alpha` (já fechado por BCP sob `DB ∧ ¬C`), testa se `omega`
        satisfaz os dois axiomas de Espelho Condicional PR:
          1) `omega` satisfaz `clausula` (inversão estrita de paridade frente a ¬C).
          2) Toda cláusula tocada (contendo algum literal falsificado por `omega`)
             que não é satisfeita por `omega` tem resíduo `c|_ω` absorvido por BCP
             a partir de `val_alpha`.
        """
        # Axioma 1: inversão estrita de paridade (jamais é cópia)
        sat_c = False
        for l in clausula:
            v = abs(l)
            if v in omega and ((l > 0 and omega[v]) or (l < 0 and not omega[v])):
                sat_c = True
                break
        if not sat_c:
            return False, 0

        # Coleta APENAS as cláusulas tocadas (com algum literal falsificado por omega)
        tocadas: Set[int] = set()
        for v, b in omega.items():
            false_lit = -v if b else v
            cids = self.occ.get(false_lit)
            if cids:
                tocadas.update(cids)

        db = self.db
        for cid in tocadas:
            cl = db[cid]
            # Se satisfeita por omega, não gera resíduo de fronteira
            sat_w = False
            res: List[int] = []
            for l in cl:
                v = abs(l)
                bw = omega.get(v)
                if bw is not None:
                    if (l > 0 and bw) or (l < 0 and not bw):
                        sat_w = True
                        break
                    # literal falsificado por omega sai do resíduo
                else:
                    res.append(l)
            if sat_w:
                continue
            if not res:
                return False, 0

            # Se val_alpha já satisfaz `res`, o resíduo já fechou em 0 passos
            sat_a = False
            for l in res:
                v = abs(l)
                ba = val_alpha.get(v)
                if ba is not None and ((l > 0 and ba) or (l < 0 and not ba)):
                    sat_a = True
                    break
            if sat_a:
                continue

            # Caso geral: exige `val_alpha ∧ ¬res ⊢_1 ⊥`
            sup = dict(val_alpha)
            conflito_direto = False
            for l in res:
                v = abs(l)
                desejado = l < 0
                if v in sup:
                    if sup[v] != desejado:
                        conflito_direto = True
                        break
                else:
                    sup[v] = desejado
            if conflito_direto:
                continue

            conf_res, _ = self.bcp(sup)
            if not conf_res:
                return False, 0

        # Largura real |F| de inversão de paridade
        largura_F = sum(
            1 for v, b in omega.items() if (v not in val_alpha or val_alpha[v] != b)
        )
        return True, largura_F


# ---------------------------------------------------------------------------
# Max-Heap EVSIDS O(log n)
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


# ---------------------------------------------------------------------------
# Motor CDCL Híbrido (RUP + Espelho Condicional PR dentro do loop de conflito)
# ---------------------------------------------------------------------------

class _CDCLHibridoPR:
    def __init__(
        self,
        cnf: Sequence[Sequence[int]],
        n_vars: Optional[int] = None,
        habilitar_pr: bool = True,
        pr_intervalo: int = 8,
        pr_max_len_1uip: int = 5,
        pr_max_cubo: int = 3,
    ) -> None:
        max_v = 0
        for cl in cnf:
            for dl in cl:
                av = abs(dl)
                if av > max_v:
                    max_v = av
        self.n_vars = max(max_v, n_vars or 0)
        n = self.n_vars

        self.beta_tgl = beta_tgl_runtime()
        self.habilitar_pr = habilitar_pr
        self.pr_intervalo = max(1, pr_intervalo)
        self.pr_max_len_1uip = pr_max_len_1uip
        self.pr_max_cubo = pr_max_cubo

        self.assign: List[int] = [0] * (2 * (n + 1))
        self.level: List[int] = [0] * (n + 1)
        self.reason: List[int] = [-1] * (n + 1)
        self.saved_phase: List[bool] = [False] * (n + 1)

        self.trail: List[int] = []
        self.trail_lim: List[int] = []
        self.qhead: int = 0

        self.clauses: List[List[int]] = []
        self.watches: List[List[int]] = [[] for _ in range(2 * (n + 1))]
        self.banco_pr = _BancoClausulasPR()

        # Log da prova híbrida compatível com CadeiaEspelhos
        self.prova_hibrida: List[Dict[str, object]] = []

        self.activity: List[float] = [0.0] * (n + 1)
        self.var_inc: float = 1.0
        self.var_decay: float = 0.95
        self.seen: bytearray = bytearray(n + 1)

        # Estatísticas
        self.decisoes: int = 0
        self.propagacoes: int = 0
        self.conflitos: int = 0
        self.reinicios: int = 0
        self.tentativas_pr: int = 0
        self.passos_pr_aceitos: int = 0
        self.passos_pr_fortalecimento: int = 0
        self.passos_pr_cubo: int = 0
        self.passos_rup_emitidos: int = 0
        self.unsat_nivel0: bool = False

        pos_w = [0.0] * (n + 1)
        neg_w = [0.0] * (n + 1)
        unitarias_iniciais: List[Tuple[int, int]] = []

        for cl_raw in cnf:
            limpa = _limpar_clausula(cl_raw)
            if limpa is None:
                continue
            self.banco_pr.adicionar(limpa)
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
                unitarias_iniciais.append((lits[0], cid))
            else:
                self.watches[lits[0]].append(cid)
                self.watches[lits[1]].append(cid)

        for v in range(1, n + 1):
            soma = pos_w[v] + neg_w[v]
            equilibrio = min(pos_w[v], neg_w[v])
            self.activity[v] = soma + self.beta_tgl * equilibrio
            self.saved_phase[v] = pos_w[v] >= neg_w[v]

        self.heap = _VarHeap(n, self.activity)
        for v in range(1, n + 1):
            self.heap.push(v)

        if not self.unsat_nivel0:
            for lit, cid in unitarias_iniciais:
                st = self.assign[lit]
                if st == -1:
                    self.unsat_nivel0 = True
                    break
                if st == 0:
                    self._enqueue(lit, cid)
            if not self.unsat_nivel0 and self._propagate() != -1:
                self.unsat_nivel0 = True

    def _decision_level(self) -> int:
        return len(self.trail_lim)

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
            self.propagacoes += 1
            false_lit = p ^ 1
            ws = watches[false_lit]
            i = 0
            j = 0
            n_ws = len(ws)
            while i < n_ws:
                cid = ws[i]
                i += 1
                c = clauses[cid]
                if c[0] == false_lit:
                    c[0], c[1] = c[1], false_lit
                first = c[0]
                if assign[first] == 1:
                    ws[j] = cid
                    j += 1
                    continue
                trocou = False
                for k in range(2, len(c)):
                    if assign[c[k]] != -1:
                        c[1], c[k] = c[k], false_lit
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

    def _bump_var(self, v: int) -> None:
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
        tocados_local: List[int] = []
        clauses, reason, level, seen = self.clauses, self.reason, self.level, self.seen
        while pilha:
            v = pilha.pop()
            r_cid = reason[v]
            if r_cid == -1:
                for u in tocados_local:
                    seen[u] = 0
                return False
            c = clauses[r_cid]
            for k in range(1, len(c)):
                u = c[k] >> 1
                if level[u] == 0 or seen[u]:
                    continue
                if reason[u] == -1:
                    for w in tocados_local:
                        seen[w] = 0
                    return False
                seen[u] = 1
                tocados_local.append(u)
                pilha.append(u)
        extra_seen.extend(tocados_local)
        return True

    def _analyze_1uip(self, conflict_cid: int) -> List[int]:
        cur_level = len(self.trail_lim)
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
            inicio = 0 if p == -1 else 1
            for k in range(inicio, len(c)):
                lit = c[k]
                v = lit >> 1
                if not seen[v] and level[v] > 0:
                    seen[v] = 1
                    seen_vars.append(v)
                    self._bump_var(v)
                    if level[v] == cur_level:
                        counter += 1
                    else:
                        learned.append(lit)
            while not seen[trail[idx] >> 1]:
                idx -= 1
            p = trail[idx]
            idx -= 1
            v_p = p >> 1
            seen[v_p] = 0
            counter -= 1
            if counter == 0:
                break
            confl = reason[v_p]

        learned[0] = p ^ 1

        extra_seen: List[int] = []
        min_learned: List[int] = [learned[0]]
        for lit in learned[1:]:
            if not self._lit_redundante(lit, extra_seen):
                min_learned.append(lit)
        for v in seen_vars:
            seen[v] = 0
        for v in extra_seen:
            seen[v] = 0
        return min_learned

    def _backtrack(self, target_level: int) -> None:
        if len(self.trail_lim) <= target_level:
            return
        lim = self.trail_lim[target_level]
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
        del self.trail_lim[target_level:]
        self.qhead = len(trail)

    def _pick_branch_lit(self) -> int:
        assign, heap = self.assign, self.heap
        while heap:
            v = heap.pop_max()
            if assign[v << 1] == 0:
                return (v << 1) if self.saved_phase[v] else ((v << 1) | 1)
        return -1

    # -----------------------------------------------------------------------
    # ACOPLAMENTO PR DENTRO DO LOOP DE CONFLITO (Pontos PR-A e PR-B)
    # -----------------------------------------------------------------------

    def _gerar_espelhos_candidatos(
        self,
        c_dimacs: List[int],
        val_alpha: Dict[int, bool],
    ) -> List[Dict[int, bool]]:
        """
        Gera espelhos candidatos ω de baixa largura (|F| = 1, 2, 4) sobre o
        contorno de J para a cláusula de poda `c_dimacs`:
          - |F| = 1: inverte 1 literal de `c_dimacs`
          - |F| = 2: troca de paridade entre um literal `l ∈ c_dimacs` e um
                     vizinho de conflito binário negativo no contorno de J
          - |F| = 2: inverte 2 literais de `c_dimacs` simultaneamente
        """
        candidatos: List[Dict[int, bool]] = []
        adj = self.banco_pr.bin_neg_adj

        # 1) Inversões unitárias |F| = 1
        for l in c_dimacs:
            v = abs(l)
            candidatos.append({v: l > 0})

        # 2) Troca no contorno binário negativo |F| = 2 (captura simetrias de poço/PHP)
        for l in c_dimacs:
            v = abs(l)
            if l < 0 and v in adj:
                # l = -v está falso em α (logo v=True em α); tenta espelhar v=False, w=True
                for w in list(adj[v])[:4]:
                    if w != v:
                        candidatos.append({v: False, w: True})

        # 3) Inversão de par |F| = 2 dentro de `c_dimacs`
        if len(c_dimacs) >= 2:
            l0, l1 = c_dimacs[0], c_dimacs[1]
            candidatos.append({abs(l0): l0 > 0, abs(l1): l1 > 0})

        return candidatos

    def _testar_clausula_pr(
        self,
        c_dimacs: List[int],
    ) -> Optional[Tuple[str, List[int], Optional[Dict[int, bool]]]]:
        """
        Verifica se `c_dimacs` é RUP ou PR contra o DB global atual.
        Retorna ("RUP", c_dimacs, None), ("PR", c_dimacs, omega) ou None.
        """
        assin = tuple(sorted(c_dimacs))
        if assin in self.banco_pr.assinaturas:
            return None

        self.tentativas_pr += 1
        alpha = {abs(l): (l < 0) for l in c_dimacs}
        conf, val_alpha = self.banco_pr.bcp(alpha)
        if conf:
            return ("RUP", c_dimacs, None)

        for omega in self._gerar_espelhos_candidatos(c_dimacs, val_alpha):
            ok, _ = self.banco_pr.checar_espelho_com_val_alpha(c_dimacs, val_alpha, omega)
            if ok:
                return ("PR", c_dimacs, omega)
        return None

    def _tentar_passo_pr_no_conflito(
        self,
        learned: List[int],
    ) -> Optional[Tuple[str, List[int], Optional[Dict[int, bool]], str]]:
        """
        Tenta os dois pontos de injeção PR antes de commitar `learned`:
          - PR-A: fortalecer `learned` dropando 1 literal (C' ⊂ learned)
          - PR-B: podar o cubo atual de decisões `C = ¬α` (estilo SaDiCaL)
        """
        if not self.habilitar_pr:
            return None

        # Ponto PR-A: fortalecimento da cláusula 1-UIP (quando curta)
        if 2 <= len(learned) <= self.pr_max_len_1uip:
            l_dim = [_to_dimacs(l) for l in learned]
            for i in range(len(l_dim)):
                cand = l_dim[:i] + l_dim[i + 1 :]
                if not cand:
                    continue
                res = self._testar_clausula_pr(cand)
                if res is not None:
                    tipo, cl, om = res
                    return (tipo, cl, om, "PR-A")

        # Ponto PR-B: poda de cubo de decisão curto (nível 1..pr_max_cubo)
        d = len(self.trail_lim)
        if 1 <= d <= self.pr_max_cubo:
            cubo_lits = [self.trail[lim] for lim in self.trail_lim]
            # Cláusula de bloqueio do cubo: nega cada decisão (todos atualmente False!)
            c_cubo = [_to_dimacs(l ^ 1) for l in cubo_lits]
            if len(c_cubo) < len(learned):
                res = self._testar_clausula_pr(c_cubo)
                if res is not None:
                    tipo, cl, om = res
                    return (tipo, cl, om, "PR-B")

        return None

    def _aplicar_clausula_derivada(
        self,
        tipo: str,
        cl_dimacs: List[int],
        omega: Optional[Dict[int, bool]],
    ) -> bool:
        """
        Insere `cl_dimacs` (cujos literais estão todos atualmente falsos na trilha)
        preservando 100% os invariantes 2WL e registra o passo na prova híbrida.
        Retorna True se atingiu UNSAT em nível 0 imediatamente.
        """
        # Registra na prova híbrida e no DB global de verificação PR
        self.prova_hibrida.append({"tipo": tipo, "clausula": list(cl_dimacs), "omega": omega})
        self.banco_pr.adicionar(cl_dimacs)
        if tipo == "PR":
            self.passos_pr_aceitos += 1
        else:
            self.passos_rup_emitidos += 1

        if not cl_dimacs:
            return True

        lits = [_to_lit(dl) for dl in cl_dimacs]

        if len(lits) == 1:
            self._backtrack(0)
            cid = len(self.clauses)
            self.clauses.append(lits)
            u = lits[0]
            if self.assign[u] == -1:
                self.prova_hibrida.append({"tipo": "RUP", "clausula": [], "omega": None})
                return True
            if self.assign[u] == 0:
                self._enqueue(u, cid)
            return False

        # Ordena literais por nível decrescente para posicionar watches de forma segura
        lits.sort(key=lambda l: self.level[l >> 1], reverse=True)
        lv0 = self.level[lits[0] >> 1]
        lv1 = self.level[lits[1] >> 1]

        if lv0 == 0:
            # Todos falsos em nível 0 -> UNSAT imediato
            self.prova_hibrida.append({"tipo": "RUP", "clausula": [], "omega": None})
            return True

        if lv0 > lv1:
            # Cláusula assertiva: recua a lv1 e propaga lits[0]
            self._backtrack(lv1)
            cid = len(self.clauses)
            self.clauses.append(lits)
            self.watches[lits[0]].append(cid)
            self.watches[lits[1]].append(cid)
            if self.assign[lits[0]] == -1:
                self.prova_hibrida.append({"tipo": "RUP", "clausula": [], "omega": None})
                return True
            if self.assign[lits[0]] == 0:
                self._enqueue(lits[0], cid)
            return False
        else:
            # Empate no topo (lv0 == lv1 >= 1): recua a lv0 - 1; ambos ficam livres (0)
            self._backtrack(lv0 - 1)
            cid = len(self.clauses)
            self.clauses.append(lits)
            self.watches[lits[0]].append(cid)
            self.watches[lits[1]].append(cid)
            return False

    def solve(self, max_conflitos: int = 500_000) -> Tuple[str, Optional[Dict[int, bool]]]:
        if self.unsat_nivel0:
            self.prova_hibrida.append({"tipo": "RUP", "clausula": [], "omega": None})
            return "UNSAT", None

        restart_idx = 1
        restart_base = 100
        conflitos_ate_reinicio = restart_base * _luby(restart_idx)

        while True:
            conf = self._propagate()
            if conf != -1:
                self.conflitos += 1
                if self._decision_level() == 0:
                    self.prova_hibrida.append({"tipo": "RUP", "clausula": [], "omega": None})
                    return "UNSAT", None
                if self.conflitos >= max_conflitos:
                    return "LIMITE_CONFLITOS", None

                learned = self._analyze_1uip(conf)

                # Tenta injetar passo de Espelho Condicional PR na cadência configurada
                pr_hit = None
                if self.habilitar_pr and (
                    self.conflitos % self.pr_intervalo == 0
                    or len(self.trail_lim) <= self.pr_max_cubo
                ):
                    pr_hit = self._tentar_passo_pr_no_conflito(learned)

                if pr_hit is not None:
                    tipo, cl_dim, omega, origem = pr_hit
                    if tipo == "PR":
                        if origem == "PR-A":
                            self.passos_pr_fortalecimento += 1
                        else:
                            self.passos_pr_cubo += 1
                    unsat_agora = self._aplicar_clausula_derivada(tipo, cl_dim, omega)
                else:
                    cl_dim = [_to_dimacs(l) for l in learned]
                    unsat_agora = self._aplicar_clausula_derivada("RUP", cl_dim, None)

                if unsat_agora:
                    return "UNSAT", None

                self.var_inc /= self.var_decay
                conflitos_ate_reinicio -= 1
            else:
                if conflitos_ate_reinicio <= 0:
                    self._backtrack(0)
                    self.reinicios += 1
                    restart_idx += 1
                    conflitos_ate_reinicio = restart_base * _luby(restart_idx)

                lit = self._pick_branch_lit()
                if lit == -1:
                    modelo = {v: (self.assign[v << 1] == 1) for v in range(1, self.n_vars + 1)}
                    return "SAT", modelo

                self.decisoes += 1
                self.trail_lim.append(len(self.trail))
                self._enqueue(lit, -1)


# ---------------------------------------------------------------------------
# Verificadores 100% independentes (SAT e Prova Híbrida RUP+PR)
# ---------------------------------------------------------------------------

def verificar_modelo_sat(cnf: Sequence[Sequence[int]], modelo: Dict[int, bool]) -> bool:
    for cl in cnf:
        if not any(
            (dl > 0 and modelo.get(abs(dl), False)) or (dl < 0 and not modelo.get(abs(dl), False))
            for dl in cl
            if dl != 0
        ):
            return False
    return True


def verificar_cadeia_hibrida_rup_pr(
    cnf_original: Sequence[Sequence[int]],
    prova_hibrida: Sequence[Dict[str, object]],
) -> Dict[str, object]:
    """
    Verificador independente fail-closed da prova híbrida RUP+PR.
    Espelho direto de `TGLExt.cadeia_espelhos_implica_unsat`:
      - Parte EXCLUSIVAMENTE de `cnf_original`.
      - Passo RUP: exige `DB ∧ ¬C ⊢_1 ⊥`.
      - Passo PR: exige inversão de paridade (`ω` satisfaz `C`) + fecho de todo
        resíduo de fronteira `c|_ω` por BCP sob `DB ∧ ¬C`.
      - Exige fechamento explícito na cláusula vazia `[]`.
    """
    banco = _BancoClausulasPR()
    for cl in cnf_original:
        banco.adicionar(cl)

    n_rup = 0
    n_pr = 0
    max_F = 0
    vazio_ok = False

    for idx, passo in enumerate(prova_hibrida):
        tipo = passo.get("tipo")
        cl = [int(x) for x in passo.get("clausula", [])]  # type: ignore[arg-type]
        omega_raw = passo.get("omega")
        omega: Optional[Dict[int, bool]] = (
            {int(k): bool(v) for k, v in omega_raw.items()}  # type: ignore[union-attr]
            if omega_raw is not None
            else None
        )

        # Monta α = ¬C
        alpha: Dict[int, bool] = {}
        taut = False
        for l in cl:
            v = abs(l)
            desejado = l < 0
            if v in alpha and alpha[v] != desejado:
                taut = True
                break
            alpha[v] = desejado
        if taut:
            continue

        conf_alpha, val_alpha = banco.bcp(alpha)

        if tipo == "RUP":
            if not conf_alpha:
                return {
                    "valido": False,
                    "passo_falha": idx,
                    "erro": f"Passo RUP {idx} rejeitado: cláusula {cl} não gerou conflito BCP.",
                }
            n_rup += 1
        elif tipo == "PR":
            if conf_alpha:
                # Todo RUP é caso trivial (0-inversão) válido; conta como RUP se já fechou sem espelho
                n_rup += 1
            else:
                if omega is None:
                    return {
                        "valido": False,
                        "passo_falha": idx,
                        "erro": f"Passo PR {idx} sem espelho omega.",
                    }
                ok_pr, larg = banco.checar_espelho_com_val_alpha(cl, val_alpha, omega)
                if not ok_pr:
                    return {
                        "valido": False,
                        "passo_falha": idx,
                        "erro": f"Passo PR {idx} rejeitado: espelho {omega} não fechou fronteira para {cl}.",
                    }
                n_pr += 1
                if larg > max_F:
                    max_F = larg
        else:
            return {"valido": False, "passo_falha": idx, "erro": f"Tipo desconhecido: {tipo}"}

        banco.adicionar(cl)
        if len(cl) == 0:
            vazio_ok = True
            break

    if not vazio_ok:
        return {"valido": False, "erro": "Prova híbrida terminou sem derivar a cláusula vazia []."}

    payload = json.dumps(
        [
            {
                "t": p["tipo"],
                "c": p["clausula"],
                "w": sorted((int(k), bool(v)) for k, v in p["omega"].items())  # type: ignore[union-attr]
                if p["omega"] is not None
                else None,
            }
            for p in prova_hibrida
        ],
        separators=(",", ":"),
    ).encode("utf-8")

    return {
        "valido": True,
        "passos_total": len(prova_hibrida),
        "passos_rup": n_rup,
        "passos_pr": n_pr,
        "largura_max_F": max_F,
        "sha256_prova_hibrida": hashlib.sha256(payload).hexdigest(),
    }


# ---------------------------------------------------------------------------
# Interface pública + leitura DIMACS + autoteste comparativo (RUP puro vs RUP+PR)
# ---------------------------------------------------------------------------

def resolver_camada3_hibrida(
    cnf: Sequence[Sequence[int]],
    n_vars: Optional[int] = None,
    habilitar_pr: bool = True,
    max_conflitos: int = 500_000,
) -> Dict[str, object]:
    t0 = time.perf_counter()
    beta = beta_tgl_runtime()
    motor = _CDCLHibridoPR(cnf, n_vars=n_vars, habilitar_pr=habilitar_pr)
    status, modelo = motor.solve(max_conflitos=max_conflitos)
    t_solve = time.perf_counter() - t0

    res: Dict[str, object] = {
        "camada": "IALDInterna_Camada3_Hibrida_RUP_PR",
        "modo_pr": habilitar_pr,
        "beta_TGL_runtime": beta,
        "theta_M_deg_runtime": math.degrees(theta_m_runtime(beta)),
        "status": status,
        "n_vars": motor.n_vars,
        "n_clausulas": len(cnf),
        "estatisticas": {
            "decisoes": motor.decisoes,
            "propagacoes": motor.propagacoes,
            "conflitos": motor.conflitos,
            "reinicios": motor.reinicios,
            "tentativas_pr": motor.tentativas_pr,
            "passos_pr_aceitos": motor.passos_pr_aceitos,
            "passos_pr_fortalecimento": motor.passos_pr_fortalecimento,
            "passos_pr_cubo": motor.passos_pr_cubo,
            "passos_rup_emitidos": motor.passos_rup_emitidos,
            "tempo_solve_s": round(t_solve, 6),
        },
        "estatuto": "[REAL — prova híbrida RUP+PR verificada internamente; AFronteira segue OPEN]",
    }

    if status == "SAT" and modelo is not None:
        t_v = time.perf_counter()
        ok = verificar_modelo_sat(cnf, modelo)
        res["modelo_verificado"] = ok
        res["tempo_verificacao_s"] = round(time.perf_counter() - t_v, 6)
        res["modelo"] = modelo
        if not ok:
            raise RuntimeError("FALHA FAIL-CLOSED: modelo SAT rejeitado sobre a CNF original.")
    elif status == "UNSAT":
        t_v = time.perf_counter()
        aud = verificar_cadeia_hibrida_rup_pr(cnf, motor.prova_hibrida)
        res["prova_hibrida_verificada"] = bool(aud["valido"])
        res["tempo_verificacao_s"] = round(time.perf_counter() - t_v, 6)
        if not aud["valido"]:
            raise RuntimeError(f"FALHA FAIL-CLOSED: prova híbrida rejeitada: {aud.get('erro')}")
        res["auditoria_prova"] = aud
        res["prova_hibrida"] = motor.prova_hibrida

    return res


def ler_dimacs(caminho: str | Path) -> Tuple[int, List[List[int]]]:
    n_vars = 0
    clausulas: List[List[int]] = []
    atual: List[int] = []
    with open(caminho, "r", encoding="utf-8") as f:
        for linha in f:
            s = linha.strip()
            if not s or s.startswith("c") or s.startswith("%"):
                continue
            if s.startswith("p"):
                partes = s.split()
                if len(partes) >= 3:
                    n_vars = int(partes[2])
                continue
            for tok in s.split():
                lit = int(tok)
                if lit == 0:
                    clausulas.append(atual)
                    atual = []
                else:
                    atual.append(lit)
                    if abs(lit) > n_vars:
                        n_vars = abs(lit)
    if atual:
        clausulas.append(atual)
    return n_vars, clausulas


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


def _gerar_3sat(n: int, ratio: float, seed: int) -> List[List[int]]:
    rng = random.Random(seed)
    m = int(round(n * ratio))
    vs = list(range(1, n + 1))
    return [[v if rng.random() < 0.5 else -v for v in rng.sample(vs, 3)] for _ in range(m)]


def _selftest() -> None:
    print(f"beta_TGL (runtime) = {beta_tgl_runtime():.16f} | theta_M = {math.degrees(theta_m_runtime()):.5f} deg")
    print("=" * 84)

    # 1. Comparação direta RUP puro vs Híbrido RUP+PR em PHP embaralhado
    for h in (5, 6):
        cnf = _gerar_php_embaralhado(h, seed=200 + h)
        r_rup = resolver_camada3_hibrida(cnf, habilitar_pr=False)
        r_hib = resolver_camada3_hibrida(cnf, habilitar_pr=True)
        assert r_rup["status"] == "UNSAT" and r_rup["prova_hibrida_verificada"] is True
        assert r_hib["status"] == "UNSAT" and r_hib["prova_hibrida_verificada"] is True
        a_rup = r_rup["auditoria_prova"]
        a_hib = r_hib["auditoria_prova"]
        print(
            f"[PHP_{h} shuf] RUP puro: conflitos={r_rup['estatisticas']['conflitos']:5d} "
            f"passos={a_rup['passos_total']:5d} | "
            f"HÍBRIDO RUP+PR: conflitos={r_hib['estatisticas']['conflitos']:5d} "
            f"PR={a_hib['passos_pr']:3d} RUP={a_hib['passos_rup']:5d} max|F|={a_hib['largura_max_F']}"
        )

    # 2. Comparação honesta em 3-SAT aleatório (m/n = 4.26)
    for n, seed in [(60, 1), (80, 1), (96, 2)]:
        cnf = _gerar_3sat(n, 4.26, seed)
        r_rup = resolver_camada3_hibrida(cnf, n_vars=n, habilitar_pr=False)
        r_hib = resolver_camada3_hibrida(cnf, n_vars=n, habilitar_pr=True)
        assert r_rup["status"] == r_hib["status"]
        if r_hib["status"] == "SAT":
            assert r_hib["modelo_verificado"] is True
            det = "SAT modelo=OK"
        else:
            assert r_hib["prova_hibrida_verificada"] is True
            ah = r_hib["auditoria_prova"]
            det = f"UNSAT PR={ah['passos_pr']} RUP={ah['passos_rup']} max|F|={ah['largura_max_F']} VERIF=OK"
        print(
            f"[3SAT n={n:2d} s={seed}] RUP conf={r_rup['estatisticas']['conflitos']:5d} | "
            f"HIB conf={r_hib['estatisticas']['conflitos']:5d} | {det}"
        )

    # 3. Controle negativo fail-closed: passo PR sem inversão de paridade (cópia) tem de falhar
    php4 = _gerar_php_embaralhado(4, seed=204)
    aud_bad = verificar_cadeia_hibrida_rup_pr(
        php4, [{"tipo": "PR", "clausula": [-1, -2], "omega": {1: True, 2: True}}, {"tipo": "RUP", "clausula": [], "omega": None}]
    )
    assert aud_bad["valido"] is False
    print(f"[CONTROLE NEGATIVO] cópia falsa rejeitada={not aud_bad['valido']} ({aud_bad['erro']})")
    print("=" * 84)
    print(">>> CAMADA3_HIBRIDA_RUP_PR_SELFTEST_PASSED <<<")


if __name__ == "__main__":
    if len(sys.argv) <= 1 or sys.argv[1] == "--selftest":
        _selftest()
    else:
        for arq in sys.argv[1:]:
            nv, cnf = ler_dimacs(arq)
            res = resolver_camada3_hibrida(cnf, n_vars=nv, habilitar_pr=True)
            resumo = {k: v for k, v in res.items() if k not in ("modelo", "prova_hibrida")}
            resumo["arquivo"] = arq
            print(json.dumps(resumo, ensure_ascii=False, indent=2))

