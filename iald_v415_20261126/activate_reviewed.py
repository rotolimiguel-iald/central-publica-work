"""Activate the reviewed v415 data package using the installed transaction."""
from pathlib import Path
import sys

import mission as m


def main():
    m.check("deploy")
    candidate = Path(m.read(m.W / "CANDIDATE_REFERENCE.json")["directory"]).resolve()
    updater = m.R / "canonical_releases/v410_608b7108977e/continuous_update"
    sys.path.insert(0, str(updater))
    from continuous_update_adapter import Adapter

    adapter = Adapter(updater / "config.json")
    verified = adapter.verify_package(candidate)
    identity = verified["identity"]
    custody = m.read(m.W.parent / "iald_v415_20261126/CUSTODIA_CONFERIDA.json")
    assert identity["release"] == custody["versao"] == "v415"
    assert identity["source_sha256"] == custody["pin"] and custody["ok"] == custody["total"]
    # Verify every custody artifact again at activation.
    for item in custody['files'] + [custody['manifest']]:
        assert m.sha(item['path']) == item['sha256'], item['path']
    assert adapter.review(candidate, verified["manifest_sha256"])
    assert adapter.authorize(m.read(candidate / "candidate.json"))
    catalog = m.read(candidate / "next_catalog.json")
    assert catalog["operational_core"]["current_release"] == catalog["jev_control"]["release"] == "v415"
    plan = m.read(candidate / "install_plan.json")
    baseline = m.read(m.W / "PRESERVATION_BASELINE.json")
    for row in baseline:
        assert m.sha(row["path"]) == row["sha256"], row["path"]
    active_catalog = (m.R / "iald_nucleo_fixo.json").resolve()
    pointer, = [r for r in plan["files"] if Path(r["destination"]).resolve() == active_catalog]
    before = adapter.active()
    assert m.sha(active_catalog) == pointer["baseline"]
    assert m.read(active_catalog)["selected_science_identity"]["release"] == "v413"
    if not adapter.quiet():
        raise SystemExit("Há conversas em andamento. A implantação deve aguardar.")
    m.write_new(m.W / "ACTIVATION_INTENT.json", {
        "reviewed_package": verified, "expected_active": before,
        "standing_authorization": adapter.cfg["standing_authorization"],
        "operator_request": m.evidence(m.W / "ORIGINAL.txt"),
        "plan": m.evidence(candidate / "install_plan.json")})
    adapter.deploy(candidate, before)
    assert adapter.reconcile(candidate) == "ACTIVE"
    for row in baseline:
        assert m.sha(row["path"]) == row["sha256"], row["path"]
    receipt = {"status": "ACTIVATED_VERIFIED", "identity": identity,
               "files": len(plan["files"]), "preserved_files": len(baseline),
               "transaction": m.evidence(candidate / "transaction.json"),
               "restart": m.evidence(candidate / "restart.json"),
               "loaded": m.evidence(candidate / "loaded_verification.json")}
    m.write_new(m.W / "deployment.json", receipt)
    print(receipt["status"], identity["release"], receipt["files"])


if __name__ == "__main__":
    main()
