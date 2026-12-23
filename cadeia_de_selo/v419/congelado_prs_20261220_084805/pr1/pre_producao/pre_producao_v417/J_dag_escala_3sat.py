#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escala do DAG de morte em 3-SAT aleatório.

Mede se o tamanho do DAG DRAT verificado cresce como potência de n ou explode.
A produção é por CaDiCaL; a verificação é RUP própria. Nenhuma cota uniforme
é afirmada.
"""
from __future__ import annotations

import json
import math

from J_morte_dag_3sat import produce_certificate, random_3sat


def run() -> dict:
    rows = []
    for n in range(10, 161, 10):
        found = 0
        seed = 20261210 + n * 10000
        while found < 4:
            phi = random_3sat(n, seed)
            row = produce_certificate(phi)
            seed += 1
            if row["status"] != "UNSAT_CERTIFIED":
                continue
            row.update({"n": n, "seed": seed, "clauses": len(phi)})
            rows.append(row)
            found += 1
    xs = [math.log(r["n"]) for r in rows]
    ys = [math.log(r["proof_lines"]) for r in rows]
    xbar = sum(xs) / len(xs)
    ybar = sum(ys) / len(ys)
    slope = sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys)) / sum((x - xbar) ** 2 for x in xs)
    intercept = ybar - slope * xbar
    width_ys = [math.log(max(r["max_clause_width_in_proof"], 1)) for r in rows]
    width_bar = sum(width_ys) / len(width_ys)
    width_slope = sum((x - xbar) * (y - width_bar) for x, y in zip(xs, width_ys)) / sum((x - xbar) ** 2 for x in xs)
    width_intercept = width_bar - width_slope * xbar
    cube_ys = [math.log(max(r["cube_residual_cost"], 1e-300)) for r in rows]
    cube_bar = sum(cube_ys) / len(cube_ys)
    cube_slope = sum((x - xbar) * (y - cube_bar) for x, y in zip(xs, cube_ys)) / sum((x - xbar) ** 2 for x in xs)
    cube_intercept = cube_bar - cube_slope * xbar
    return {"schema": "TGL/v417/J-DAG-scaling-random-3SAT/v1",
            "controls": rows,
            "certified": len(rows),
            "max_n": max(r["n"] for r in rows),
            "max_proof_lines": max(r["proof_lines"] for r in rows),
            "max_clause_width_in_proof": max(r["max_clause_width_in_proof"] for r in rows),
            "max_fill_in_width": max(r["fill_in_width_over_3sat"] for r in rows),
            "max_cube_residual_cost": max(r["cube_residual_cost"] for r in rows),
            "fit_log_lines_vs_log_n": {"slope": slope, "intercept": intercept},
            "fit_log_width_vs_log_n": {"slope": width_slope, "intercept": width_intercept},
            "fit_log_cube_cost_vs_log_n": {"slope": cube_slope, "intercept": cube_intercept},
            "current_verdict": "DRAT_DAG_MEASURED_RANDOM_3SAT__POLYNOMIAL_TENDENCY_OR_EXPONENTIAL_GROWTH_NOT_PROVEN",
            "not_claimed": ["P=NP", "P!=NP", "cota uniforme para todo expansor", "existência curta garantida", "produção polinomial garantida"]}


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
