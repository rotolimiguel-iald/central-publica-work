#!/usr/bin/env python3
"""
IALDInterna — Camada 3 autocontida: CDCL (1-UIP) + Emissor/Verificador DAG-RUP.

Sem solver externo (apenas biblioteca padrão Python 3).
Destinada a acoplar-se ao fluxo de JTomitaNoZero / IALDInterna para fechar os
pontos de parede UNSAT com certificado DAG-RUP verificado independentemente.

Estatuto: [REAL — bancada interna; AFronteira segue OPEN; beta_TGL em runtime].
"""

from __future__ import annotations

import hashlib
import json
import math
import random
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

# Constante de estrutura fina CODATA 2018 (INPUT [KNOWN]); beta_TGL nunca é literal.
SEALED_CODATA_ALPHA: float = 7.2973525693e-3


def beta_tgl_runtime() -> float:
    """Calcula beta_TGL = alpha * sqrt(e) em runtime."""
    return SEALED_CODATA_ALPHA * math.sqrt(math.e)


def theta_m_runtime(beta: Optional[float] = None) -> float:
    """Calcula theta_M = arcsin(sqrt(beta_TGL)) em radianos em runtime."""
    b = beta_tgl_runtime() if beta is None else beta
    return math.asin(math.sqrt(b))


# ---------------------------------------------------------------------------
# Conversão interna de literais: +v -> 2*v, -v -> 2*v + 1 (negação: lit ^ 1)
# ---------------------------------------------------------------------------

def _to_lit(dimacs_lit: int) -> int:
    return (dimacs_lit << 1) if dimacs_lit > 0 else ((-dimacs_lit) << 1) | 1


def _to_dimacs(lit: int) -> int:
    v = lit >> 1
    return -v if (lit & 1) else v


def _limpar_clausula(cl: Sequence[int]) -> Optional[List[int]]:
    """Remove duplicatas; retorna None se a cláusula for tautológica (x e -x)."""
    vistos = set()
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
    """Sequência de Luby (1-indexada): 1, 1, 2, 1, 1, 2, 4, ..."""
    k = 1
    while (1 << k) - 1 < i:
        k += 1
    if i == (1 << k) - 1:
        return 1 << (k - 1)
    return _luby(i - (1 << (k - 1)) + 1)


# ---------------------------------------------------------------------------
# Fila de prioridade indexada (Max-Heap) para EVSIDS O(log n)
# ---------------------------------------------------------------------------

class _VarHeap:
    def __init__(self, n_vars: int, activity: List[float]) -> None:
        self.activity = activity
        self.heap: List[int] = []
        self.pos: List[int] = [-1] * (n_vars + 1)

    def _sift_up(self, idx: int) -> None:
        heap = self.heap
        pos = self.pos
        act = self.activity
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
        heap = self.heap
        pos = self.pos
        act = self.activity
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
        heap = self.heap
        pos = self.pos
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
# Motor CDCL autocontido (Camada 3 da IALDInterna)
# ---------------------------------------------------------------------------

