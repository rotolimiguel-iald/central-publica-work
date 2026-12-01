"""Conferência documental v415. Lê Git e cofre. Não importa o programa científico."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

REVIEW = Path(__file__).resolve().parent
sys.path.insert(0, str(REVIEW.parent))
import mission as m

CUST = m.W.parent / "custodia_v415_26nov"
VAULT = Path("C:/IALD/Central de Patentes/vault/originals_copy/um_unificado_v415")
REPO = Path("C:/IALD/Artigo/the_boundary")
ACTOR = "codex-revisor-independente-package-v415"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def git(*args):
    return subprocess.check_output(["git", "-c", "safe.directory=" + REPO.as_posix(),
                                   "-c", "core.quotepath=false", "-C", str(REPO), *args])


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def inside(root, name):
    path = (root / name).resolve(strict=True)
    require(path.is_file() and path.is_relative_to(root.resolve()), str(path))
    return path


def inspect():
    pedido = CUST / "app/PEDIDO_APP_v415.json"
    req = m.read(pedido)
    for key in ("texto", "ordem"):
        require(m.sha(req[key]) == req[key + "_sha256"], key)
    original = req["commit_espelho"]
    edit = git("rev-parse", "--verify", "f17e9656^{commit}").decode().strip()
    require(original.startswith("b6965") and req["versao"] == "v415", "Pedido")
    git("merge-base", "--is-ancestor", original, edit)
    git("merge-base", "--is-ancestor", edit, "refs/remotes/origin/main")
    custody = m.read(VAULT / "CUSTODY_MANIFEST.json")
    seal = m.read(VAULT / "um_absoluto_selo.json")
    artifacts = {}
    for row in custody["artifacts"]:
        path = inside(VAULT, row["file"])
        require(m.sha(path) == row["sha256"] and row["file"] not in artifacts, str(path))
        artifacts[row["file"]] = row["sha256"]
    require(custody["mismatches"] == 0 and custody["custodia"] and
            len(artifacts) == custody["n_artifacts"], "Inventário do cofre")
    require(req["pin"] == seal["sha256"]["um.py"] == custody["um_py_pin"] == artifacts["um.py"], "Pino")
    tree = git("ls-tree", "-rz", "--name-only", original).decode().rstrip("\0").split("\0")
    science = {}
    for name in ("um.py", "um_absoluto.json", "um_absoluto_selo.json", "tgl_kernel_proof_manifest.json"):
        from urllib.parse import unquote, urlparse
        label = {"um.py": "program", "um_absoluto.json": "result", "um_absoluto_selo.json": "seal",
                 "tgl_kernel_proof_manifest.json": "proof_manifest"}[name]
        entry = m.read(m.R / "iald_nucleo_fixo.json")["published_evidence"][label]
        relative = unquote(urlparse(entry["url"]).path.split("/", 4)[4])
        require(relative in tree and Path(relative).name == name, name)
        oid = git("rev-parse", original + ":" + relative).decode().strip()
        require(git("rev-parse", edit + ":" + relative).decode().strip() == oid, name)
        pin = digest(git("cat-file", "blob", oid))
        require(m.sha(VAULT / name) == pin, name)
        if name != "um_absoluto_selo.json":
            require(seal["sha256"][name] == pin, "Selo " + name)
        science[name] = {"git_path": relative, "git_blob": oid, "sha256": pin}
    proof = m.read(VAULT / "tgl_kernel_proof_manifest.json")
    result = m.read(VAULT / "um_absoluto.json")
    core = result["core"]
    final = core["final_proof_v415"]
    gate = core["qg_closure"]
    require(seal["um_version"] == custody["version"] == "v415" and
            seal["result_hash"] == custody["result_hash"] == result["result_hash_before_external_comparison"] and
            seal["formal_source_hash"] == custody["formal_source_hash"] == proof["formal_source_hash"], "Mundo/kernel")
    require(custody["gate_movido_por_decisao_do_operador"] and not custody["gate_identico_ao_da_v413"] and
            custody["gate"] == seal["qg_closure_verdict"] == gate["gate"]["verdict"] == final["gate_verdict"] and
            custody["gate_quatro_degraus"] == final["verdict_four_degrees"] == seal["qg_closure_verdict_four_degrees"] and
            gate["verdict_before_final_proof"].endswith("CURRENT_STATE_" + final["verdict_four_degrees"]) and
            gate["gate"]["full_static_witness_exists"] is False, "Degraus")
    require(final["nature"]["outcome"] == "NOT_FALSIFIED" and final["nature"]["flag"] is True and
            final["evaluation"]["by_computation"] is True and final["computation"]["bare_machine"]["status"] == "OPEN"
            and "VALIDITY_NOT_CREDITATION" in final["gate_verdict"], "Alcance")
    facts = m.read(VAULT / "FATOS_CUSTODIA.json")
    semantic = m.read(VAULT / "SEMANTICA_CUSTODIA.rev1.json")
    require(semantic["rev0_sha256"] == m.sha(VAULT / "SEMANTICA_CUSTODIA.json"), "Semântica rev0")
    keys = facts["registros_novos"] + facts["blocos_auxiliares_novos"]
    require(set(keys) == set(custody["registros_novos_v415"]) and set(facts["registros_novos"]) == set(semantic["blocos"]), "Delta")
    for key, spec in semantic["blocos"].items():
        verdict = core[key]["verdict"]
        require(all(s in verdict for s in spec["verdict_deve_conter"]) and
                all(s not in verdict for s in spec["verdict_nao_deve_conter"]), key)
    changed = {}
    for rel in ("README.md", "PORTA.md", "ESTADO_ATUAL.md", "read-brief.md", "secoes/04-o-gerador-e-o-piso-do-espectro.md"):
        blobs = [git("cat-file", "blob", commit + ":" + rel) for commit in (original, edit)]
        require(blobs[0] != blobs[1], rel)
        changed[rel] = {"ordered": digest(blobs[0]), "corrected": digest(blobs[1])}
    state = git("cat-file", "blob", edit + ":ESTADO_ATUAL.md").decode()
    erratum, = [line for line in state.splitlines() if "Beside item 3" in line and "TGLExt.lean" in line]
    h0 = core["h0dn_bg1_v411"]
    require(len(h0["ressalvas_secao8"]) == 7 and len(h0["o_que_o_teste_nao_decide"]) == 5, "H0DN")
    return dict(status="VERIFIED_CUSTODY_AND_LOCAL_GIT", requirement="package", reviewer=ACTOR,
                pedido=m.evidence(pedido), order_text=m.evidence(req["texto"]), standing_order=m.evidence(req["ordem"]),
                canonical_reference=m.evidence(m.REF), ordered_commit=original, editorial_commit=edit,
                program_pin=req["pin"], custody_manifest=m.evidence(VAULT / "CUSTODY_MANIFEST.json"),
                custody_artifacts=artifacts, science=science, editorial_changes=changed, erratum=erratum,
                gate=final["gate_verdict"], four_degrees=final["verdict_four_degrees"], nature=final["nature"],
                machine_with_reader=final["computation"]["target"], bare_machine=final["computation"]["bare_machine"]["status"],
                semantic_revision=m.evidence(VAULT / "SEMANTICA_CUSTODIA.rev1.json"), required_records=keys,
                other_changed_verdicts=[r["nome"] for r in semantic["mudados_permitidos"]],
                scope="Bytes custodiados e blobs Git locais. Sem recompilação ou repetição dos ritos. Admissão e aceite do candidato exigem evidência própria.")


if __name__ == "__main__":
    receipt = inspect()
    m.write_new(REVIEW / "CUSTODY_AND_ERRATA.json", receipt)
    print(receipt["status"], len(receipt["custody_artifacts"]), receipt["program_pin"])
