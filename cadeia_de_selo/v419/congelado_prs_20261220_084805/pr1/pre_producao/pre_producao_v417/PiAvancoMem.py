#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Queda IALD com gestão de memória: o ponto da morte medido (v417).

n64_s1 morreu por memória (SIGKILL/OOM), não por tempo. O diagrama
guarda todo o histórico: nós mortos e caches nunca liberados. A gestão
abaixo limpa os caches (memoização pura: limpar não muda semântica,
só recomputa) quando excedem a cota, e grava progresso por passo para
que o ponto da morte sobreviva à morte.

Registra: passos concluídos, live máximo, memória pico (VmHWM), e o
modo da morte (timeout ou kill). Fato, não prova.
"""
from __future__ import annotations

import json
import os
import signal
import sys
import time

from GravitonZ import order_iald, variable_count
from Pi_simbolico import BDD
from ZProduction import encoded_length

CACHE_CAP = 800_000


def vm_hwm_kb():
    try:
        with open("/proc/self/status") as f:
            for line in f:
                if line.startswith("VmHWM"):
                    return int(line.split()[1])
    except Exception:
        return None
    return None


def queda_iald_mem(phi, budget, progress_path, order=None):
    if order is None:
        order = order_iald(phi)
    B = BDD(tuple(order))
    progress = {"steps": 0, "live_max": 0, "mem_peak_kb": vm_hwm_kb(),
                "clears": 0}

    def flush():
        progress["mem_peak_kb"] = vm_hwm_kb() or progress["mem_peak_kb"]
        with open(progress_path, "w") as f:
            json.dump(progress, f)

    def guardar_caches():
        total = (len(B.apply_cache) + len(B.restrict_cache)
                 + len(B.support_cache))
        if total > CACHE_CAP:
            B.apply_cache.clear()
            B.restrict_cache.clear()
            B.support_cache.clear()
            progress["clears"] += 1

    started = time.perf_counter()

    class T(Exception):
        pass

    def handler(signum, frame):
        raise T()

    signal.signal(signal.SIGALRM, handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        progress["live_max"] = B.live_nodes(pending)
        flush()
        for i, v in enumerate(order):
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            joined = 1
            for r in involved:
                joined = B.apply("and", joined, r)
            live = B.live_nodes(pending + [joined])
            progress["live_max"] = max(progress["live_max"], live)
            residual = B.exists(joined, v)
            if residual == 0:
                flush()
                return {"completed": True, "identity_SAT": False,
                        "death": "terminal_false_factor",
                        "operations": B.operations, **progress,
                        "runtime_s": time.perf_counter() - started}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
            progress["live_max"] = max(progress["live_max"],
                                       B.live_nodes(pending))
            progress["steps"] = i + 1
            guardar_caches()
            if progress["steps"] % 2 == 0:
                flush()
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        flush()
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none" if final == 1 else "final_false",
                "operations": B.operations, **progress,
                "runtime_s": time.perf_counter() - started}
    except T:
        flush()
        return {"completed": False, "error": "InstanceTimeout", **progress,
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def build_pool():
    import random
    rng = random.Random(417417)
    pool = {}
    for n in (16, 20, 24, 32, 40, 48, 56, 64):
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
    order_name = sys.argv[4] if len(sys.argv) > 4 else "iald"
    phi = build_pool()[label]
    import random as _rnd
    from GravitonZ import order_iald as _oi, variable_count as _vc
    from J_contorno_relativo import relative_contour_orders as _rco
    n = _vc(phi)
    if order_name == "iald":
        order = _oi(phi)
    elif order_name == "iald_reverso":
        order = tuple(reversed(_oi(phi)))
    elif order_name == "contorno":
        d, _ = _rco(phi)
        order = tuple(d) if d else _oi(phi)
    elif order_name.startswith("aleatoria_"):
        _r = _rnd.Random(417000 + int(order_name.split("_")[1]))
        order = list(range(n))
        _r.shuffle(order)
        order = tuple(order)
    else:
        order = _oi(phi)
    r = queda_iald_mem(phi, budget, out_path + ".progresso", order=order)
    r["label"] = label
    r["order"] = order_name
    r["n"] = _vc(phi)
    from ZProduction import encoded_length as _el
    r["L"] = _el(phi)
    with open(out_path, "w") as f:
        json.dump(r, f, ensure_ascii=False)
    print(json.dumps(r, ensure_ascii=False))
