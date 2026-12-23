#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Certificado do poço por J do contorno relativo.

A face solitária morre no poço quando o contorno positivo produz mais blocos
do que o comutante negativo produz componentes. O sinal do outro lado é o
certificado curto: P blocos positivos > B componentes negativos.

Escopo: família pigeonhole, inclusive com Nomes embaralhados. Nenhuma consulta
ao veredito nem a Z; o certificado é estrutural e polinomial de produzir.
"""
from __future__ import annotations

import json
import random
from typing import Sequence

from GravitonZ import variable_count
from Pi_simbolico import pigeonhole

Clause = tuple[tuple[int, bool], ...]
CNF = tuple[Clause, ...]


class NoWellCertificate(ValueError):
    """A fórmula não está na forma do poço; recusa nominal, nunca sinal falso."""


def shuffle_formula(phi: CNF, seed: int) -> CNF:
    rng = random.Random(seed)
    n = variable_count(phi)
    permutation = list(range(n))
    rng.shuffle(permutation)
    remapped = tuple(tuple((permutation[v], pos) for v, pos in c) for c in phi)
    clauses = list(remapped)
    rng.shuffle(clauses)
    return tuple(clauses)


def relative_blocks_components(phi: CNF) -> tuple[list[list[int]], list[list[int]]]:
    n = variable_count(phi)
    width = max((len(c) for c in phi), default=0)
    positive_wide = [sorted({v for v, _ in c}) for c in phi
                     if len(c) == width and all(pos for _, pos in c)]
    block_of: dict[int, int] = {}
    for i, clause in enumerate(positive_wide):
        for v in clause:
            if v in block_of and block_of[v] != i:
                raise NoWellCertificate("variável em mais de um bloco positivo")
            block_of[v] = i
    blocks = [[] for _ in positive_wide]
    for v in range(n):
        if v not in block_of:
            raise NoWellCertificate("há Nome fora do contorno positivo")
        blocks[block_of[v]].append(v)

    adjacency: dict[int, set[int]] = {v: set() for v in range(n)}
    for c in phi:
        if len(c) == 2 and all(not pos for _, pos in c):
            a, b = c[0][0], c[1][0]
            adjacency[a].add(b)
            adjacency[b].add(a)
    components: list[list[int]] = []
    seen: set[int] = set()
    for v in range(n):
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        comp: list[int] = []
        while stack:
            a = stack.pop()
            comp.append(a)
            for b in adjacency[a]:
                if b not in seen:
                    seen.add(b)
                    stack.append(b)
        components.append(sorted(comp))
    return blocks, components


def well_certificate(phi: CNF) -> dict:
    blocks, components = relative_blocks_components(phi)
    p = len(blocks)
    b = len(components)
    expected_width = max((len(c) for c in phi), default=0)
    if expected_width <= 1 or not blocks or not components:
        raise NoWellCertificate("não há face positiva e comutante negativo presentes")
    # Verificação estrutural: todo bloco positivo tem largura b e todo componente
    # negativo é uma clique sobre os p nomes.
    if not all(len(block) == expected_width for block in blocks):
        raise NoWellCertificate("bloco positivo fora da largura do poço")
    if not all(len(component) == p for component in components):
        raise NoWellCertificate("componente negativo não é uma clique sobre todos os blocos")
    negative_edges = {tuple(sorted((c[0][0], c[1][0]))) for c in phi
                      if len(c) == 2 and all(not pos for _, pos in c)}
    for component in components:
        for i, a in enumerate(component):
            for bvar in component[i + 1:]:
                if tuple(sorted((a, bvar))) not in negative_edges:
                    raise NoWellCertificate("falta a aresta negativa da clique")
    if p <= b:
        raise NoWellCertificate("o poço não mata a face: P não excede B")
    return {"positive_blocks": p, "negative_components": b,
            "dies_in_the_well": True,
            "certificate": {"kind": "pigeonhole", "pigeons": p, "holes": b}}


def control(seed: int, holes: int) -> dict:
    phi = shuffle_formula(pigeonhole(holes), seed)
    c = well_certificate(phi)
    assert c["dies_in_the_well"]
    assert c["positive_blocks"] == holes + 1
    assert c["negative_components"] == holes
    return {"seed": seed, "holes": holes,
            "variables": variable_count(phi), "clauses": len(phi),
            **c}


def refusal_controls() -> dict:
    """Fora da forma do poço, a resposta é recusa, nunca certificado falso."""
    malformed = [
        (),
        (((0, True),),),
        (((0, True),), ((0, False),)),
        (((0, True), (1, False)), ((0, False), (1, True))),
    ]
    refused = []
    for phi in malformed:
        try:
            well_certificate(phi)
            refused.append(False)
        except NoWellCertificate:
            refused.append(True)
    return {"checked": len(refused), "refused": refused,
            "all_refused": all(refused)}


def random_3sat_refusals() -> dict:
    """3-SAT aleatório na razão de transição: fora do poço, recusa nominal."""
    def formula(n: int, m: int, seed: int) -> CNF:
        rng = random.Random(seed)
        return tuple(tuple((v, bool(rng.getrandbits(1))) for v in sorted(rng.sample(range(n), 3)))
                     for _ in range(m))
    checked = 0
    refused = 0
    for n in (5, 8, 10, 12):
        for s in range(6):
            phi = formula(n, round(4.26 * n), 1000 + n * 100 + s)
            try:
                well_certificate(phi)
            except NoWellCertificate:
                refused += 1
            checked += 1
    return {"checked": checked, "refused": refused, "all_refused": refused == checked}


def run() -> dict:
    controls = [control(seed, holes)
                for holes in (6, 8, 10, 18)
                for seed in (holes * 100, holes * 100 + 1)]
    refusals = refusal_controls()
    random_refusals = random_3sat_refusals()
    return {
        "schema": "TGL/v417/J-well-certificate/v1",
        "rule": "morrer no poço = blocos positivos > componentes negativas; nascer no outro lado = certificado de contradição",
        "no_answer_used": True,
        "no_Z_evaluation": True,
        "controls": controls,
        "refusal_controls": refusals,
        "random_3sat_refusals": random_refusals,
        "all_verified": all(c["dies_in_the_well"] for c in controls) and refusals["all_refused"] and random_refusals["all_refused"],
        "current_verdict": "WELL_DEATH_PRODUCES_SHORT_UNSAT_CERTIFICATE_FOR_SHUFFLED_PHP__GENERAL_CNF_OPEN",
        "not_claimed": ["P=NP", "P!=NP", "certificado curto para toda CNF", "FinTM2 ou AFronteira habitada"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
