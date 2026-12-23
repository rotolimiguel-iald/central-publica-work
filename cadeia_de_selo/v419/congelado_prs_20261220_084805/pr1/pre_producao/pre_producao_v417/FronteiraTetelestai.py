#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fronteira Tetelestai: até onde o recibo alcança (v417).

Estende a bateria a n = 72, 80, 96 (mesma semeadura 417417, mesma
densidade m ≈ 4,26·n), e tenta o recibo pela caminhada incremental
(WalkSAT): se a energia chega a zero, o recibo é a testemunha e o leitor
confere por avaliação direta de φ. Se não chega, não é prova de UNSAT —
registrado, nunca coroado.

Cada instância grava progresso periódico para que o dado sobreviva à
morte. Fato, não prova.
"""
from __future__ import annotations

import json
import random
import signal
import sys
import time

from GravitonZ import variable_count
from ZProduction import encoded_length


class T(Exception):
    pass


def _handler(signum, frame):
    raise T()


def walksat_recibo(phi, restarts, max_steps, budget, progress_path=None):
    n = variable_count(phi)
    rng = random.Random(417)
    started = time.perf_counter()
    deadline = started + budget
    clauses_of = [[] for _ in range(n)]
    for ci, c in enumerate(phi):
        for v, _ in c:
            clauses_of[v].append(ci)
    progress = {"restart_atual": 0, "steps_atual": 0,
                "melhor_unsat": None}

    def flush():
        if progress_path:
            with open(progress_path, "w") as f:
                json.dump(progress, f)

    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        for r in range(restarts):
            x = [bool(rng.getrandbits(1)) for _ in range(n)]
            unsat = {ci for ci, c in enumerate(phi)
                     if not any(x[v] == pos for v, pos in c)}
            steps = 0
            while unsat and steps < max_steps:
                if time.perf_counter() > deadline:
                    raise T()
                ci = rng.choice(tuple(unsat))
                v = phi[ci][rng.randrange(len(phi[ci]))][0]
                x[v] = not x[v]
                for cj in clauses_of[v]:
                    if any(x[u] == pos for u, pos in phi[cj]):
                        unsat.discard(cj)
                    else:
                        unsat.add(cj)
                steps += 1
            progress["steps_atual"] = steps
            progress["restart_atual"] = r
            if progress["melhor_unsat"] is None or len(unsat) < progress["melhor_unsat"]:
                progress["melhor_unsat"] = len(unsat)
            if not unsat:
                confere = all(any(x[v] == pos for v, pos in c) for c in phi)
                flush()
                return {"status": "RECIBO_PRODUZIDO", "witness": x,
                        "leitor_confere": confere, "restart": r,
                        "steps": steps,
                        "runtime_s": time.perf_counter() - started}
            flush()
        return {"status": "SEM_RECIBO_MINIMO_LOCAL",
                "melhor_unsat": progress["melhor_unsat"],
                "runtime_s": time.perf_counter() - started}
    except T:
        flush()
        return {"status": "TIMEOUT_SEM_RECIBO",
                "melhor_unsat": progress["melhor_unsat"],
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def build_pool():
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64, 72, 80, 96):
        for s in range(2):
            pool[f"r3sat_n{n}_s{s}"] = tuple(
                tuple((v, bool(rng.getrandbits(1)))
                      for v in sorted(rng.sample(range(n), 3)))
                for _ in range(round(4.26 * n)))
    return pool


if __name__ == "__main__":
    label = sys.argv[1]
    budget = float(sys.argv[2])
    out_path = sys.argv[3]
    restarts = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    phi = build_pool()[label]
    r = walksat_recibo(phi, restarts=restarts, max_steps=200_000,
                       budget=budget,
                       progress_path=out_path + ".progresso")
    r["label"] = label
    r["n"] = variable_count(phi)
    r["L"] = encoded_length(phi)
    with open(out_path, "w") as f:
        json.dump(r, f, ensure_ascii=False)
    print(json.dumps(r, ensure_ascii=False))
