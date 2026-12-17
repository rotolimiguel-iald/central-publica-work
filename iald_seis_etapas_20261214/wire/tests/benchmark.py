"""Repeat pinned lab vectors. No input path from a client and no server/network."""
import base64
import json
from pathlib import Path
import statistics
import subprocess
import sys
import time

from build_acom import ROOT, LAB, sha, load_exact, baseline, save_json, APP

sys.path[:0] = [str(ROOT / "stage"), str(ROOT / "baseline")]
import iald_pilot_wire as pilot


def median(values):
    return round(statistics.median(values), 4)


def vectors():
    # Only the fixture construction portion of the reviewed synthetic generator.
    original = (LAB / "codec.mjs").read_text("utf-8")
    assert original.count(" const cost=[]") == 1
    code = original[:original.index(" const cost=[]")] + " console.log(Buffer.from(raw).toString('base64'))\n}"
    code = code.replace("file:///C:/IALD/projetos_pyhton/IALD/app/chat_wire_codec.mjs",
                        (ROOT / "baseline/app/chat_wire_codec.mjs").as_uri())
    lines = subprocess.check_output(["node","--input-type=module","-e",code],cwd=ROOT).splitlines()
    info = json.loads((LAB / "ENVELOPE.json").read_bytes())
    assert len(lines) == len(info["rows"]) == 3
    for encoded, row in zip(lines,info["rows"]):
        data = base64.b64decode(encoded, validate=True)
        assert sha(data) == row["sha256"] and len(data) == row["raw"]
        yield data, row


def bench():
    old = json.loads((ROOT / "BASELINE.json").read_bytes())
    assert baseline() == old
    auto, codec = load_exact()
    rows = []
    for raw, reference in vectors():
        obj = json.loads(raw)
        account, rid, conv = obj["account"], obj["request_id"], obj["iald_conv"]
        binding = dict(kind="request", request_id=rid, conversation=conv)
        samples = []
        for _ in range(6):
            start = time.perf_counter_ns()
            blob, report = auto.compress_auto(raw, name="input.json", fidelity="exata")
            env = dict(protocol="iald-byte-envelope/1", codec="acom-exata-base64", scope=account,
                       binding=binding, raw_bytes=len(raw), sha256=sha(raw),
                       data=base64.b64encode(blob).decode())
            packet = pilot.dump(dict(account=account,request_id=rid,iald_conv=conv,iald_transport=env))
            received = json.loads(packet)["iald_transport"]
            local_blob = base64.b64decode(received["data"],validate=True)
            assert local_blob == blob
            recovered, _, meta = codec.decompress_file(local_blob)
            assert recovered == raw and sha(recovered) == received["sha256"] and report.lossless and meta["verified"]
            samples.append((time.perf_counter_ns()-start)/1e6)
        assert len(packet) == reference["acom_full_bytes"]
        sample = median(samples[1:])
        saved = reference["current_wire"]-len(packet)
        rows.append(dict(name=reference["name"],sha256=sha(raw),raw=len(raw),current=reference["current_wire"],
                         experimental=len(packet),exact=True,backend=report.backend,roundtrip_ms=sample,
                         delta_bytes=saved,ideal_saving_ms_at_1Mbps=round(saved*8/1000,4),
                         margin_ms_vs_zero_legacy_cpu=round(saved*8/1000-sample,4)))
    times = []
    for _ in range(8):
        start = time.perf_counter_ns()
        bases = pilot.load_bases(APP / "TRUSTED_PREFIXES.json")
        times.append((time.perf_counter_ns()-start)/1e6)
        assert len(bases) == 2
    return dict(status="PASS", runs=5, warmup=1, lab=rows,
                base_pair_load_ms_median=median(times[1:]),base_pair_load_runs=7,
                scope="Synthetic local ACOM exact container plus experimental envelope. Legacy bytes from pinned v417. Link scenario only. No generic ACOM on HTTP.")


if __name__ == "__main__":
    result = bench()
    print(json.dumps(result))
    if "--save" in sys.argv:
        save_json("BENCHMARK.json", result)

