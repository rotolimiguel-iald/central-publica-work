"""Audit offline do snapshot que o builder vinculou ao pedido v415."""
import ast
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

from audit_custody import ACTOR, REVIEW, VAULT, digest, git, inside, m, require

B = m.W / "builder"
sys.path.insert(0, str(m.R))
from iald_science_snapshot import ScienceSnapshot


def candidate():
    src = m.read(B / "SOURCE_VERIFICATION.json")
    desc = Path(src["descriptor"]["path"]).resolve(strict=True)
    require(desc.name == "candidate.json" and desc.parent.parent ==
            (m.R / ".iald_runtime/science_update/candidates").resolve(), "Escopo do candidato")
    require(m.evidence(desc) == src["descriptor"], "Descritor")
    return desc.parent


def audit():
    c = candidate()
    pkg = c / "package"
    source = m.read(c / "source/source_manifest.json")
    manifest = m.read(pkg / "release.json")
    custody = m.read(REVIEW / "CUSTODY_AND_ERRATA.json")
    desc = m.read(c / "candidate.json")
    snap = ScienceSnapshot.capture(pkg / "release.json")
    identity = snap.check()
    commit = identity["commit"]
    require(identity["release"] == "v415" and identity["source_sha256"] == custody["program_pin"] and
            commit == desc["commit"] == source["source_commit"] and
            desc["source_manifest_sha256"] == manifest["source_manifest_sha256"] ==
            m.sha(c / "source/source_manifest.json"), "Identidade")
    for ancestor in (custody["ordered_commit"], custody["editorial_commit"]):
        git("merge-base", "--is-ancestor", ancestor, commit)
    git("merge-base", "--is-ancestor", commit, "refs/remotes/origin/main")
    origins = {}
    marker = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/" + commit + "/"

    def public(row, pin):
        require(row["url"].startswith(marker), "URL imutável")
        rel = unquote(row["url"][len(marker):])
        if rel not in origins:
            origins[rel] = digest(git("cat-file", "blob", commit + ":" + rel))
        require(origins[rel] == pin, rel)
        return rel

    for row in source["source_artifacts"]:
        path = inside(c / "source", row["path"])
        require(m.sha(path) == row["sha256"] and path.stat().st_size == row["bytes"], str(path))
    documents = snap._documents
    for row in source["entries"]:
        doc = documents[row["id"]]
        require(doc["url"] == row["url"] and m.sha(inside(c / "source", row["path"])) ==
                row["public_sha256"] == doc["sha256"], row["id"])
        public(row, doc["sha256"])
    e = source["published_evidence"]
    for key in ("program", "result", "seal", "proof_manifest"):
        row = e[key]
        rel = public(row, row["public_sha256"])
        same = custody["science"][Path(rel).name]
        require(rel == same["git_path"] and row["public_sha256"] == same["sha256"] ==
                m.sha(inside(c / "source", row["path"])), key)
    for row in e["hypothesis_sources"]:
        public(row, m.sha(inside(pkg / "kernel", row["catalog_path"])))
    proof = m.read(VAULT / "tgl_kernel_proof_manifest.json")
    pins = proof["formal_files_sha256"]
    for name, pin in pins.items():
        require(m.sha(inside(pkg / "kernel", name)) == pin, name)
    require(set(snap.catalog.records) == set(pins), "Inventário integral do kernel")
    core = m.read(VAULT / "um_absoluto.json")["core"]
    labels = custody["required_records"] + custody["other_changed_verdicts"]
    by_label = {u["label"]: u for u in snap._units if "label" in u}
    for k in labels:
        require(json.loads(by_label[k]["text"]) == {"core": {k: core[k]}}, k)
    state = documents["estado_atual_publico_integral"]["text"]
    require(custody["erratum"] in state, "Errata TGLExt.lean")
    prefix = [snap.prefix, snap.native_prefix]
    scope = core["h0dn_bg1_v411"]
    for text in prefix:
        require(all(s in text for s in scope["ressalvas_secao8"] + scope["o_que_o_teste_nao_decide"]), "Ressalvas e limites H0DN")
        require(all(s in text for s in [custody["gate"], custody["four_degrees"], "AlvoDaMaquinaComLeitor",
                                        "AlvoFechamentoComputacional", "[OPEN]", "four degrees unchanged"]), "Duas leituras do gate e da máquina")
    for key in ("estado_atual_publico_integral","readme_publico_integral","indice_publico_dos_conceitos_integral"):
        lines = [l for l in documents[key]["text"].splitlines() if re.search(r"(?<!\d)6[.,]11(?!\d)",l)]
        require(lines and all(re.search(r"(?<!\d)4[.,]38(?!\d)",l) for l in lines), "Par H0DN " + key)
    jev = snap.jev_control
    require(identity["jev_sha256"] == m.sha(inside(pkg, manifest["jev_file"])) and
            jev["core_record"] == core["iald_executive_runtime"] and jev["result_sha256"] == e["result"]["public_sha256"] and
            jev["proof_manifest_sha256"] == e["proof_manifest"]["public_sha256"], "Âncoras JEV")
    program = documents["programa_integral"]["text"].lstrip("\ufeff")
    node, = [n for n in ast.parse(program).body if isinstance(n, ast.FunctionDef) and n.name == jev["source"]["symbol"]]
    require(jev["source"]["lines"] == [node.lineno, node.end_lineno], "Linhas JEV")
    packet, metadata = snap.routing_memory()
    require(metadata["science_identity"] == identity and metadata["packet_sha256"] == digest(packet.encode()), "Pacote de roteamento")
    return dict(reviewer=ACTOR, identity=identity, candidate=str(c), custody_receipt=m.evidence(REVIEW / "CUSTODY_AND_ERRATA.json"),
                artifact_count=len(manifest["artifacts"]), public_blobs=origins, kernel=len(pins), units=len(snap._units),
                documents=len(documents), records={k:by_label[k]["sha256"] for k in labels}, jev_packet=metadata["packet_sha256"],
                erratum=custody["erratum"], H0DN={"reservations":7, "limitations":5},
                scope="Fontes integrais, JEV e recuperação local do snapshot. Revisão do pacote anterior ao aceite.")


if __name__ == "__main__":
    report = audit()
    m.write_new(REVIEW / "PUBLIC_SOURCE_REVIEW.json", report)
    print(report["identity"], report["kernel"], report["units"])
