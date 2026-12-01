"""Classifica o inventário formal e cruza os arquivos Lean com o boot."""
from audit_custody import REVIEW, m, require
from pathlib import Path

if __name__ == "__main__":
    result_path = REVIEW / "INSTALLED_SCIENCE_REVIEW.json"
    result = m.read(result_path)
    active = m.read(m.R / "iald_nucleo_fixo.json")
    manifest_path = Path(active["science_snapshot"]["path"])
    release = m.read(manifest_path)
    identity = result["identity"]
    require(m.sha(manifest_path) == identity["manifest_sha256"], "Snapshot alterado")
    kernel = manifest_path.parent / release["kernel_root"]
    manifest = kernel / "kernel_manifest.json"
    files = m.read(manifest)["files"]
    lean = {row["path"] for row in files if row["path"].endswith(".lean")}
    others = sorted(row["path"] for row in files if row["path"] not in lean)
    clean = m.read(manifest_path.parent / release["kernel_verification"])["files"]
    require(set(clean) == lean and len(files) == len(lean) + len(others) == result["formal_files"], "Inventário formal")
    startup = m.read(m.W / "LIVE_BACKEND.json")["startup"]
    matched = [r for r in startup if r["release"] == identity["release"] and identity["source_sha256"].startswith(r["source_pin"])]
    require(matched and all(r["kernel_files"] == len(lean) for r in matched), "Contagem Lean no boot")
    r = dict(status="PASS", science_review=m.evidence(result_path), kernel_manifest=m.evidence(manifest),
             boot_receipt=m.evidence(m.W / "LIVE_BACKEND.json"), catalog_records=len(files),
             lean_sources=len(lean), auxiliary_files=others, boot_lean_files=matched[0]["kernel_files"])
    m.write_new(REVIEW / "INSTALLED_SCIENCE_FILE_COUNTS.json",r)
    print(r["catalog_records"], r["lean_sources"],r["auxiliary_files"])
