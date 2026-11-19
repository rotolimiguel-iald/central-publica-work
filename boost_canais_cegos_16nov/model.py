"""Joint count model. Each element of the 16-vector is a block-level fraction."""
import itertools
import json
from pathlib import Path
import numpy as np
from scipy.stats import binom

HERE = Path(__file__).resolve().parent
BLOCKS = 8
SHOTS = 32
REPEATS = 2000
SETTINGS = list(itertools.product((-1,1), repeat=5))
ROWS = json.loads((HERE/"MOTOR.json").read_text(encoding="utf8"))["rows"]

def probabilities(channel):
    # (global nuisance state, local drift, sham/active)
    out = np.empty((len(SETTINGS), 2, 2))
    for i, (preparation, readout, background, strength, bias) in enumerate(SETTINGS):
        for j, drift in enumerate((-1, 1)):
            prep = .965 + .012*preparation + .006*drift
            survival = .96 + .018*background + .008*drift
            false_one = .025 + .008*readout + .003*drift
            false_zero = .040 + .012*readout + .004*drift
            target = ROWS[f"{strength},{drift}"]["conditional_survival"][channel]
            populations = np.array([1., target]) * prep * survival
            out[i,j] = false_one + (1-false_one-false_zero)*populations + np.array([1.,-1.])*.012*bias
    assert ((out > 0) & (out < 1)).all()
    return out

def covariance(probs, shots):
    conditional_mean = probs.mean(axis=1)
    center = conditional_mean.mean(axis=0)
    local = probs - conditional_mean[:,None,:]
    within = np.einsum("gba,gbc->ac", local, local)/(probs.shape[0]*probs.shape[1])
    common = np.cov(conditional_mean.T, bias=True)
    shot_noise = np.diag((probs*(1-probs)).mean(axis=(0,1))/shots)
    return np.tile(common, (BLOCKS, BLOCKS)) + np.kron(np.eye(BLOCKS), within + shot_noise), center

def difference_law(probs, shots):
    # Per-run distribution of the INTEGER total count(sham)-count(active).
    counts = np.arange(shots+1)
    result = []
    for state in probs:
        block = np.mean([np.convolve(binom.pmf(counts, shots, p[0]),
                                     binom.pmf(counts, shots, p[1])[::-1]) for p in state], axis=0)
        run = np.array([1.])
        for _ in range(BLOCKS):
            run = np.convolve(run, block)
        assert abs(run.sum()-1.) < 2e-12
        result.append(run/run.sum())
    return np.array(result)
