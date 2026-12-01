"""Runner API for this batch: beta(), clock(n), check(case_id, j) -> bool."""
from functools import cache
import hashlib
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "rtx5090_ab_v413_20261121"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_previous():
    path = OLD / "oracle.py"
    receipt = json.loads((OLD / "CPU_REFERENCE.json").read_bytes())
    if sha(path) != receipt["oracle_sha256"]:
        raise ValueError("previous CPU oracle pin mismatch")
    spec = importlib.util.spec_from_file_location("v413_cpu_reference", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


previous = load_previous()
beta = previous.beta
clock = previous.clock
BETA_TGL = beta()


@cache
def rows():
    ref = json.loads((HERE / "CPU_REFERENCE.json").read_bytes())
    if (ref["corpus_sha256"] != sha(HERE / "corpus.json")
            or ref["oracle_sha256"] != sha(Path(__file__))
            or ref["previous_oracle_sha256"] != sha(OLD / "oracle.py")):
        raise ValueError("batch reference pin mismatch")
    return ref["cases"]


def check(case_id, j):
    return previous.evaluate(rows()[case_id], j)