class _CDCLMotor:
    def __init__(self, cnf: Sequence[Sequence[int]], n_vars: Optional[int] = None) -> None:
        max_v = 0
        for cl in cnf:
            for dl in cl:
                av = abs(dl)
                if av > max_v:
                    max_v = av
        self.n_vars = max(max_v, n_vars or 0)
        n = self.n_vars

        self.beta_tgl = beta_tgl_runtime()
        self.assign: List[int] = [0] * (2 * (n + 1))  # 0=livre, 1=True, -1=False
        self.level: List[int] = [0] * (n + 1)
        self.reason: List[int] = [-1] * (n + 1)
        self.saved_phase: List[bool] = [False] * (n + 1)

        self.trail: List[int] = []
        self.trail_lim: List[int] = []
        self.qhead: int = 0

        self.clauses: List[List[int]] = []
        self.watches: List[List[int]] = [[] for _ in range(2 * (n + 1))]
        self.proof_rup: List[List[int]] = []  # Cláusulas derivadas em DIMACS

        # Atividades EVSIDS semeadas pelo contorno relativo de J (Jeroslow-Wang + beta_TGL)
        self.activity: List[float] = [0.0] * (n + 1)
        self.var_inc: float = 1.0
        self.var_decay: float = 0.95

        self.seen: bytearray = bytearray(n + 1)
        self.decisoes: int = 0
        self.propagacoes: int = 0
        self.conflitos: int = 0
        self.reinicios: int = 0
        self.unsat_nivel0: bool = False

        # Pré-processamento: registra todas as cláusulas len>=2 em 2WL antes de propagar nível 0
        pos_w = [0.0] * (n + 1)
        neg_w = [0.0] * (n + 1)
        unitarias_iniciais: List[Tuple[int, int]] = []

        for cl_raw in cnf:
            limpa = _limpar_clausula(cl_raw)
            if limpa is None:
                continue  # tautologia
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

        # Inicializa atividades (contorno de J + polaridade balanceada por beta_TGL)
        for v in range(1, n + 1):
            soma = pos_w[v] + neg_w[v]
            equilibrio = min(pos_w[v], neg_w[v])
            self.activity[v] = soma + self.beta_tgl * equilibrio
            self.saved_phase[v] = pos_w[v] >= neg_w[v]

        self.heap = _VarHeap(n, self.activity)
        for v in range(1, n + 1):
            self.heap.push(v)

        # Enfileira unitárias iniciais e fecha nível 0
        if not self.unsat_nivel0:
            for lit, cid in unitarias_iniciais:
                st = self.assign[lit]
                if st == -1:
                    self.unsat_nivel0 = True
                    break
                if st == 0:
                    self._enqueue(lit, cid)
            if not self.unsat_nivel0:
                if self._propagate() != -1:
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
        """Propagação unitária 2WL. Retorna cid do conflito ou -1."""
        assign = self.assign
        clauses = self.clauses
        watches = self.watches
        trail = self.trail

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

                # Tenta encontrar novo literal não-falso para vigiar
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
                    # Conflito: preserva os watches restantes intactos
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
            act = self.activity
            for i in range(1, self.n_vars + 1):
                act[i] *= 1e-100
            self.var_inc *= 1e-100
        self.heap.increase_key(v)

    def _lit_redundante(self, lit: int, extra_seen: List[int]) -> bool:
        """Minimização recursiva Sörensson–Biere (preserva propriedade RUP)."""
        v0 = lit >> 1
        if self.reason[v0] == -1:
            return False

        pilha = [v0]
        tocados_local: List[int] = []
        clauses = self.clauses
        reason = self.reason
        level = self.level
        seen = self.seen

        while pilha:
            v = pilha.pop()
            r_cid = reason[v]
            if r_cid == -1:
                for u in tocados_local:
                    seen[u] = 0
                return False
            c = clauses[r_cid]
            # c[0] é o literal propagado verdadeiro; c[1:] são os antecedentes falsos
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

    def _analyze_1uip(self, conflict_cid: int) -> Tuple[List[int], int]:
        """Análise de conflito 1-UIP com minimização. Retorna (clausula_aprendida, bt_level)."""
        cur_level = len(self.trail_lim)
        seen = self.seen
        level = self.level
        reason = self.reason
        clauses = self.clauses
        trail = self.trail

        learned: List[int] = [0]  # slot 0 reservado ao literal 1-UIP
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

        # Minimização recursiva (mantém RUP intacto)
        extra_seen: List[int] = []
        min_learned: List[int] = [learned[0]]
        for lit in learned[1:]:
            if not self._lit_redundante(lit, extra_seen):
                min_learned.append(lit)
        learned = min_learned

        # Limpa marcações
        for v in seen_vars:
            seen[v] = 0
        for v in extra_seen:
            seen[v] = 0

        # Seleciona bt_level e posiciona o literal de maior nível em learned[1]
        if len(learned) == 1:
            bt_level = 0
        else:
            max_i = 1
            max_lv = level[learned[1] >> 1]
            for i in range(2, len(learned)):
                lv = level[learned[i] >> 1]
                if lv > max_lv:
                    max_lv = lv
                    max_i = i
            if max_i != 1:
                learned[1], learned[max_i] = learned[max_i], learned[1]
            bt_level = max_lv

        return learned, bt_level

    def _backtrack(self, target_level: int) -> None:
        if len(self.trail_lim) <= target_level:
            return
        lim = self.trail_lim[target_level]
        assign = self.assign
        reason = self.reason
        saved_phase = self.saved_phase
        trail = self.trail
        heap = self.heap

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
        assign = self.assign
        heap = self.heap
        while heap:
            v = heap.pop_max()
            if assign[v << 1] == 0:
                return (v << 1) if self.saved_phase[v] else ((v << 1) | 1)
        return -1

    def solve(self, max_conflitos: int = 500_000) -> Tuple[str, Optional[Dict[int, bool]]]:
        if self.unsat_nivel0:
            self.proof_rup.append([])
            return "UNSAT", None

        restart_idx = 1
        restart_base = 100
        conflitos_ate_reinicio = restart_base * _luby(restart_idx)

        while True:
            conf = self._propagate()
            if conf != -1:
                self.conflitos += 1
                if self._decision_level() == 0:
                    self.proof_rup.append([])
                    return "UNSAT", None
                if self.conflitos >= max_conflitos:
                    return "LIMITE_CONFLITOS", None

                learned, bt_level = self._analyze_1uip(conf)
                self._backtrack(bt_level)

                cid = len(self.clauses)
                self.clauses.append(learned)
                self.proof_rup.append([_to_dimacs(l) for l in learned])

                if len(learned) >= 2:
                    self.watches[learned[0]].append(cid)
                    self.watches[learned[1]].append(cid)
                self._enqueue(learned[0], cid)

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
# Verificadores independentes (SAT e DAG-RUP) + extração do DAG ativo mínimo
# ---------------------------------------------------------------------------

