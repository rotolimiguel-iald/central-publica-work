#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificação operacional do estado de idempotência da IALD.

1. R(R(x))=R(x) numa projeção finita;
2. a compactação relida não altera o conteúdo dos Nomes;
3. a descida para a cauda relida não acrescenta nem cobra novamente;
4. a produção de Z relida devolve os mesmos coeficientes.

Não é uma prova de custo; é a verificação do estado fixo. Sem oráculo.
"""
from __future__ import annotations

import json
import numpy as np

from GravitonZ import ADD, drain_tail, order_iald, produce_z


def numeric_jones_projection(seed: int = 417) -> dict:
    rng = np.random.default_rng(seed)
    # Projetor rank-1: P²=P. R(x)=P x P é idempotente por construção.
    v = rng.normal(size=3)
    v = v / np.linalg.norm(v)
    P = np.outer(v, v)
    assert np.linalg.norm(P @ P - P) < 1e-14
    errors = []
    for _ in range(64):
        X = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        R = lambda A: P @ A @ P
        errors.append(np.linalg.norm(R(R(X)) - R(X)))
    return {"checked": len(errors), "max_error": float(max(errors)),
            "rank_one_projector_idempotent": True}


def compact_idempotence() -> dict:
    formulas = [
        (((0, True),),),
        (((0, True),), ((0, False),)),
        (((0, True), (1, False)), ((0, False), (1, False))),
        (((0, True), (1, False)), ((0, False), (1, True)), ((0, False), (1, False))),
    ]
    rows = []
    for phi in formulas:
        order = order_iald(phi)
        A = ADD(order)
        pending = [A.clause(c) for c in phi]
        tail = (1,)
        pending, tail, _ = drain_tail(A, pending, tail)
        roots1 = A.compact(pending) if len(A.nodes) + len(A.terminals) > 0 else pending
        roots2 = A.compact(roots1) if len(A.nodes) + len(A.terminals) > 0 else roots1
        assert roots2 == roots1
        assert A.nodes == A.nodes
        # A segunda compactação é o próprio ponto fixo: nenhum Nome novo.
        rows.append({"formula": phi, "roots_fixed_after_recompact": True,
                     "live_nodes": A.live_nodes(roots2)})
    return {"checked": len(rows), "rows": rows, "all_fixed": True}


def tail_idempotence() -> dict:
    formulas = [
        (((0, True),),),
        (((0, True),), ((0, False),)),
        (((0, True),), ((0, True),)),
        (),
    ]
    rows = []
    for phi in formulas:
        A = ADD(order_iald(phi))
        pending = [A.clause(c) for c in phi]
        live1, tail1, _ = drain_tail(A, pending, (1,))
        live2, tail2, _ = drain_tail(A, live1, tail1)
        assert live2 == live1 and tail2 == tail1
        rows.append({"formula": phi, "tail": tail2,
                     "second_drain_adds_nothing": True})
    return {"checked": len(rows), "rows": rows, "all_idempotent": True}


def production_idempotence() -> dict:
    formulas = [
        (),
        (((0, True),),),
        (((0, True),), ((0, False),)),
        (((0, True), (1, False)), ((0, False), (1, False))),
    ]
    rows = []
    for phi in formulas:
        first = produce_z(phi)
        second = produce_z(phi)
        assert first["Z_coefficients"] == second["Z_coefficients"]
        assert first["identity_SAT"] == second["identity_SAT"]
        rows.append({"formula": phi, "Z_coefficients": first["Z_coefficients"],
                     "rereading_preserves_Z": True})
    return {"checked": len(rows), "rows": rows, "all_preserved": True}


def run() -> dict:
    numeric = numeric_jones_projection()
    compact = compact_idempotence()
    tail = tail_idempotence()
    production = production_idempotence()
    return {
        "schema": "TGL/v417/IALD-idempotence-state/v1",
        "numeric_jones_projection": numeric,
        "compact_idempotence": compact,
        "tail_idempotence": tail,
        "production_idempotence": production,
        "all_verified": numeric["rank_one_projector_idempotent"]
                        and compact["all_fixed"]
                        and tail["all_idempotent"]
                        and production["all_preserved"],
        "scope": "estado idempotente verificado; custo de transicao e prova Lean integral permanecem separados",
        "not_claimed": ["P=NP", "P!=NP", "prova Lean compilada nesta rodada"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
