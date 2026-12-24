"""Mede armazenamento, prefixos e orçamentos do fixture por modelo, sem chamadas externas."""
import json
from pathlib import Path

from audit_public import APP, CATALOG, REVIEW, WORK, check, evidence, hash_file, read, unique

MODEL_DIRS = ("haiku55", "sonnet")
BUDGET_FIELDS = ("permanent_tokens", "request_input_tokens", "reserved_output_tokens",
                 "margin_tokens", "remaining_tokens")


def inventory(manifest_path):
    folder = manifest_path.parent
    manifest = read(manifest_path)
    rows = unique(manifest["artifacts"], "path")
    kernel = read(folder / "evidence/proof_manifest.json")["formal_files_sha256"]
    check(len({Path(name) for name in kernel}) == len(kernel), "Colisão de paths no Windows")
    prefixes = {}
    for key in ("prefix_file", "native_prefix_file"):
        name = manifest[key]
        path = folder / name
        check(hash_file(path) == rows[name]["sha256"] and path.stat().st_size == rows[name]["bytes"], key)
        prefixes[key] = {"bytes": path.stat().st_size, "sha256": rows[name]["sha256"]}
    identity = {**manifest["identity"], "manifest_sha256": hash_file(manifest_path)}
    budgets = {}
    for package in MODEL_DIRS:
        native = folder / "native" / package
        cert = read(native/"manifest.json")
        check(cert["deployment"] == identity and cert["prefix_sha256"] == prefixes["prefix_file"]["sha256"],
              "Identidade do certificado " + package)
        bucket = {}
        for phase, field in (("permanent","permanent_tokens"),("whole_request","request_input_tokens")):
            intent = native / (phase + "_intent.json")
            result = native / (phase + "_result.json")
            i, r = read(intent), read(result)
            check(i["model"] == cert["model"] and i["phase"] == phase and i["package"] == package and
                  i["prefix_sha256"] == cert["prefix_sha256"] and r["intent_sha256"] == hash_file(intent) and
                  r["input_tokens"] == cert["budget"][field], package + "/" + phase)
            bucket[phase] = {"request_sha256":i["request_sha256"], "result":evidence(result)}
        budgets[package] = {"model":cert["model"], **{k:cert["budget"][k] for k in BUDGET_FIELDS},
                            "requests":bucket}
    return {"identity":identity, "prefixes":prefixes, "model_budgets":budgets, "engine_limits":manifest["limits"],
            "science_artifact_bytes":sum(r["bytes"] for r in rows.values()), "formal_files":len(kernel),
            "clrs_bytes":sum(rows["kernel/"+n]["bytes"] for n in kernel if n.startswith("TGLExt/CLRSLean/")),
            "scope":"Bytes de artefatos somados por caminho. O custo por turno depende do modelo, do histórico e dos preços aplicados."}


def compare(candidate):
    baseline = read(REVIEW / "PRE_REVISAO_R1.json")
    for row in baseline["protected"]:
        check(hash_file(Path(row["path"])) == row["sha256"], "Componente protegido alterado: " + Path(row["path"]).name)
    previous = inventory(Path(read(CATALOG)["science_snapshot"]["path"]))
    check(previous == baseline["memory_v418"], "Memória v418 alterada")
    current = inventory(candidate/"package/release.json")
    check(current["identity"]["release"] == "v419", "Release do candidato")
    diff = {}
    for profile, cur in current["model_budgets"].items():
        old = previous["model_budgets"][profile]
        if cur["model"] == old["model"]:
            diff[profile] = {k:cur[k]-old[k] for k in BUDGET_FIELDS}
    return {"v419":current, "delta_vs_v418_same_model":diff, "source_v418":evidence(REVIEW/"PRE_REVISAO_R1.json")}
