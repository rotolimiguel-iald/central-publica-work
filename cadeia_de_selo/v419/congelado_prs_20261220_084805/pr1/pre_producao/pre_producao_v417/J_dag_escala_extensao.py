#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bancada da oficina (Claude, 10/12/2026): extensão da escala do DAG de morte em 3-SAT aleatório.

Mesma família, mesmas sementes e mesma produção (CaDiCaL via PySAT) do J_dag_escala_3sat do operador.
Mede só o número de linhas da prova (a conferência RUP em Python fica com o script do operador).
Compara dois ajustes nos mesmos dados: potência (log linhas contra log n) e exponencial
(log linhas contra n), e mede a inclinação local por faixas. Nada é afirmado como cota.
"""
from __future__ import annotations
import json, math, sys, time
from pysat.solvers import Cadical153
from J_morte_dag_3sat import random_3sat, to_signed


def proof_lines(phi, budget_s):
    s = Cadical153(bootstrap_with=to_signed(phi), with_proof=True)
    t = time.perf_counter()
    sat = s.solve()
    dt = time.perf_counter() - t
    if sat:
        return None, dt
    return len(s.get_proof()), dt


def fit(xs, ys):
    xb = sum(xs) / len(xs); yb = sum(ys) / len(ys)
    sl = sum((x - xb) * (y - yb) for x, y in zip(xs, ys)) / sum((x - xb) ** 2 for x in xs)
    ic = yb - sl * xb
    rss = sum((y - (ic + sl * x)) ** 2 for x, y in zip(xs, ys))
    return {"slope": sl, "intercept": ic, "rss": rss}


def run(n_max=300, per_n=4, total_budget_s=1500):
    rows = []; started = time.perf_counter()
    for n in range(10, n_max + 1, 10):
        found = 0; seed = 20261210 + n * 10000
        while found < per_n:
            lines, dt = proof_lines(random_3sat(n, seed), None)
            used = seed; seed += 1
            if lines is None:
                continue
            rows.append({"n": n, "formula_seed": used, "proof_lines": lines, "production_s": round(dt, 3)})
            found += 1
        print(n, [r["proof_lines"] for r in rows if r["n"] == n], round(time.perf_counter() - started), flush=True, file=sys.stderr)
        if time.perf_counter() - started > total_budget_s:
            break
    ns = sorted({r["n"] for r in rows})
    med = {n: sorted(r["proof_lines"] for r in rows if r["n"] == n) for n in ns}
    geo = {n: math.exp(sum(math.log(v) for v in med[n]) / len(med[n])) for n in ns}
    def both(sel):
        xs = [n for n in sel]; ys = [math.log(geo[n]) for n in sel]
        return {"power": fit([math.log(x) for x in xs], ys), "exponential": fit(xs, ys)}
    bands = []
    for lo, hi in ((10, 60), (60, 110), (110, 160), (160, 210), (210, 260), (260, 310)):
        sel = [n for n in ns if lo <= n <= hi]
        if len(sel) >= 3:
            b = both(sel)
            bands.append({"n_from": sel[0], "n_to": sel[-1], "local_power_exponent": b["power"]["slope"],
                          "local_doubling_n": math.log(2) / b["exponential"]["slope"]})
    return {"schema": "TGL/v417/oficina/J-DAG-escala-extensao/v1",
            "rows": rows, "geometric_mean_lines_by_n": geo,
            "fit_all": both(ns), "fit_up_to_160": both([n for n in ns if n <= 160]),
            "bands": bands, "max_n": ns[-1],
            "not_claimed": ["P=NP", "P!=NP", "cota uniforme", "lei de crescimento provada"]}


if __name__ == "__main__":
    print(json.dumps(run(int(sys.argv[1]) if len(sys.argv) > 1 else 300), ensure_ascii=False, indent=1))
