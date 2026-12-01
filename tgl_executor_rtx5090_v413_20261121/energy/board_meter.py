"""Read-only NVML board telemetry. Importing this module does not load a driver."""
import argparse
import ctypes as ct
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import statistics
import time

DLL = Path("C:/Windows/System32/nvml.dll")
HEADER = Path("C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v13.1/include/nvml.h")
PCI = "0000:81:00.0"
UINT = ct.c_uint
U64 = ct.c_ulonglong
HANDLE = ct.c_void_p
NS = 1_000_000_000


class MeterError(RuntimeError):
    pass


def pin(path):
    with path.open("rb") as file:
        return dict(path=str(path.resolve()), sha256=hashlib.file_digest(file, "sha256").hexdigest())


class BoardMeter:
    """Energy in mJ, board power and limits in mW. No setters or CUDA API."""

    def __init__(self, pci=PCI, expected_uuid=None):
        self.pci = pci
        self.expected_uuid = expected_uuid
        self.handle = HANDLE()
        self.opened = False

    def __enter__(self):
        self.lib = ct.CDLL(str(DLL), winmode=0x800)
        self.functions = {}
        signatures = {
            "nvmlInit_v2": (), "nvmlShutdown": (),
            "nvmlDeviceGetHandleByPciBusId_v2": (ct.c_char_p, ct.POINTER(HANDLE)),
            "nvmlDeviceGetUUID": (HANDLE, ct.POINTER(ct.c_char), UINT),
            "nvmlDeviceGetName": (HANDLE, ct.POINTER(ct.c_char), UINT),
            "nvmlDeviceGetTotalEnergyConsumption": (HANDLE, ct.POINTER(U64)),
            "nvmlDeviceGetPowerUsage": (HANDLE, ct.POINTER(UINT)),
            "nvmlDeviceGetPowerManagementLimitConstraints": (HANDLE, ct.POINTER(UINT), ct.POINTER(UINT)),
            "nvmlDeviceGetPowerManagementLimit": (HANDLE, ct.POINTER(UINT)),
            "nvmlDeviceGetEnforcedPowerLimit": (HANDLE, ct.POINTER(UINT)),
            "nvmlDeviceGetPowerManagementDefaultLimit": (HANDLE, ct.POINTER(UINT)),
            "nvmlSystemGetDriverVersion": (ct.POINTER(ct.c_char), UINT),
        }
        for name, args in signatures.items():
            fn = getattr(self.lib, name, None)
            if fn is not None:
                fn.argtypes, fn.restype = args, ct.c_int
                self.functions[name] = fn
        self._call("nvmlInit_v2")
        self.opened = True
        try:
            self._call("nvmlDeviceGetHandleByPciBusId_v2", self.pci.encode("ascii"), ct.byref(self.handle))
            self.uuid = self._string("nvmlDeviceGetUUID", self.handle)
            self.name = self._string("nvmlDeviceGetName", self.handle)
            if "RTX 5090" not in self.name or (self.expected_uuid and self.uuid != self.expected_uuid):
                raise MeterError(f"GPU identity mismatch: {self.pci} {self.name} {self.uuid}")
        except BaseException:
            self.__exit__(None, None, None)
            raise
        return self

    def __exit__(self, *_):
        if self.opened:
            self.opened = False
            self._call("nvmlShutdown")

    def _call(self, name, *args):
        if name not in self.functions:
            raise MeterError(f"{name}: missing symbol")
        rc = self.functions[name](*args)
        if rc:
            raise MeterError(f"{name}: NVML rc={rc}")

    def _string(self, name, *args):
        buf = ct.create_string_buffer(128)
        self._call(name, *args, buf, len(buf))
        return buf.value.decode("ascii")

    def _value(self, name, dtype=UINT):
        if not self.opened:
            raise MeterError("NVML meter closed")
        value = dtype()
        self._call(name, self.handle, ct.byref(value))
        return value.value

    def energy_mark(self):
        start = time.perf_counter_ns()
        value = self._value("nvmlDeviceGetTotalEnergyConsumption", U64)
        return dict(uuid=self.uuid, before_ns=start, after_ns=time.perf_counter_ns(), energy_mj=value)

    def power_mw(self):
        return self._value("nvmlDeviceGetPowerUsage")

    def configured_limit_mw(self):
        return self._value("nvmlDeviceGetPowerManagementLimit")

    def enforced_limit_mw(self):
        return self._value("nvmlDeviceGetEnforcedPowerLimit")

    def limit_range_mw(self):
        low, high = UINT(), UINT()
        self._call("nvmlDeviceGetPowerManagementLimitConstraints", self.handle, ct.byref(low), ct.byref(high))
        return [low.value, high.value]


