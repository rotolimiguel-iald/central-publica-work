"""Check one authorized loopback GET against an expected Bench manifest."""
import argparse
import hashlib
import http.client
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    raw = args.manifest.read_bytes()
    manifest = json.loads(raw)
    canonical = manifest["canonical"]
    expected = dict(ok=True, deployment_id=manifest["deployment_id"],
                    canonical_version=canonical["version"], um_py_sha256=canonical["script"]["sha256"],
                    seal_sha256=canonical["seal"]["sha256"], canonical_manifest_sha256=hashlib.sha256(raw).hexdigest(),
                    gate_effect="NONE")
    connection = http.client.HTTPConnection("127.0.0.1", 18777, timeout=10)
    try:
        connection.request("GET", "/api/contratos")
        response = connection.getresponse()
        if response.status != 200:
            raise SystemExit(f"HTTP {response.status}")
        payload = response.read(1_000_001)
        if len(payload) > 1_000_000:
            raise SystemExit("Response too large")
        actual = json.loads(payload)
    finally:
        connection.close()
    failures = {key: actual.get(key) for key, value in expected.items() if actual.get(key) != value}
    print(json.dumps(dict(passou=not failures, esperado=expected, divergencias=failures), ensure_ascii=False))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
