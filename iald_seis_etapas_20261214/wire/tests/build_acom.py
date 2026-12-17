"""Offline ACOM build. No user data, network, code from JS, or HTTP input."""
import base64
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
import time
import statistics

ROOT = Path(__file__).resolve().parents[1]
APP = Path("C:/IALD/projetos_pyhton/IALD")
CENTRAL = Path("C:/IALD/Central de Patentes")
LAB = CENTRAL / "work/iald_v417_20261214/EXPERIENCIA"
DEVICE = CENTRAL / "patents/BR102025026951-1_ACOM/dispositivo"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(name, raw):
    dest = ROOT / name
    if dest.exists():
        if dest.read_bytes() == raw:
            return
        raise FileExistsError(dest)
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    with tmp.open("xb") as f:
        f.write(raw)
    assert tmp.read_bytes() == raw
    tmp.rename(dest)


def save_json(name, obj):
    save(name, (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode())


def load_exact():
    pins = json.loads((LAB / "ENVELOPE.json").read_bytes())["pins"]
    for name in ("acom_codec", "acom_auto"):
        path = DEVICE / (name + ".py")
        data = path.read_bytes()
        if sha(data) != pins[name]:
            raise RuntimeError("ACOM pin mismatch")
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        exec(compile(data, str(path), "exec"), module.__dict__)
    return module, sys.modules["acom_codec"]


def baseline():
    paths = ["app/iald_transport.mjs", "app/chat_wire_codec.mjs", "chat_wire_codec.py",
             "iald_chat_jobs.py", "iald_web_server.py", "app/iald.js", "psinet_engine.py",
             "TRUSTED_PREFIXES.json", "app/kernel_prompt.js", "app/kernel_prompt_loja.js",
             "iald_jev_office_gateway.py"]
    pins = {name: sha((APP / name).read_bytes()) for name in paths}
    for name in paths[:4]:
        assert sha((ROOT / "baseline" / name).read_bytes()) == pins[name]
    for name in ("iald_pilot_wire.py", "iald_wire_bases.py", "app/iald_pilot_wire.mjs"):
        assert not (APP / name).exists()
        pins[name] = None
    external = {str(path): sha(path.read_bytes()) for path in (
        LAB / "CADERNO.md", LAB / "ENVELOPE.json", LAB / "codec.mjs",
        LAB / "envelope.py", DEVICE / "acom_codec.py", DEVICE / "acom_auto.py",
        ROOT.parent / "CLAIM_wire.json", ROOT.parent / "SESSION_REFERENCE.json")}
    return dict(app=str(APP), sources=pins, references=external)


def build():
    initial = baseline()
    auto, codec = load_exact()
    raw_manifest = (APP / "TRUSTED_PREFIXES.json").read_bytes()
    manifest = json.loads(raw_manifest)
    assert manifest["schema"] == "jev-office-trusted-prefixes/v1"
    code = ['"""Generated trusted ACOM bases. Server only. Never ship in mobile resources."""',
            'MANIFEST_SHA256 = "' + sha(raw_manifest) + '"', 'PACKS = (']
    rows = []
    for name, symbol in (("kernel_prompt.js", "SYSTEM_PROMPT"),
                         ("kernel_prompt_loja.js", "SYSTEM_PROMPT_LOJA")):
        source = (APP / "app" / name).read_text("utf-8")
        matches = re.findall("^export const " + symbol + r" = (.+);$", source, re.M)
        assert len(matches) == 1
        prefix = re.sub(r"/no_think\s*$", "", json.loads(matches[0]))
        raw = prefix.encode()
        assert {"chars": len(prefix), "sha256": sha(raw)} in manifest["bases"]
        times = []
        for _ in range(4):
            tick = time.perf_counter_ns()
            blob, report = auto.compress_auto(raw, name="base.txt", fidelity="exata")
            recovered, _, meta = codec.decompress_file(blob)
            times.append((time.perf_counter_ns() - tick) / 1e6)
            assert report.lossless and recovered == raw and meta["verified"]
        header, _ = codec._unpack(blob)
        assert header["ontological_stage"] == "identity"
        code.append("    " + repr((sha(raw), len(prefix), sha(blob), base64.b64encode(blob).decode())) + ",")
        rows.append(dict(source=name, sha256=sha(raw), chars=len(prefix), raw_bytes=len(raw),
                         container_bytes=len(blob), container_sha256=sha(blob), exact=True,
                         backend=report.backend, build_roundtrip_ms=statistics.median(times[1:])))
    assert initial == baseline()
    save_json("BASELINE.json", initial)
    save("stage/iald_wire_bases.py", ("\n".join(code + [")"]) + "\n").encode())
    save_json("PACKS.json", rows)
    print([(row["source"], row["raw_bytes"], row["container_bytes"], row["backend"]) for row in rows])


if __name__ == "__main__":
    build()
