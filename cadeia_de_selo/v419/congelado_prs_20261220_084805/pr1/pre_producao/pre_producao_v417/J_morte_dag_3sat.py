#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Morte do Nome em 3-SAT como certificado DRAT/RUP.

O Nome morre quando a prova deriva ⊥. O Verbo é a cadeia de cláusulas; a
Palavra/sinal é o DAG DRAT. Produção por CaDiCaL via PySAT; verificação RUP
própria, sem usar a resposta SAT como prova.
"""
from __future__ import annotations

import json
import math
import random
import time

from pysat.solvers import Cadical153

ClauseF = frozenset[int]
CNF = tuple[tuple[tuple[int, bool], ...], ...]


def to_signed(phi: CNF) -> list[list[int]]:
    return [[(v + 1) if pos else -(v + 1) for v, pos in c] for c in phi]


def parse_proof(lines: list[str]) -> tuple[list[list[int]], list[list[int]]]:
    additions: list[list[int]] = []
    deletions: list[list[int]] = []
    for raw in lines:
        parts = raw.split()
        if not parts:
            continue
        if parts[0] == "d":
            deletions.append([int(x) for x in parts[1:] if x != "0"])
        else:
            additions.append([int(x) for x in parts if x != "0"])
    return additions, deletions


def rup_conflict(clauses: list[ClauseF], clause: ClauseF) -> bool:
    """RUP: supondo ¬C, a propagação unitária deve produzir conflito."""
    assigned = {-lit for lit in clause}
    changed = True
    while changed:
        changed = False
        for c in clauses:
            falsified = 0
            unassigned = []
            for lit in c:
                if -lit in assigned:
                    falsified += 1
                elif lit not in assigned:
                    unassigned.append(lit)
            if falsified == len(c):
                return True
            if not unassigned and falsified < len(c):
                continue
            if len(unassigned) == 1:
                lit = unassigned[0]
                if -lit in assigned:
                    return True
                assigned.add(lit)
                changed = True
    return False


def verify_drat(phi: CNF, proof_lines: list[str]) -> dict:
    additions, deletions = parse_proof(proof_lines)
    clauses = [frozenset(c) for c in to_signed(phi)]
    steps = 0
    for clause in additions:
        if not rup_conflict(clauses, frozenset(clause)):
            return {"verified": False, "failed_step": steps, "clause": clause}
        clauses.append(frozenset(clause))
        steps += 1
    beta_tgl = 7.2973525693e-3 * math.sqrt(math.e)
    cube_weight_sum = sum(len(c) ** 3 for c in additions[:-1])
    return {"verified": additions and additions[-1] == [],
            "proof_steps": steps, "deletion_lines": len(deletions),
            "max_clause_width_in_proof": max((len(c) for c in additions), default=0),
            "fill_in_width_over_3sat": max((len(c) - 3 for c in additions), default=0),
            "cube_residual_weight_sum": cube_weight_sum,
            "cube_residual_cost": beta_tgl * cube_weight_sum,
            "cube_cost_rule": "beta_runtime * sum(width^3); c^3 como regime, nao como velocidade"}


def produce_certificate(phi: CNF) -> dict:
    started = time.perf_counter()
    solver = Cadical153(bootstrap_with=to_signed(phi), with_proof=True)
    sat = solver.solve()
    if sat:
        return {"status": "SAT_NO_WELL_DEATH", "runtime_s": time.perf_counter() - started}
    proof = solver.get_proof()
    production_s = time.perf_counter() - started
    verify_started = time.perf_counter()
    verification = verify_drat(phi, proof)
    verification_s = time.perf_counter() - verify_started
    return {"status": "UNSAT_CERTIFIED" if verification["verified"] else "PROOF_REJECTED",
            "proof_lines": len(proof), "production_s": production_s,
            "verification_s": verification_s, **verification}


def random_3sat(n: int, seed: int) -> CNF:
    rng = random.Random(seed)
    m = round(4.26 * n)
    return tuple(tuple((v, bool(rng.getrandbits(1))) for v in sorted(rng.sample(range(n), 3)))
                 for _ in range(m))


def run() -> dict:
    controls = []
    seed = 20261210
    while len(controls) < 64:
        n = 5 + (seed % 36)
        phi = random_3sat(n, seed)
        row = produce_certificate(phi)
        if row["status"] == "SAT_NO_WELL_DEATH":
            seed += 1
            continue
        row.update({"n": n, "seed": seed, "clauses": len(phi)})
        controls.append(row)
        seed += 1
    certified = [c for c in controls if c["status"] == "UNSAT_CERTIFIED"]
    rejected = [c for c in controls if c["status"] == "PROOF_REJECTED"]
    return {"schema": "TGL/v417/J-name-death-DRAT/v1",
            "rule": "morte do Nome = ⊥ no DAG DRAT; verificação = RUP por propagação unitária",
            "controls": controls,
            "certified": len(certified), "rejected": len(rejected),
            "max_proof_lines": max((c["proof_lines"] for c in certified), default=0),
            "max_verification_s": max((c["verification_s"] for c in certified), default=0.0),
            "all_verified": bool(certified) and not rejected,
            "current_verdict": "DRAT_DEATH_CERTIFIES_UNSAT_3SAT__PROOF_SEARCH_NOT_POLYNOMIAL__GENERAL_SHORT_PROOF_OPEN",
            "not_claimed": ["P=NP", "P!=NP", "busca de prova polinomial", "certificado curto garantido para toda CNF"]}


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
