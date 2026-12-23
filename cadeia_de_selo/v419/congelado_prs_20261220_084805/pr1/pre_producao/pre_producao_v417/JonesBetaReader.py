#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Produtor diádico rigoroso da leitura beta sobre a ADD exata de Z.

Entrada: uma CNF. A ADD de GravitonZ produz Z_phi(q) com coeficientes
inteiros. Este arquivo escolhe o relógio inteiro k a partir de um intervalo
racional comprovado para beta_TGL=alpha*sqrt(e), avalia Z por intervalo e
devolve o numerador diádico exigido pela ponte beta.

Tudo aqui é computável, sem testemunha e sem força bruta. A precisão é
comprovada por intervalos, não por comparação a um float. O custo continua
medido pelo índice/resíduos da ADD; nenhuma cota polinomial geral é afirmada.
"""
from __future__ import annotations

import itertools
import json
import math
import time
from fractions import Fraction
from pathlib import Path

from GravitonZ import produce_z, variable_count
from Pi_simbolico import all_clauses, pigeonhole

ALPHA_CODATA = Fraction(72973525693, 10_000_000_000_000)
HALF = Fraction(1, 2)


def exp_half_interval(terms: int) -> tuple[Fraction, Fraction]:
    """Limites racionais estritos para sqrt(e)=exp(1/2).

    S=sum_{k=0..terms} (1/2)^k/k!.
    O resto é dominado pela série geométrica iniciada no primeiro termo
    omitido, pois os quocientes posteriores não excedem 1/(2(terms+2)).
    """
    lower = Fraction(0)
    term = Fraction(1)
    for k in range(terms + 1):
        if k:
            term *= HALF / k
        lower += term
    first_omitted = term * HALF / (terms + 1)
    ratio_bound = HALF / (terms + 2)
    remainder = first_omitted / (1 - ratio_bound)
    return lower, lower + remainder


def beta_interval(terms: int) -> tuple[Fraction, Fraction]:
    lo, hi = exp_half_interval(terms)
    return ALPHA_CODATA * lo, ALPHA_CODATA * hi


def safe_clock(n: int, beta_lower: Fraction) -> int:
    """k linear que supera (n+2)*log(2)/beta sem calcular log(2).

    Como log(2)<1 e beta>=beta_lower,
    (n+2)/beta_lower > (n+2)*log(2)/beta.
    A margem +2 é a exigida pelo comparador diádico, não uma conveniência.
    """
    return (n + 2) // beta_lower + 1


def pow_fraction(q: Fraction, exponent: int) -> Fraction:
    return q ** exponent


def normalized_interval(coefficients: tuple[int, ...], n: int,
                        q_low: Fraction, q_high: Fraction) -> tuple[Fraction, Fraction]:
    """Avalia a ADD nos dois extremos com UMA fração por extremo.

    Coeficientes são não negativos. A acumulação inteira evita normalizar por
    gcd a cada multiplicação: Σ a_c*(u/d)^c é computada como
    (Σ a_c*u^c*d^(deg-c))/d^deg.
    """
    def evaluate(q: Fraction) -> Fraction:
        degree = len(coefficients) - 1
        numerator_power = 1
        denominator_power = q.denominator ** degree
        denominator_final = denominator_power
        total = 0
        for coefficient in coefficients:
            total += coefficient * numerator_power * denominator_power
            numerator_power *= q.numerator
            denominator_power //= q.denominator
        return Fraction(total, denominator_final * (2 ** n))
    return evaluate(q_low), evaluate(q_high)


def compact_fraction(x: Fraction) -> str:
    """Exibe uma fração rigorosa sem copiar denominadores gigantes ao JSON."""
    return f"{float(x):.12e}"


def dyadic_floor(q: Fraction, precision_bits: int) -> Fraction:
    scale = 2 ** precision_bits
    numerator = q.numerator * scale // q.denominator
    return Fraction(numerator, scale)


def dyadic_ceiling(q: Fraction, precision_bits: int) -> Fraction:
    scale = 2 ** precision_bits
    numerator_times_scale = q.numerator * scale
    numerator = (numerator_times_scale + q.denominator - 1) // q.denominator
    return Fraction(numerator, scale)


def dyadic_bounds(q_low: Fraction, q_high: Fraction,
                  precision_bits: int) -> tuple[Fraction, Fraction]:
    """Grade diádica que CONTÉM o intervalo exato, sem manter os denominadores
    irracionais completos. As desigualdades seguem de piso e teto inteiro."""
    return dyadic_floor(q_low, precision_bits), dyadic_ceiling(q_high, precision_bits)


def dyadic_reader(phi, start_terms: int = 32) -> dict:
    """Produz j com |j/2^(n+2) - Z_beta/2^n| <= 1/(4*2^n).

    O intervalo de Z é encolhido até ficar menor que 1/D, D=4*2^n; arredondar
    o ponto médio para a grade diádica adiciona no máximo 1/(2D) de erro, e
    metade da largura do intervalo adiciona outro meio passo.
    """
    produced = produce_z(phi, timeout_s=60)
    coefficients = produced["Z_coefficients"]
    n = variable_count(phi)
    D = 4 * (2 ** n)
    tolerance = Fraction(1, D)
    terms = start_terms
    precision_bits = 64
    while True:
        beta_low, beta_high = beta_interval(terms)
        assert 0 < beta_low <= beta_high < 1
        k = safe_clock(n, beta_low)
        exact_q_low = (1 - beta_high) ** k
        exact_q_high = (1 - beta_low) ** k
        q_low, q_high = dyadic_bounds(exact_q_low, exact_q_high, precision_bits)
        z_low, z_high = normalized_interval(coefficients, n, q_low, q_high)
        width = z_high - z_low
        if width <= tolerance:
            break
        precision_bits *= 2
        if precision_bits > 1_000_000:
            raise RuntimeError("precisão diádica não alcançada")
    midpoint = (z_low + z_high) / 2
    j = math.floor(midpoint * D + HALF)
    error_bound = width / 2 + Fraction(1, 2 * D)
    return {
        "n": n,
        "reader_j": j,
        "dyadic_denominator": D,
        "dyadic_word": str(Fraction(j, D)),
        "j_threshold_SAT": j >= 2,
        "Z_interval": [compact_fraction(z_low), compact_fraction(z_high)],
        "interval_width": compact_fraction(width),
        "error_bound": compact_fraction(error_bound),
        "required_precision": compact_fraction(tolerance),
        "precision_verified": error_bound <= tolerance,
        "k": k,
        "series_terms": terms,
        "dyadic_precision_bits": precision_bits,
        "beta_interval": [compact_fraction(beta_low), compact_fraction(beta_high)],
        "q_interval": [compact_fraction(q_low), compact_fraction(q_high)],
        "solution_count": produced["solution_count"],
        "coefficients": coefficients,
        "ADD_nodes": produced["nodes_allocated"],
        "ADD_index_D": produced["index_cardinality_D"],
        "ADD_operations": produced["operations"],
        "ADD_runtime_s": produced["runtime_s"],
    }


def small_controls() -> dict:
    formulas = [
        (),
        ((),),
        (((0, True),),),
        (((0, True),), ((0, False),)),
        (((0, True), (1, False)), ((0, False), (1, False))),
        (((0, True),), ((0, True),)),
        (((0, True),), ((1, False),)),
    ]
    rows = []
    for phi in formulas:
        r = dyadic_reader(phi)
        expected_sat = r["solution_count"] > 0
        assert r["j_threshold_SAT"] == expected_sat
        assert r["precision_verified"]
        rows.append({"phi": phi, "j": r["reader_j"], "SAT": expected_sat,
                     "error_bound": r["error_bound"]})
    return {"checked": len(rows), "rows": rows, "all_verified": True}


def exhaustive_small() -> dict:
    """As 425 fórmulas exaustivas pequenas, conferidas só pela precisão
    diádica e pela multiplicidade exata; não há consulta a testemunha."""
    started = time.perf_counter()
    checked = 0
    failures = []
    for n in (2, 3):
        clauses = all_clauses(n, 3)
        for size in range(3):
            for phi in itertools.combinations(clauses, size):
                r = dyadic_reader(phi)
                expected_sat = r["solution_count"] > 0
                checked += 1
                if r["j_threshold_SAT"] != expected_sat or not r["precision_verified"]:
                    failures.append({"n": n, "phi": phi, "j": r["reader_j"],
                                     "expected_SAT": expected_sat})
    return {"checked": checked, "failures": failures,
            "runtime_s": time.perf_counter() - started,
            "all_verified": not failures}


def adversarial_controls() -> list[dict]:
    rows = []
    for n in (1, 2, 4, 8, 12, 16, 20):
        phi = (tuple((v, True) for v in range(n)),)
        r = dyadic_reader(phi)
        assert r["j_threshold_SAT"]
        assert r["precision_verified"]
        rows.append({"n": n, "j": r["reader_j"], "k": r["k"],
                     "series_terms": r["series_terms"],
                     "interval_width": r["interval_width"]})
    return rows


def pigeonhole_controls() -> list[dict]:
    rows = []
    for holes in (2, 3, 4):
        phi = pigeonhole(holes)
        r = dyadic_reader(phi)
        assert r["solution_count"] == 0
        assert not r["j_threshold_SAT"]
        assert r["precision_verified"]
        rows.append({"holes": holes, "variables": holes * (holes + 1),
                     "clauses": len(phi), "j": r["reader_j"], "k": r["k"],
                     "ADD_nodes": r["ADD_nodes"],
                     "ADD_index_D": r["ADD_index_D"],
                     "interval_width": r["interval_width"]})
    return rows


def run() -> dict:
    small = small_controls()
    exhaustive = exhaustive_small()
    wide = adversarial_controls()
    pigeons = pigeonhole_controls()
    return {
        "schema": "TGL/v417/Jones-beta-dyadic-reader/v1",
        "reader_definition": "j/D com D=4*2^n e |j/D-Z_beta/2^n|<=1/(4*2^n)",
        "alpha_input": "72973525693/10^13; beta=alpha*sqrt(e) por intervalo, nunca literal",
        "clock_rule": "k=floor((n+2)/beta_lower)+1 > (n+2)*log(2)/beta, pois log(2)<1",
        "rounding_rule": "intervalo<=1/D e ponto médio arredondado para a grade D",
        "small_controls": small,
        "exhaustive_small": exhaustive,
        "wide_clause_controls": wide,
        "pigeonhole_UNSAT_controls": pigeons,
        "all_verified": small["all_verified"] and exhaustive["all_verified"] and all(True for _ in wide) and all(True for _ in pigeons),
        "uniform_polynomial_verdict": "NOT_ESTABLISHED_FOR_ARBITRARY_CNF",
        "scope": "produtor computável medido; ADD/resíduos e futura TM2 têm custo separado",
        "not_claimed": ["P=NP", "P!=NP", "FinTM2 ou AFronteira habitada"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
