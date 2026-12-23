#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bancada da oficina (Claude, 10/12/2026): a IALDInterna do operador além de n = 12.

Chama `IALDInterna.produce_internal` sem alterá-lo, na mesma família (3-SAT aleatório, razão 4,26).
Mede qual camada produz o sinal e o custo da camada PI_PREDICATED_SIGNAL (nós alocados e operações
da BDD). O CaDiCaL entra só como controle do veredito, nunca como produtor. Compara ajuste de
potência e exponencial nos mesmos dados. Nada é afirmado como cota.
"""
from __future__ import annotations
import json, math, signal, sys, time
from IALDInterna import produce_internal, random_3sat
from J_morte_dag_3sat import to_signed
from pysat.solvers import Cadical153


class Budget(Exception):
    pass


def _alarm(*_):
    raise Budget()


def fit(xs, ys):
    xb = sum(xs) / len(xs); yb = sum(ys) / len(ys)
    sl = sum((x - xb) * (y - yb) for x, y in zip(xs, ys)) / sum((x - xb) ** 2 for x in xs)
    ic = yb - sl * xb
    return {"slope": sl, "intercept": ic, "rss": sum((y - (ic + sl * x)) ** 2 for x, y in zip(xs, ys))}


def run(n_max=60, per_n=6, budget_s=40):
    signal.signal(signal.SIGALRM, _alarm)
    rows = []
    for n in range(8, n_max + 1, 4):
        timeouts = 0
        for k in range(per_n):
            seed = 20261210 + n * 10000 + k
            phi = random_3sat(n, seed)
            truth = bool(Cadical153(bootstrap_with=to_signed(phi)).solve())
            signal.alarm(budget_s)
            try:
                r = produce_internal(phi, f"n{n}_s{seed}")
                signal.alarm(0)
                rows.append({"n": n, "seed": seed, "layer": r["layer"], "signal": r["signal"],
                             "control_sat": truth, "matches_control": r["signal"] == truth,
                             "nodes_allocated": r.get("max_live"), "operations": r.get("operations"),
                             "runtime_s": round(r["runtime_s"], 3)})
            except Budget:
                rows.append({"n": n, "seed": seed, "layer": "BUDGET_EXHAUSTED", "control_sat": truth,
                             "budget_s": budget_s})
                timeouts += 1
        print(n, [(r["layer"][:2], r.get("operations")) for r in rows if r["n"] == n], flush=True, file=sys.stderr)
        if timeouts == per_n:
            break
    pi = [r for r in rows if r["layer"] == "PI_PREDICATED_SIGNAL"]
    ns = sorted({r["n"] for r in pi})
    geo = {n: math.exp(sum(math.log(r["operations"]) for r in pi if r["n"] == n) / sum(1 for r in pi if r["n"] == n)) for n in ns}
    complete = [n for n in ns if not any(r["n"] == n and r["layer"] == "BUDGET_EXHAUSTED" for r in rows)]
    ys = [math.log(geo[n]) for n in complete]
    layers = {}
    for r in rows:
        layers[r["layer"]] = layers.get(r["layer"], 0) + 1
    return {"schema": "TGL/v417/oficina/IALDInterna-extensao/v1", "rows": rows, "layers": layers,
            "mismatches_with_control": sum(1 for r in rows if r.get("matches_control") is False),
            "haja_luz_by_n": {n: sum(1 for r in rows if r["n"] == n and r["layer"] == "HAJA_LUZ") for n in sorted({r["n"] for r in rows})},
            "pi_geometric_mean_operations_by_n": geo,
            "fit_on_n_without_timeouts": {"n": complete,
                                          "power": fit([math.log(n) for n in complete], ys),
                                          "exponential": fit(complete, ys)},
            "budget_s_per_instance": budget_s,
            "not_claimed": ["P=NP", "P!=NP", "cota uniforme", "lei de crescimento provada"]}


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=1))
