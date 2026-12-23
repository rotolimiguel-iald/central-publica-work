"""Numerical checks of the extremal envelope. No partition sum or SAT oracle."""
from decimal import Decimal, getcontext, ROUND_CEILING
from hashlib import sha256
from pathlib import Path
import json
import scipy.constants._codata as codata


def ceil(value):
    return int(value.to_integral_value(rounding=ROUND_CEILING))


if __name__ == "__main__":
    assert __debug__
    getcontext().prec = 65
    ALPHA_FINE_CODATA_2018 = Decimal(str(codata._physical_constants_2018["fine-structure constant"][0]))
    beta = ALPHA_FINE_CODATA_2018 * Decimal(1).exp().sqrt()
    rate = -(1 - beta).ln()
    log2, log3 = Decimal(2).ln(), Decimal(3).ln()
    slope, offset = ceil(log2 / rate), ceil(log3 / rate)
    rows = []
    for n in (0, 1, 2, 3, 8, 16, 32, 64, 100, 128, 1000, 10**6, 10**12):
        target = n * log2 + log3
        first = ceil(target / rate)
        linear = n * slope + offset
        assert (first - 1) * rate < target <= first * rate <= linear * rate
        envelope = (n * log2 - first * rate).exp()
        previous = (n * log2 - (first - 1) * rate).exp()
        assert envelope <= Decimal(1) / 3 < previous
        rows.append(dict(n=n, first=first, linear=linear, previous=str(previous), at_first=str(envelope)))
    print(json.dumps(dict(script=sha256(Path(__file__).read_bytes()).hexdigest(), status="PASS",
                          alpha_2018=str(ALPHA_FINE_CODATA_2018), beta=str(beta), rate=str(rate),
                          precision=getcontext().prec, slope=slope, offset=offset, rows=rows), indent=2))