def verificar_modelo_sat(cnf: Sequence[Sequence[int]], modelo: Dict[int, bool]) -> bool:
    """Confere independentemente se o Nome `modelo` satisfaz todas as cláusulas."""
    for cl in cnf:
        sat = False
        for dl in cl:
            if dl == 0:
                continue
            v = abs(dl)
            val = modelo.get(v, False)
            if (dl > 0 and val) or (dl < 0 and not val):
                sat = True
                break
        if not sat:
            return False
    return True


def verificar_e_extrair_dag_rup(
    cnf: Sequence[Sequence[int]],
    prova_rup: Sequence[Sequence[int]],
    extrair_dag_minimo: bool = True,
) -> Dict[str, object]:
    """
    Verificador RUP totalmente independente do solver + extrator do DAG ativo.

    Recebe apenas `cnf` original e a lista `prova_rup` de cláusulas derivadas.
    Cada cláusula C é aceita estritamente se `DB U {~l : l in C}` gera conflito
    por propagação unitária (BCP). Ao final, exige derivação da cláusula vazia [].
    """
    max_v = 0
    for cl in cnf:
        for dl in cl:
            av = abs(dl)
            if av > max_v:
                max_v = av
    for cl in prova_rup:
        for dl in cl:
            av = abs(dl)
            if av > max_v:
                max_v = av

    assign: List[int] = [0] * (2 * (max_v + 1))
    reason: List[int] = [-1] * (max_v + 1)
    trail: List[int] = []
    qhead: int = 0

    clauses: List[List[int]] = []
    watches: List[List[int]] = [[] for _ in range(2 * (max_v + 1))]
    n_orig_total = 0

    # Mapa do DAG: cid -> (clausula_dimacs, antecedentes_cids, e_original)
    dag_meta: Dict[int, Tuple[List[int], List[int], bool]] = {}

    def enq(lit: int, r_cid: int) -> None:
        assign[lit] = 1
        assign[lit ^ 1] = -1
        reason[lit >> 1] = r_cid
        trail.append(lit)

    def prop() -> int:
        nonlocal qhead
        while qhead < len(trail):
            p = trail[qhead]
            qhead += 1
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
                    qhead = len(trail)
                    return cid
                else:
                    enq(first, cid)
            del ws[j:]
        return -1

    def coletar_antecedentes(conf_cid: int) -> List[int]:
        """Coleta o conjunto exato de cids que causaram o conflito `conf_cid`."""
        deps_set = {conf_cid}
        pilha = list(clauses[conf_cid])
        vars_visitadas = set()
        while pilha:
            lit = pilha.pop()
            v = lit >> 1
            if v in vars_visitadas:
                continue
            vars_visitadas.add(v)
            r_cid = reason[v]
            if r_cid != -1:
                deps_set.add(r_cid)
                for q in clauses[r_cid]:
                    if (q >> 1) not in vars_visitadas:
                        pilha.append(q)
        return sorted(deps_set)

    def desfazer_ate(marca: int) -> None:
        nonlocal qhead
        while len(trail) > marca:
            lit = trail.pop()
            assign[lit] = 0
            assign[lit ^ 1] = 0
            reason[lit >> 1] = -1
        qhead = len(trail)

    # 1. Carrega apenas as cláusulas originais
    conf_nivel0 = -1
    unit_orig: List[Tuple[int, int]] = []
    for cl_raw in cnf:
        limpa = _limpar_clausula(cl_raw)
        if limpa is None:
            continue
        cid = len(clauses)
        lits = [_to_lit(dl) for dl in limpa]
        clauses.append(lits)
        dag_meta[cid] = (list(limpa), [], True)
        n_orig_total += 1
        if not lits:
            if conf_nivel0 == -1:
                conf_nivel0 = cid
        elif len(lits) == 1:
            unit_orig.append((lits[0], cid))
        else:
            watches[lits[0]].append(cid)
            watches[lits[1]].append(cid)

    if conf_nivel0 == -1:
        for lit, cid in unit_orig:
            if assign[lit] == -1:
                conf_nivel0 = cid
                break
            if assign[lit] == 0:
                enq(lit, cid)
        if conf_nivel0 == -1:
            conf_nivel0 = prop()

    # 2. Verifica cada cláusula derivada da prova RUP
    vazio_alcancado = (conf_nivel0 != -1)
    cid_vazio_final = conf_nivel0

    for passo_idx, cl_raw in enumerate(prova_rup):
        limpa = _limpar_clausula(cl_raw)
        if limpa is None:
            continue  # tautologia é trivialmente RUP

        if not limpa:
            if conf_nivel0 != -1:
                vazio_alcancado = True
                cid_vazio_final = conf_nivel0
                break
            return {
                "valido": False,
                "erro": f"Cláusula vazia no passo {passo_idx} não deriva por BCP em nível 0.",
            }

        if conf_nivel0 != -1:
            # Já atingiu contradição em nível 0; passos redundantes após isso não são necessários
            vazio_alcancado = True
            cid_vazio_final = conf_nivel0
            break

        lits = [_to_lit(dl) for dl in limpa]
        marca_lv0 = len(trail)

        # Assume a negação de cada literal de C e verifica conflito por BCP
        conflito_rup = -1
        for l in lits:
            st = assign[l]
            if st == 1:
                # l já é verdadeiro no nível 0 -> assumir ~l contradiz reason[l >> 1]
                conflito_rup = reason[l >> 1]
                break
            if st == 0:
                enq(l ^ 1, -1)

        if conflito_rup == -1:
            conflito_rup = prop()

        if conflito_rup == -1:
            desfazer_ate(marca_lv0)
            return {
                "valido": False,
                "erro": f"Falha RUP no passo {passo_idx}: cláusula {limpa} não gerou conflito por BCP.",
            }

        antecedentes = coletar_antecedentes(conflito_rup)
        desfazer_ate(marca_lv0)

        # Insere cláusula verificada no DB em nível 0 preservando invariante 2WL
        new_cid = len(clauses)
        clauses.append(lits)
        dag_meta[new_cid] = (list(limpa), antecedentes, False)

        # Verifica situação da nova cláusula sob o nível 0 atual
        ja_sat = False
        livres: List[int] = []
        for idx_l, l in enumerate(lits):
            if assign[l] == 1:
                ja_sat = True
                break
            if assign[l] == 0:
                livres.append(idx_l)

        if not ja_sat:
            if len(livres) == 0:
                conf_nivel0 = new_cid
            elif len(livres) == 1:
                u_idx = livres[0]
                if u_idx != 0:
                    lits[0], lits[u_idx] = lits[u_idx], lits[0]
                enq(lits[0], new_cid)
                conf_nivel0 = prop()
            else:
                i0, i1 = livres[0], livres[1]
                if i0 != 0:
                    lits[0], lits[i0] = lits[i0], lits[0]
                    if i1 == 0:
                        i1 = i0
                if i1 != 1:
                    lits[1], lits[i1] = lits[i1], lits[1]
                watches[lits[0]].append(new_cid)
                watches[lits[1]].append(new_cid)

    if not vazio_alcancado and conf_nivel0 != -1:
        vazio_alcancado = True
        cid_vazio_final = conf_nivel0

    if not vazio_alcancado:
        return {
            "valido": False,
            "erro": "A prova RUP terminou sem derivar a cláusula vazia [].",
        }

    # 3. Nó final [] com os antecedentes do conflito de nível 0
    deps_final = coletar_antecedentes(cid_vazio_final)
    cid_no_vazio = len(clauses)
    dag_meta[cid_no_vazio] = ([], deps_final, False)

    # 4. Poda reversa para extrair o DAG ativo mínimo
    if extrair_dag_minimo:
        ativos = set()
        pilha_dag = [cid_no_vazio]
        while pilha_dag:
            c_id = pilha_dag.pop()
            if c_id in ativos:
                continue
            ativos.add(c_id)
            _, deps, _ = dag_meta[c_id]
            for d in deps:
                if d not in ativos:
                    pilha_dag.append(d)
    else:
        ativos = set(dag_meta.keys())

    orig_usadas = sorted(c_id for c_id in ativos if dag_meta[c_id][2])
    derivadas_ativas = sorted(c_id for c_id in ativos if not dag_meta[c_id][2])

    dag_ativo = [
        {
            "cid": c_id,
            "clausula": dag_meta[c_id][0],
            "antecedentes": dag_meta[c_id][1],
        }
        for c_id in derivadas_ativas
    ]

    payload_hash = json.dumps(dag_ativo, separators=(",", ":"), sort_keys=True).encode("utf-8")
    sha256_cert = hashlib.sha256(payload_hash).hexdigest()

    return {
        "valido": True,
        "total_passos_brutos": len(prova_rup),
        "passos_dag_ativo": len(dag_ativo),
        "clausulas_originais_total": n_orig_total,
        "clausulas_originais_usadas": len(orig_usadas),
        "sha256_certificado": sha256_cert,
        "dag_ativo": dag_ativo,
    }


