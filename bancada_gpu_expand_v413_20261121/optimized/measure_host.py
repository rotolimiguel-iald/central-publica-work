"""Paired CPU diagnosis of normalization and input packing, stopping at the native call."""
import hashlib
import importlib.util
import json
import random
import statistics
import sys
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sat_exact as candidate
from host_controls import control_batch


class Packed(Exception):
    pass


def stop_before_native(*args):
    raise Packed()


def measure(mod, forms, chunk, digest):
    reader = mod.Native.__new__(mod.Native)
    reader.mode, reader.run = "C", stop_before_native
    begin = time.perf_counter_ns()
    rows, _, actual = mod._normalize({"formulas": forms}, "C")
    normalized = time.perf_counter_ns()
    for at in range(0, len(rows), chunk):
        try:
            reader.evaluate(rows[at:at+chunk], None)
        except Packed:
            pass
        else:
            raise AssertionError("Missing ABI interception")
    finished = time.perf_counter_ns()
    assert actual == digest
    return [(normalized-begin)/1e6, (finished-normalized)/1e6, (finished-begin)/1e6]


def main():
    old = HERE.parent / "runtime/sat_exact.py"
    spec = importlib.util.spec_from_file_location("frozen_bench", old)
    baseline = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = baseline
    spec.loader.exec_module(baseline)
    result = {"scope": "Wall clock CPU da normalização e empacotamento até a fronteira da ABI. "
                        "A coleta exclui CUDA e a validação do retorno nativo.",
              "fields_ms": ["normalization", "packing_to_ABI", "sum"],
              "modules": {m.__name__: hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()
                          for m in (baseline, candidate)}, "cells": []}
    for size in (64, 1024):
        for unique in (False, True):
            seed = 413000 + size + int(unique)
            forms, expected = control_batch(31, size, unique=unique, seed=seed)
            digest = hashlib.sha256(json.dumps(forms, sort_keys=True, separators=(",",":")).encode()).hexdigest()
            for chunk in sorted({64,size}):
                times = [[],[]]
                models = (baseline,candidate)
                for m in models:
                    measure(m, forms, chunk, digest)
                order = [0, 1] * 10
                random.Random(seed+chunk).shuffle(order)
                for first in order:
                    for arm in (first, 1-first):
                        times[arm].append(measure(models[arm], forms, chunk, digest))
                gains = [1-b[2]/a[2] for a,b in zip(*times,strict=True)]
                result["cells"].append(dict(n=31,size=size,chunk=chunk,unique=unique,seed=seed,
                    formula_count=len(expected),distinct=len({json.dumps(f,sort_keys=True) for f in forms}),
                    input_sha256=digest, order=order, paired_ms=times,
                    median_ms=[[statistics.median(c) for c in zip(*arm)] for arm in times],
                    median_paired_gain=statistics.median(gains),positive=sum(v>0 for v in gains)))
    with (HERE/"HOST_CPU_PAIRS.json").open("x",encoding="utf-8") as stream:
        json.dump(result,stream,indent=2,ensure_ascii=False)


if __name__ == "__main__":
    with patch("ctypes.CDLL",side_effect=AssertionError("GPU forbidden")):
        main()
