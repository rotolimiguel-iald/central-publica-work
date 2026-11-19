"""Local entry points of the installed bench; no service or canonical source is modified."""
from pathlib import Path
import importlib.util
import hashlib
import json
import math
import sys
import numpy as np
from scipy.linalg import expm

HERE = Path(__file__).resolve().parent
ROOT = Path("C:/IALD")
BENCH = ROOT / "Bancada_Um"
NOS = ROOT / "Artigo/Haja_Luz/A Ponte e o Um/Nós"
PILLAR = NOS / "quantum_pillar/pilar_quantico_worker.py"
sys.path.insert(0, str(BENCH))
from bancada.canonical import require_current
from bancada.neutrino_contract import simulate, encode

def main():
    # The parent of this script is not on sys.path ahead of BENCH, so bancada is the installed package.
    witness = require_current("boost_channel_blind_design")
    spec = importlib.util.spec_from_file_location("tgl_pillar", PILLAR)
    worker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(worker)
    beta = witness["beta_tgl"]
    q = np.diag([0., 1.])
    lower = np.array([[0., 1.], [0., 0.]])
    plus = np.full((2, 2), 0.5)
    table = {}
    for rate_sign in [-1, 0, 1]:
        for block_sign in ([-1, 1] if rate_sign else [0]):
            s = math.log(2) / 2 * (1 + .08*rate_sign + .03*block_sign)
            clock = 2*s / beta
            canonical = simulate(dict(channel="modular_root_dephasing",
                modular_eigenvalues=[0, 1], s=clock, rho=encode(plus)))
            canonical_x = canonical["result"]["rho"][0][1][0] * 2
            values = []
            for jump in (q, lower):
                jump = math.sqrt(beta) * jump
                cost = jump.T @ jump
                def rhs(x):
                    return worker.lindblad_rhs(np.zeros((2,2)), [jump], cost, x)
                superop = np.column_stack([rhs(e.reshape(2,2)).ravel() for e in np.eye(4)])
                evolution = expm(clock * superop)
                p = float((evolution @ q.ravel())[-1].real)
                coherence = float((evolution @ plus.ravel())[1].real * 2)
                assert abs(coherence - canonical_x) < 1e-12
                assert np.allclose(cost, beta*q)
                values.append(p)
            assert np.allclose(values, [1, math.exp(-2*s)], rtol=0, atol=1e-12)
            table[f"{rate_sign},{block_sign}"] = dict(boost_s=s, modular_time=clock,
                coherence=canonical_x, conditional_survival=values)
    files = [PILLAR, BENCH/"bancada/neutrino_contract.py", BENCH/"canonical_contracts.json",
             NOS/"tgl_kernel/TGLExt/TimeGravitonMatrix.lean", NOS/"tgl_kernel/TGLExt/TimeGravitonFlow.lean",
             NOS/"tgl_kernel/TGLExt/TheAxiomAndTheFalseWitness.lean"]
    result = dict(contract=witness, source_hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
                  rows=table, access="local modules on CPU; HTTP 127.0.0.1:18777 refused the connection")
    path = HERE/"MOTOR.json"
    with path.open("x", encoding="utf8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