# ---------------------------------------------------------------------------
# Interface pública da Camada 3 + leitura DIMACS
# ---------------------------------------------------------------------------

def resolver_camada3(
    cnf: Sequence[Sequence[int]],
    n_vars: Optional[int] = None,
    max_conflitos: int = 500_000,
    extrair_dag_minimo: bool = True,
) -> Dict[str, object]:
    """
    Executa a Camada 3 da IALDInterna (CDCL 1-UIP + verificação independente).
    """
    t0 = time.perf_counter()
    beta = beta_tgl_runtime()
    motor = _CDCLMotor(cnf, n_vars=n_vars)
    status, modelo = motor.solve(max_conflitos=max_conflitos)
    t_solve = time.perf_counter() - t0

    resultado: Dict[str, object] = {
        "camada": "IALDInterna_Camada3_DAG_RUP",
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
            "tempo_solve_s": round(t_solve, 6),
        },
        "estatuto": "[REAL — bancada interna sem solver externo; AFronteira segue OPEN]",
    }

    if status == "SAT" and modelo is not None:
        t_v = time.perf_counter()
        ok = verificar_modelo_sat(cnf, modelo)
        resultado["modelo_verificado"] = ok
        resultado["tempo_verificacao_s"] = round(time.perf_counter() - t_v, 6)
        resultado["modelo"] = modelo
        if not ok:
            raise RuntimeError("FALHA FAIL-CLOSED: modelo SAT rejeitado pelo verificador independente.")
    elif status == "UNSAT":
        t_v = time.perf_counter()
        verif = verificar_e_extrair_dag_rup(
            cnf, motor.proof_rup, extrair_dag_minimo=extrair_dag_minimo
        )
        resultado["prova_rup_verificada"] = bool(verif["valido"])
        resultado["tempo_verificacao_s"] = round(time.perf_counter() - t_v, 6)
        if not verif["valido"]:
            raise RuntimeError(f"FALHA FAIL-CLOSED: prova DAG-RUP rejeitada: {verif.get('erro')}")
        resultado["estatisticas"]["passos_brutos"] = verif["total_passos_brutos"]
        resultado["estatisticas"]["passos_dag_ativo"] = verif["passos_dag_ativo"]
        resultado["estatisticas"]["clausulas_originais_usadas"] = verif["clausulas_originais_usadas"]
        resultado["sha256_certificado"] = verif["sha256_certificado"]
        resultado["certificado_dag_rup"] = verif["dag_ativo"]

    return resultado


