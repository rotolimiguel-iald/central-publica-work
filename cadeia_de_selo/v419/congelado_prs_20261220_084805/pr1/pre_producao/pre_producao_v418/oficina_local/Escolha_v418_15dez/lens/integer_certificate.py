"""Exact rational interval check for both schedule coefficients at nominal alpha."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import math
import scipy.constants._codata as codata


def bounds(n):
    # Expand exp(1/2) through degree n. Subsequent ratios are at most 1/(2*(n+2)).
    first = lambda j: Fraction(1, 2**j * math.factorial(j))
    lo = sum(first(j) for j in range(n+1))
    hi = lo + first(n+1) / (1 - Fraction(1, 2*(n+2)))
    return lo, hi


def exact_check(divisor, q_lower, q_upper):
    k = 1
    while q_upper**k * divisor > 1:
        k += 1
    assert q_lower**(k-1) * divisor > 1
    assert q_upper**k * divisor < 1
    return dict(divisor=divisor, first=k,
                predecessor_lower_gt=True, current_upper_lt=True)


if __name__ == "__main__":
    assert __debug__
    ALPHA_FINE_CODATA_2018 = Fraction(str(codata._physical_constants_2018["fine-structure constant"][0]))
    lo, hi = bounds(12)
    q_lower, q_upper = 1 - ALPHA_FINE_CODATA_2018 * hi, 1 - ALPHA_FINE_CODATA_2018 * lo
    assert 0 < q_lower < q_upper < 1
    print(json.dumps(dict(script=sha256(Path(__file__).read_bytes()).hexdigest(),
                          status="PASS", alpha_nominal=str(ALPHA_FINE_CODATA_2018),
                          factor_lower=str(q_lower), factor_upper=str(q_upper),
                          coefficients=[exact_check(d, q_lower, q_upper) for d in (2,3)]), indent=2))
