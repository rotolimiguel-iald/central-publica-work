"""ctypes binding for the isolated integer frontier reader. Import is GPU-free."""
import ctypes as ct
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter_ns

U32 = ct.c_uint32
U64 = ct.c_uint64
P32 = ct.POINTER(U32)
P64 = ct.POINTER(U64)
Times = ct.c_float * 5


class Stats(ct.Structure):
    _fields_ = [
        ("width", U32), ("domain_width", U32), ("active_variables", U32),
        ("max_cells", U32), ("states", U64), ("transitions", U64),
        ("expanded_terms", U64), ("table_bytes", U64),
    ]

    def as_dict(self):
        return {name: getattr(self, name) for name, _ in self._fields_}


@dataclass
class Encoded:
    n: int
    count: int
    offsets: object
    positive: object
    negative: object

    @property
    def arguments(self):
        return self.n, self.count, self.offsets, self.positive, self.negative


@dataclass(frozen=True)
class Prepared:
    token: int
    count: int
    stats: tuple
    preparation: dict


def timing(values, start, stop):
    return dict(wall_ms=(stop - start) / 1e6, h2d_ms=values[0],
                compute_ms=values[1], d2h_ms=values[2], plan_ms=values[3],
                prep_ms=values[3], sync_ms=values[4])


class Frontier:
    """One owner per DLL/process. Full or new prepare invalidates the old token."""

    def __init__(self, path=None):
        self.dll = ct.CDLL(str(Path(path or Path(__file__).with_name("frontier_reader.dll")).resolve()))
        fp = ct.POINTER(ct.c_float)
        sp = ct.POINTER(Stats)
        inputs = [ct.c_int, ct.c_int, P32, P32, P32]
        self.dll.frontier_init.argtypes = [ct.c_char_p]
        self.dll.frontier_batch.argtypes = inputs + [ct.c_int, P64, sp, fp]
        self.dll.frontier_prepare.argtypes = inputs + [P64, sp, fp]
        self.dll.frontier_prepared.argtypes = [U64, ct.c_int, ct.c_int, P64, fp]
        self.dll.frontier_memory.argtypes = [P64]
        self.dll.frontier_error.argtypes = []
        self.dll.frontier_error.restype = ct.c_char_p
        self.dll.frontier_close.argtypes = []
        self.checked(self.dll.frontier_init(b"0000:81:00.0"))

    def checked(self, status):
        if status:
            raise RuntimeError(self.dll.frontier_error().decode("utf-8", "replace"))

    @staticmethod
    def prep(rows):
        """Encode only n and clauses, preserving variable labels and clause order."""
        if not 1 <= len(rows) <= 65535:
            raise ValueError("Expected 1..65535 formulas")
        n = rows[0]["n"]
        if not isinstance(n, int) or not 0 <= n <= 24:
            raise ValueError("Expected 0..24 variables")
        offsets, pos, neg = [0], [], []
        for row in rows:
            if row["n"] != n:
                raise ValueError("Mixed dimensions in batch")
            for clause in row["clauses"]:
                p = q = 0
                for lit in clause:
                    if not isinstance(lit, int) or not 1 <= abs(lit) <= n:
                        raise ValueError("Literal outside this formula")
                    if lit > 0:
                        p |= 1 << (lit - 1)
                    else:
                        q |= 1 << (-lit - 1)
                pos.append(p)
                neg.append(q)
            if len(pos) > 0xffffffff:
                raise OverflowError("Clause offset exceeds uint32")
            offsets.append(len(pos))
        return Encoded(n, len(rows), (U32 * len(offsets))(*offsets),
                       (U32 * len(pos))(*pos), (U32 * len(neg))(*neg))

    @staticmethod
    def _repeats(value):
        if not isinstance(value, int) or not 1 <= value <= 0x7fffffff:
            raise ValueError("Invalid repeat count")
        return value

    def eval(self, arm, batch, repeats=1):
        if arm != "C":
            raise ValueError("Expected arm C")
        out, stats, times = (U64 * batch.count)(), (Stats * batch.count)(), Times()
        repeats = self._repeats(repeats)
        start = perf_counter_ns()
        rc = self.dll.frontier_batch(*batch.arguments, repeats, out, stats, times)
        stop = perf_counter_ns()
        self.checked(rc)
        metrics = timing(times, start, stop)
        metrics["formulas"] = [s.as_dict() for s in stats]
        return list(out), metrics

    def prepare(self, batch):
        stats, times, token = (Stats * batch.count)(), Times(), U64()
        start = perf_counter_ns()
        rc = self.dll.frontier_prepare(*batch.arguments, ct.byref(token), stats, times)
        stop = perf_counter_ns()
        self.checked(rc)
        return Prepared(token.value, batch.count, tuple(s.as_dict() for s in stats),
                        timing(times, start, stop))

    def eval_prepared(self, prepared, repeats=1):
        out, times = (U64 * prepared.count)(), Times()
        repeats = self._repeats(repeats)
        start = perf_counter_ns()
        rc = self.dll.frontier_prepared(prepared.token, prepared.count, repeats, out, times)
        stop = perf_counter_ns()
        self.checked(rc)
        return list(out), timing(times, start, stop)

    def memory(self):
        values = (U64 * 5)()
        self.checked(self.dll.frontier_memory(values))
        return dict(zip(("device_bytes", "pinned_bytes", "shared_bytes_per_block",
                         "charged_bytes", "peak_charged_bytes"), values))

    def close(self):
        self.checked(self.dll.frontier_close())

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