def board_interval(first, last, formulas):
    """Only for two marks of one open session with uninterrupted GPU identity/driver."""
    if type(formulas) is not int or formulas <= 0 or first["uuid"] != last["uuid"]:
        raise MeterError("Invalid workload or board identity")
    t0, t1 = first["before_ns"], first["after_ns"]
    t2, t3 = last["before_ns"], last["after_ns"]
    if not t0 <= t1 <= t2 <= t3 or t2 - t1 < NS:
        raise MeterError("Require at least one full second between completed and next energy read")
    delta = last["energy_mj"] - first["energy_mj"]
    if delta <= 0:
        raise MeterError("Energy counter reset or did not advance")
    return dict(board_j=delta / 1000, board_j_per_formula=delta / (1000 * formulas),
                elapsed_lower_s=(t2 - t1) / NS, elapsed_upper_s=(t3 - t0) / NS)


def observed_changes(samples, field):
    rows = [(r["elapsed_ns"], r[field]) for r in samples if r[field] is not None]
    changes = [(t, v - prev) for (_, prev), (t, v) in zip(rows, rows[1:]) if v != prev]
    intervals = [(b[0] - a[0]) / 1e6 for a, b in zip(changes, changes[1:])]
    return dict(valid=len(rows), changes=len(changes),
                min_abs_observed_step=min((abs(d) for _, d in changes), default=None),
                median_interchange_ms=statistics.median(intervals) if intervals else None,
                decreases=sum(d < 0 for _, d in changes))


def probe(seconds=2.5, period_ms=10):
    if not 1 <= seconds <= 10 or not 5 <= period_ms <= 100:
        raise ValueError("Passive probe accepts 1..10 seconds and 5..100 ms polling")
    errors = {}
    def read(key, fn):
        try:
            return fn()
        except MeterError as exc:
            errors.setdefault(key, set()).add(str(exc))
            return None
    with BoardMeter() as meter:
        meta = dict(pci=meter.pci, uuid=meter.uuid, model=meter.name,
                    driver=meter._string("nvmlSystemGetDriverVersion"),
                    configured_limit_mw=read("configured_limit", meter.configured_limit_mw),
                    enforced_limit_mw=read("enforced_limit", meter.enforced_limit_mw),
                    default_limit_mw=read("default_limit", lambda: meter._value("nvmlDeviceGetPowerManagementDefaultLimit")),
                    limit_range_mw=read("limit_range", meter.limit_range_mw))
        begin = time.perf_counter_ns()
        rows = []
        while True:
            energy = read("energy", meter.energy_mark)
            power = read("power", meter.power_mw)
            elapsed = time.perf_counter_ns() - begin
            rows.append(dict(elapsed_ns=elapsed, energy_mj=energy["energy_mj"] if energy else None, power_mw=power))
            if elapsed >= seconds * NS:
                break
            time.sleep(period_ms / 1000)
    return dict(schema=1, scope="passive_board_capabilities_only", utc=datetime.now(timezone.utc).isoformat(),
                source=pin(Path(__file__)), nvml=pin(DLL), sdk_header=pin(HEADER) if HEADER.exists() else None,
                device=meta, requested_poll_ms=period_ms,
                energy=observed_changes(rows, "energy_mj"), power=observed_changes(rows, "power_mw"),
                errors={k: sorted(v) for k, v in errors.items()}, samples=rows,
                notes="Polling steps are observations, not accuracy or intrinsic resolution. PowerUsage is a 1 s board average on this architecture. No workload attribution.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipt", type=Path, help="create-only JSON output instead of stdout")
    args = parser.parse_args()
    result = probe()
    if args.receipt:
        with args.receipt.open("x", encoding="utf-8") as out:
            json.dump(result, out, indent=2)
            out.write("\n")
        print(json.dumps({k: result[k] for k in ("device", "energy", "power", "errors")}))
    else:
        print(json.dumps(result, indent=2))
