"""Verify the v413 package against immutable public blobs and custody receipts."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

REVIEW = Path(__file__).resolve().parent
sys.path.insert(0, str(REVIEW.parent))
import mission as m

B = m.W / "builder"
CUST = m.W.parent / "custodia_v413_preparo_20nov"
REPO = Path("C:/IALD/Artigo/the_boundary")


def checked_path(root, name):
    path = (root / name).resolve(strict=True)
    assert path.is_relative_to(root.resolve()) and path.is_file(), name
    return path


def git(*args):
    return subprocess.check_output(["git", "-c", "safe.directory=" + REPO.as_posix(), "-C", str(REPO), *args])


def inventory(root, rows):
    pins = {}
    for row in rows:
        path = checked_path(root, row["path"])
        assert path.stat().st_size == row["bytes"] and m.sha(path) == row["sha256"], path
        pins[path] = row["sha256"]
    return pins


def audit():
    v = m.read(B / "SOURCE_VERIFICATION.json")
    for name in ("descriptor", "custody", "pedido", "original_candidate", "baseline"):
        assert v[name] == m.evidence(Path(v[name]["path"])), name
    c = Path(v["descriptor"]["path"]).parent
    pkg = c / "package"
    desc = m.read(c / "candidate.json")
    assert Path(desc["repository"]).resolve() == REPO.resolve()
    assert c.resolve().is_relative_to((m.R / ".iald_runtime/science_update/candidates").resolve())
    source = m.read(c / "source/source_manifest.json")
    manifest = m.read(pkg / "release.json")
    order = m.read(CUST / "app/PEDIDO_APP_v413.json")
    assert order["texto_sha256"] == v["pedido"]["sha256"]
    custody = m.read(v["custody"]["path"])
    commit = order["commit_espelho"]
    pin = order["pin"]
    ident = dict(manifest["identity"], manifest_sha256=m.sha(pkg / "release.json"))
    assert v["requested_commit"] == desc["commit"] == source["source_commit"] == ident["commit"] == commit
    assert (B / "PUBLIC_REMOTE.txt").read_text().split() == [v["public_remote"], "refs/heads/main"]
    git("merge-base", "--is-ancestor", commit, v["public_remote"])
    git("merge-base", "--is-ancestor", commit, "refs/remotes/origin/main")
    assert manifest["source_manifest_sha256"] == desc["source_manifest_sha256"] == m.sha(c / "source/source_manifest.json")
    assert ident["release"] == order["versao"] == custody["version"] == "v413"
    assert pin == ident["source_sha256"] == desc["identity"]["source_sha256"] == custody["um_py_pin"]
    assert custody["custodia"] and custody["n_artifacts"] == len(custody["artifacts"]) and custody["mismatches"] == 0
    assert v["custody"]["sha256"] == desc["custody_sha256"]
    conf = m.read(CUST / "CONFERENCIA_FINAL_v413.json")
    assert conf["versao"] == "v413" and conf["pin"] == pin and conf["ok"] == conf["total"] == len(conf["itens"]) > 0
    assert all(row["ok"] is True for row in conf["itens"])
    custody_files = [CUST / "app/PEDIDO_APP_v413.json", CUST / "CONFERENCIA_FINAL_v413.json", Path(v["custody"]["path"])]
    for label in ("E09", "C7", "C9", "C11", "C12"):
        path = CUST / f"RECIBO_{label}_v413.json"
        r = m.read(path)
        assert r["recibo"] == label and r["versao"] == "v413" and r["pin16"] == pin[:16]
        custody_files.append(path)
    assert m.read(custody_files[-5])["ok"] and len(m.read(custody_files[-4])["resultados"]) == 2
    assert all(r["rc"] == 0 for r in m.read(custody_files[-3])["dispositivos"] + m.read(custody_files[-2])["finais"])
    assert m.read(custody_files[-1])["erros"] == 0
    sources = inventory(c / "source", source["source_artifacts"])
    files = inventory(pkg, manifest["artifacts"])
    assert len(files) == len(manifest["artifacts"])
    docs = {r["id"]: r for r in manifest["documents"]}
    marker = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/" + commit + "/"
    public = {}
    def verify_blob(entry, path, pin_key):
        assert entry["url"].startswith(marker)
        relative = unquote(entry["url"][len(marker):])
        if relative not in public:
            public[relative] = hashlib.sha256(git("cat-file", "blob", commit + ":" + relative)).hexdigest()
        assert public[relative] == m.sha(path) == entry[pin_key], relative
    for entry in source["entries"]:
        doc = docs[entry["id"]]
        assert doc["url"] == entry["url"] and files[checked_path(pkg, doc["path"])] == entry["public_sha256"]
        verify_blob(entry, checked_path(pkg, doc["path"]), "public_sha256")
    e = source["published_evidence"]
    for name in ("program", "result", "seal", "proof_manifest"):
        verify_blob(e[name], checked_path(c / "source", Path(e[name]["path"])), "public_sha256")
    assert m.sha(checked_path(pkg, docs["programa_integral"]["path"])) == pin
    for hypothesis in e["hypothesis_sources"]:
        verify_blob(hypothesis, checked_path(pkg / "kernel", hypothesis["catalog_path"]), "sha256")
    seal = m.read(e["seal"]["path"])
    result = m.read(e["result"]["path"])
    proof = m.read(e["proof_manifest"]["path"])
    for name,file in (("program","um.py"),("result","um_absoluto.json"),("proof_manifest","tgl_kernel_proof_manifest.json")):
        assert seal["sha256"][file] == e[name]["public_sha256"]
    assert desc["seal_sha256"] == e["seal"]["public_sha256"]
    assert seal["um_version"] == ident["release"]
    assert seal["result_hash"] == custody["result_hash"] == result["result_hash_before_external_comparison"]
    assert seal["formal_source_hash"] == custody["formal_source_hash"] == proof["formal_source_hash"]
    assert seal["qg_closure_verdict"] == custody["gate"] and custody["gate_identico_ao_da_v412"] is True
    formal = m.read(pkg / "kernel_verification.json")["files"]
    for name,row in formal.items():
        assert row["file_sha256"] == proof["formal_files_sha256"][name] == m.sha(checked_path(pkg / "kernel", name)), name
    units = m.read(pkg / "units.json")
    for unit in units:
        assert hashlib.sha256(unit["text"].encode()).hexdigest() == unit["sha256"], unit["id"]
    records = result["core"]
    scope = {}
    for name in custody["registros_novos_v413"]:
        unit, = [u for u in units if u.get("label") == name]
        assert json.loads(unit["text"])["core"][name] == records[name]
        if name in seal["registros_v413"]:
            rec = records[name]
            assert rec["verdict"] == seal["registros_v413"][name]["verdict"]
            assert rec["does_not_gate_core"] and rec["limites"] and rec["nao_diz"] and rec["estatuto"]
        scope[name] = unit["sha256"]
    q = m.read(B / "QUALIFIERS.json")["section"]
    u, = [u for u in units if u["id"] == q["unit_id"]]
    state = docs[q["document_id"]]
    assert q["sha256"] == u["sha256"] and files[checked_path(pkg, state["path"])] == q["document_sha256"] and q["url"] == state["url"]
    raw = checked_path(pkg, state["path"]).read_bytes().decode()
    assert u["text"] in raw and re.findall(r"(?m)^([1-7])\. ", u["text"]) == list("1234567")
    assert len(re.findall(r"(?m)^- ", u["text"].split("**O que o teste não decide")[1])) == 5
    for path in ("native_prefix.md","prefix.md"):
        assert u["text"] in (pkg / path).read_bytes().decode()
    for doc_id in (q["document_id"],"indice_publico_dos_conceitos_integral","readme_publico_integral"):
        lines = checked_path(pkg, docs[doc_id]["path"]).read_text(encoding="utf8").splitlines()
        paired = [line for line in lines if re.search(r"(?<!\d)6[.,]11(?!\d)", line)]
        assert paired and all(re.search(r"(?<!\d)4[.,]38(?!\d)", line) for line in paired)
    return dict(identity=ident, candidate=str(c), public_blob_sha256=public,
                package_artifacts=len(files), source_artifact_paths=len(sources), units=len(units),
                formal_package_files=len(formal), formal_manifest_files=len(proof["formal_files_sha256"]),
                complete_records=scope, custody_receipts=[m.evidence(p) for p in custody_files],
                qualifiers=q, confirmacao_externa="A conferência remota é a registrada pela custódia. Os blobs foram relidos no Git local.",
                scope="Integridade documental, registros e limites publicados. A custódia responde pelas execuções originais.")


if __name__ == "__main__":
    receipt = audit()
    m.write_new(REVIEW / "PUBLIC_SOURCE_REVIEW.json", receipt)
    print(receipt["identity"], len(receipt["public_blob_sha256"]), receipt["formal_package_files"])