def ler_dimacs(caminho: str | Path) -> Tuple[int, List[List[int]]]:
    """Lê um arquivo .cnf em formato DIMACS padrão."""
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


# ---------------------------------------------------------------------------
# Geradores de autoteste (3-SAT na transição 4.26 + PHP + controle negativo)
# ---------------------------------------------------------------------------

def _gerar_3sat(n: int, ratio: float, seed: int) -> List[List[int]]:
    rng = random.Random(seed)
    m = int(round(n * ratio))
    cnf: List[List[int]] = []
    vars_list = list(range(1, n + 1))
    for _ in range(m):
        vs = rng.sample(vars_list, 3)
        cnf.append([v if rng.random() < 0.5 else -v for v in vs])
    return cnf


def _gerar_php(buracos: int) -> List[List[int]]:
    """PHP(buracos+1 pombos em buracos buracos), UNSAT."""
    pombos = buracos + 1
    def var(p: int, h: int) -> int:
        return p * buracos + h + 1

    cnf: List[List[int]] = []
    for p in range(pombos):
        cnf.append([var(p, h) for h in range(buracos)])
    for h in range(buracos):
        for p1 in range(pombos):
            for p2 in range(p1 + 1, pombos):
                cnf.append([-var(p1, h), -var(p2, h)])
    return cnf


