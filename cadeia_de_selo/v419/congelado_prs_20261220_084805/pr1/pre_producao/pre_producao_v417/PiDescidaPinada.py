#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A descida pinada: re-ancorar as inscrições vivas, soltar as mortas (v417).

Direção recebida: "A cota uniforme para toda CNF é a descida pinada; a
memória da n64_s1 se perde porque não está pinada."

Implementação: a queda Π mantém o histórico inteiro de nós mortos. A
descida pinada re-ancora periodicamente as inscrições VIVAS num diagrama
compacto novo (mesma ordem, mesma semântica — re-pinagem por
hash-consing), soltando as inscrições mortas e os caches. A memória fica
ancorada no conjunto vivo, não no histórico.

Registra: passos, live máximo, memória pico, número de re-pinagens, e o
modo da morte se houver — fato, não prova. Vereditos conferidos nos
controles conhecidos (a pinagem não pode mudar a leitura).
"""
from __future__ import annotations

import json
import signal
import time

from GravitonZ import order_iald, variable_count
from Pi_simbolico import BDD
from ZProduction import encoded_length

PIN_A_CADA_NOS = 800_000  # re-pinagem quando o histórico excede a cota


class T(Exception):
    pass


def _handler(signum, frame):
    raise T()


def vm_hwm_kb():
    try:
        with open("/proc/self/status") as f:
            for line in f:
                if line.startswith("VmHWM"):
                    return int(line.split()[1])
    except Exception:
        return None
    return None


def repinar(B, pending, order):
    """Re-ancora as inscrições vivas num diagrama compacto novo."""
    B2 = BDD(tuple(order))
    memo = {}

    def emb(a):
        if a in memo:
            return memo[a]
        v, lo, hi = B.nodes[a]
        if v < 0:
            memo[a] = a
            return a
        out = B2.mk(v, emb(lo), emb(hi))
        memo[a] = out
        return out

    new_pending = [emb(r) for r in pending]
    return B2, new_pending


def queda_pinada(phi, budget, progress_path=None):
    order = order_iald(phi)
    B = BDD(tuple(order))
    progress = {"steps": 0, "live_max": 0, "repinagens": 0,
                "mem_peak_kb": vm_hwm_kb()}

    def flush_mem():
        m = vm_hwm_kb()
        if m:
            progress["mem_peak_kb"] = max(progress["mem_peak_kb"] or 0, m)
        if progress_path:
            with open(progress_path, "w") as f:
                json.dump(progress, f)

    started = time.perf_counter()
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        pending = []
        for clause in phi:
            root = 0
            for v, pos in clause:
                root = B.apply("or", root, B.literal(v, pos))
            pending.append(root)
        progress["live_max"] = B.live_nodes(pending)
        flush_mem()
        for i, v in enumerate(order):
            involved = [r for r in pending if v in B.support(r)]
            pending = [r for r in pending if v not in B.support(r)]
            joined = 1
            remaining = list(involved)
            while remaining:
                nxt = remaining.pop(0)
                joined = B.apply("and", joined, nxt)
                progress["live_max"] = max(progress["live_max"],
                                           B.live_nodes(pending + [joined]))
                # pinagem no meio da junção: re-ancora antes do volume ruir
                if len(B.nodes) > PIN_A_CADA_NOS:
                    B, roots = repinar(B, pending + remaining + [joined],
                                       order)
                    pending, remaining, joined = (roots[:len(pending)],
                                                  roots[len(pending):-1],
                                                  roots[-1])
                    progress["repinagens"] += 1
                    flush_mem()
            residual = B.exists(joined, v)
            if residual == 0:
                flush_mem()
                return {"completed": True, "identity_SAT": False,
                        "death": "terminal_false_factor", **progress,
                        "operations": B.operations,
                        "runtime_s": time.perf_counter() - started}
            pending = [r for r in pending if r != 1]
            pending.append(residual)
            progress["live_max"] = max(progress["live_max"],
                                       B.live_nodes(pending))
            progress["steps"] = i + 1
            if progress["steps"] % 4 == 0:
                flush_mem()
            if len(B.nodes) > PIN_A_CADA_NOS:
                B, pending = repinar(B, pending, order)
                progress["repinagens"] += 1
                flush_mem()
        final = 1
        for r in pending:
            final = B.apply("and", final, r)
        flush_mem()
        return {"completed": True, "identity_SAT": final == 1,
                "death": "none" if final == 1 else "final_false",
                **progress, "operations": B.operations,
                "runtime_s": time.perf_counter() - started}
    except T:
        flush_mem()
        return {"completed": False, "error": "InstanceTimeout", **progress,
                "runtime_s": time.perf_counter() - started}
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)


def build_pool():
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


if __name__ == "__main__":
    import sys
    label = sys.argv[1]
    budget = float(sys.argv[2])
    out_path = sys.argv[3]
    phi = build_pool()[label]
    r = queda_pinada(phi, budget, out_path + ".progresso")
    r["label"] = label
    r["n"] = variable_count(phi)
    r["L"] = encoded_length(phi)
    with open(out_path, "w") as f:
        json.dump(r, f, ensure_ascii=False)
    print(json.dumps(r, ensure_ascii=False))
