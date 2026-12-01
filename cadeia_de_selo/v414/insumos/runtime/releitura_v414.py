# -*- coding: utf-8 -*-
"""v414 re-reading: the program computes its own key, reads the custodied one and accepts it only if it is the same.

The custody address is content-addressed by the program's own key (sha256 of um.py), so a later version never shadows
an earlier one. The anchor is only what the custody serves: a file lying beside the program is never an anchor.
Both witnesses are checked: SHA-256 and the embedded ACOM Mirror Crypto witness. Sameness is integrity; authority
comes from the custody address; neither is creditation. A re-read result is always marked as re-read.
"""
import hashlib
import json
import os
import urllib.request

_V414_CUSTODY_BASE = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/custodia/chaves/"
_V414_CUSTODY_FILES = ("um_absoluto_selo.json", "um_absoluto.json", "um_absoluto_selo_acom.json")


def _v414_sha256(b):
    return hashlib.sha256(b).hexdigest()


def _v414_embedded_formal_hash(embedded):
    """The formal hash of exactly what this file embeds (same rule as sha256_directory)."""
    keep = {}
    for rel, text in embedded.items():
        if rel.endswith(".lean") or rel.rsplit("/", 1)[-1] in ("lakefile.toml", "lean-toolchain", "README.md", "lake-manifest.json"):
            keep[rel] = _v414_sha256(text.encode("utf-8"))
    h = hashlib.sha256()
    for rel in sorted(keep):
        h.update(rel.encode("utf-8"))
        h.update(keep[rel].encode("utf-8"))
    return h.hexdigest()


def _v414_fetch(key, name, timeout=180):
    if os.environ.get("TGL_NO_NETWORK") == "1":
        raise OSError("network disabled")
    req = urllib.request.Request(_V414_CUSTODY_BASE + key + "/" + name, headers={"User-Agent": "um.py-TGL-custody-reading"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _v414_at(obj, *path):
    for k in path:
        obj = obj.get(k) if isinstance(obj, dict) else None
    return obj


def _v414_cross_check(seal, doc, formal, version):
    """Seal, core and program must say the same thing: the fields are required, and an absence is a refusal."""
    bad = []
    rh, gate = seal.get("result_hash"), seal.get("qg_closure_verdict")
    if not (isinstance(version, str) and version and seal.get("um_version") == version):
        bad.append("VERSION_IS_NOT_THE_PROGRAMS")
    if not (isinstance(rh, str) and len(rh) == 64 and set(rh) <= set("0123456789abcdef")):
        bad.append("RESULT_HASH_ABSENT")
    elif not (_v414_at(doc, "result_hash_before_external_comparison") == rh == _v414_at(doc, "verdict", "result_hash")):
        bad.append("RESULT_HASH_IS_NOT_THE_CORES")
    if not (isinstance(gate, str) and gate and _v414_at(doc, "core", "qg_closure", "gate", "verdict") == gate):
        bad.append("GATE_IS_NOT_THE_CORES")
    if _v414_at(doc, "core", "kernel_formalization", "formal_source_hash") != formal:
        bad.append("FORMAL_HASH_IS_NOT_THE_CORES")
    if seal.get("fail_closed_selftest") != "FAIL_CLOSED_SELFTEST_PASSED":
        bad.append("SELFTEST_NOT_PASSED")
    return bad


def _v414_reread(self_bytes, embedded, verify_witness, fetch=_v414_fetch, version=None):
    """Returns a record; accepted only when every check holds. Fail-closed: no read, no seal."""
    key = _v414_sha256(self_bytes)
    out = {"key": key, "executed": False, "accepted": False, "reasons": []}
    got = {}
    for name in _V414_CUSTODY_FILES:
        try:
            got[name] = fetch(key, name)
        except Exception as e:
            out["reasons"].append("CUSTODY_UNREADABLE:%s:%s" % (name, type(e).__name__))
    if out["reasons"]:
        out["verdict"] = "NO_SEAL__CUSTODIED_KEY_UNREADABLE"
        return out
    try:
        seal = json.loads(got["um_absoluto_selo.json"])
        witness = {o["nome"]: o for o in json.loads(got["um_absoluto_selo_acom.json"])["objetos"]}
        pins = seal["sha256"]
        sealed_formal = seal["formal_source_hash"]
        if not isinstance(pins, dict):
            raise TypeError("sha256")
    except Exception as e:
        out["reasons"].append("CUSTODY_MALFORMED:%s" % type(e).__name__)
        out["verdict"] = "NO_SEAL__CUSTODIED_KEY_MALFORMED"
        return out
    if pins.get("um.py") != key:
        out["reasons"].append("KEY_IS_NOT_THE_SAME")
    if pins.get("um_absoluto.json") != _v414_sha256(got["um_absoluto.json"]):
        out["reasons"].append("CORE_IS_NOT_THE_SEALED_ONE")
    if sealed_formal != _v414_embedded_formal_hash(embedded):
        out["reasons"].append("FORMAL_HASH_IS_NOT_THE_EMBEDDED_ONE")
    if pins.get("um_absoluto.json") == _v414_sha256(got["um_absoluto.json"]):
        try:
            out["reasons"] += _v414_cross_check(seal, json.loads(got["um_absoluto.json"]), sealed_formal,
                                                version or globals().get("UM_VERSION"))
        except Exception as e:
            out["reasons"].append("CORE_MALFORMED:%s" % type(e).__name__)
    objects = (("um.py", self_bytes), ("um_absoluto.json", got["um_absoluto.json"]),
               ("um_absoluto_selo.json", got["um_absoluto_selo.json"]))
    for name, data in objects:
        w = witness.get(name)
        if not w:
            out["reasons"].append("SECOND_WITNESS_ABSENT:" + name)
            continue
        if w.get("sha256") != _v414_sha256(data):
            out["reasons"].append("FIRST_WITNESS_DIFFERS:" + name)
            continue
        try:
            ok = verify_witness(data, w).get("ok") is True
        except Exception:
            ok = False
        if not ok:
            out["reasons"].append("SECOND_WITNESS_DIFFERS:" + name)
    out["accepted"] = not out["reasons"]
    out["seal_sha256"] = _v414_sha256(got["um_absoluto_selo.json"])
    out["result_hash"] = seal.get("result_hash") if out["accepted"] else None
    out["verdict"] = "SEAL_REREAD__SAME_KEY_SAME_IDENTITY__NOT_RECOMPUTED" if out["accepted"] else "NO_SEAL__KEY_OR_WITNESS_DIFFERS"
    return out