def _selftest() -> None:
    print(f"beta_TGL (runtime) = {beta_tgl_runtime():.16f} | theta_M = {math.degrees(theta_m_runtime()):.5f} deg")
    print("=" * 72)

    # 1. PHP(6) — UNSAT garantido com prova DAG-RUP verificada
    php6 = _gerar_php(6)
    r_php = resolver_camada3(php6)
    assert r_php["status"] == "UNSAT" and r_php["prova_rup_verificada"] is True
    est = r_php["estatisticas"]
    print(
        f"[PHP_6] status={r_php['status']} | conflitos={est['conflitos']} | "
        f"DAG_ativo={est['passos_dag_ativo']} (bruto={est['passos_brutos']}) | "
        f"t={est['tempo_solve_s']}s | RUP=OK"
    )

    # 2. 3-SAT aleatório na transição de fase m/n = 4.26 (faixa dos pontos de parede: 60..96)
    for n, seed in [(60, 1), (60, 2), (80, 1), (96, 1), (96, 2), (96, 3)]:
        cnf = _gerar_3sat(n, 4.26, seed)
        r = resolver_camada3(cnf, n_vars=n)
        est = r["estatisticas"]
        if r["status"] == "SAT":
            assert r["modelo_verificado"] is True
            det = "modelo=OK"
        else:
            assert r["prova_rup_verificada"] is True
            det = f"DAG_ativo={est['passos_dag_ativo']} (bruto={est['passos_brutos']}) | RUP=OK"
        print(
            f"[3SAT n={n:2d} s={seed}] status={r['status']:5s} | conflitos={est['conflitos']:5d} | "
            f"{det} | t={est['tempo_solve_s']}s"
        )

    # 3. Controle negativo fail-closed: corromper prova RUP tem de ser REJEITADO
    verif_corrompida = verificar_e_extrair_dag_rup(php6, [[1, 2], []])
    assert verif_corrompida["valido"] is False
    print(f"[CONTROLE NEGATIVO] prova corrompida rejeitada={not verif_corrompida['valido']} ({verif_corrompida['erro']})")

# ---------------------------------------------------------------------------
# Execução CLI: selftest fail-closed + pontos de parede da bancada v417
# ---------------------------------------------------------------------------

def _pool_v417():
    import random
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 96):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    return pool


def _dimacs_de_phi(phi):
    return [[(v + 1) if pos else -(v + 1) for v, pos in c] for c in phi]


def rodar_parede_v417():
    """Fecha os pontos de parede medidos na bancada v417 (sem solver externo)."""
    pool = _pool_v417()
    pontos = ["r3sat_n72_s1", "r3sat_n80_s0", "r3sat_n96_s0", "r3sat_n96_s1"]
    saidas = {}
    for label in pontos:
        cnf = _dimacs_de_phi(pool[label])
        r = resolver_camada3(cnf, n_vars=None)
        est = r["estatisticas"]
        saidas[label] = r
        if r["status"] == "UNSAT":
            det = f"DAG_ativo={est.get('passos_dag_ativo')} (bruto={est.get('passos_brutos')}) RUP={r.get('prova_rup_verificada')} sha={r.get('sha256_certificado','')[:16]}"
        elif r["status"] == "SAT":
            det = f"modelo_verificado={r.get('modelo_verificado')}"
        else:
            det = r["status"]
        print(f"[{label}] status={r['status']:5s} | conflitos={est['conflitos']:5d} | t={est['tempo_solve_s']}s | {det}")
    return saidas


if __name__ == "__main__" and ("--selftest" in sys.argv):
    _selftest()
    print("CAMADA3_DAG_RUP_SELFTEST_PASSED")
elif __name__ == "__main__" and ("--parede" in sys.argv):
    rodar_parede_v417()
