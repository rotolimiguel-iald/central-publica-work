"""Cross-check the public commit and the installed v416 baseline. Read-only."""
import hashlib
import io
import json
import os
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

REVIEW = Path(__file__).resolve().parent
WORK = REVIEW.parent
APP = Path("C:/IALD/projetos_pyhton/IALD")
REPO = Path("C:/IALD/Artigo/the_boundary")
CATALOG = APP / "iald_nucleo_fixo.json"
REFERENCE = WORK / "SESSION_REFERENCE.json"
PUBLICATION = WORK / "PUBLICACAO_CONFERIDA.json"
RAW = "https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/"
FILES = {"program": "um.py", "result": "um_absoluto.json", "seal": "um_absoluto_selo.json",
         "proof_manifest": "tgl_kernel_proof_manifest.json"}


def check(condition, label):
    if not condition:
        raise ValueError(label)


def read(path):
    return json.loads(Path(path).read_bytes())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def hash_file(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def evidence(path):
    return {"path": str(path), "sha256": hash_file(path)}


def inside(root, path):
    root = root.resolve()
    target = (root / path).resolve(strict=True)
    check(target.is_relative_to(root) and target.is_file(), f"Caminho fora do escopo: {path}")
    return target


def unique(rows, key):
    by_key = {row[key]: row for row in rows}
    check(len(by_key) == len(rows), f"Duplicata: {key}")
    return by_key


def git(*args, data=None):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
    return subprocess.check_output(["git", "--no-replace-objects", "-C", str(REPO), *args],
                                   env=env, input=data)


def public_path(url, commit):
    prefix = RAW + commit + "/"
    check(url.startswith(prefix), "URL fora do commit público")
    return unquote(url[len(prefix):])


def blob(commit, rel):
    return git("cat-file", "blob", commit + ":" + rel)


def verify_kernel(commit, proof_path, pins):
    base = proof_path.rsplit("/", 1)[0] + "/tgl_kernel/"
    tree = {}
    for entry in git("ls-tree", "-rz", commit, "--", base).split(b"\0"):
        if entry:
            meta, path = entry.split(b"\t", 1)
            mode, kind, oid = meta.decode().split()
            if kind == "blob" and mode in ("100644", "100755"):
                tree[path.decode().removeprefix(base)] = oid
    missing = set(pins) - tree.keys()
    check(not missing, f"Ausentes no Git: {sorted(missing)[:5]}")
    objects = [tree[name] for name in pins]
    stream = io.BytesIO(git("cat-file", "--batch", data=("\n".join(objects) + "\n").encode()))
    for (name, expected), oid in zip(pins.items(), objects, strict=True):
        actual_oid, kind, size = stream.readline().decode().strip().split()
        check(actual_oid == oid and kind == "blob", name)
        check(digest(stream.read(int(size))) == expected and stream.read(1) == b"\n", name)
    check(not stream.read(1), "Dados extras em cat-file")
    return len(pins)


def public_science():
    publication = read(PUBLICATION)
    commit = publication["remote_main"]
    check(publication["release"] == "v417" and re.fullmatch("[0-9a-f]{40}", commit), "Publicação")
    git("merge-base", "--is-ancestor", commit, "refs/remotes/origin/main")
    rows = unique(publication["sources"], "role")
    check(set(rows) == set(FILES), "Quatro fontes obrigatórias")
    content = {}
    for role, row in rows.items():
        rel = row["path"]
        check(rel.rsplit("/", 1)[-1] == FILES[role], role)
        oid = git("rev-parse", commit + ":" + rel).decode().strip()
        raw = git("cat-file", "blob", oid)
        check(oid == row["git_blob"] and len(raw) == row["bytes"] and digest(raw) == row["sha256"], role)
        canonical = Path(read(WORK / "BASELINE.json")["fonte"]["path"]).parent / FILES[role]
        check(hash_file(canonical) == row["sha256"], "Local vs. Git: " + role)
        if role != "program":
            content[role] = json.loads(raw)
    seal, proof, result = (content[k] for k in ("seal", "proof_manifest", "result"))
    check(seal["um_version"] == "v417" and seal["fail_closed_selftest"] == "FAIL_CLOSED_SELFTEST_PASSED", "Selo")
    check(all(seal["sha256"][FILES[k]] == rows[k]["sha256"] for k in FILES if k != "seal"), "Pinos do selo")
    check(seal["formal_source_hash"] == proof["formal_source_hash"] and
          seal["result_hash"] == result["result_hash_before_external_comparison"], "Mundo/kernel")
    return commit, rows, seal, proof, result["core"]


def history():
    catalog = read(CATALOG)
    identity = catalog["selected_science_identity"]
    check(identity["release"] == "v416", "Catálogo ativo mudou: revalidar a base")
    folder = APP / "canonical_releases" / ("v416_" + identity["manifest_sha256"][:16])
    release = inside(folder, catalog["science_snapshot"]["path"])
    check(release.name == "release.json" and
          hash_file(release) == identity["manifest_sha256"] == catalog["science_snapshot"]["sha256"], "Release histórica")
    artifacts = read(release)["artifacts"]
    unique(artifacts, "path")
    for row in artifacts:
        file = inside(folder, row["path"])
        check(file.stat().st_size == row["bytes"] and hash_file(file) == row["sha256"], row["path"])
    files = {f.relative_to(folder).as_posix(): hash_file(inside(folder, f)) for f in sorted(folder.rglob("*")) if f.is_file()}
    return {"catalog": evidence(CATALOG), "identity": identity, "release": evidence(release),
            "files": len(files), "tree_sha256": digest(json.dumps(files, sort_keys=True).encode())}


def audit():
    ref = read(REFERENCE)
    check(ref["source"]["sha256"] == ref["objective_sha256"] == hash_file(WORK / "ORIGINAL.txt"), "Original")
    commit, rows, seal, proof, core = public_science()
    previous = history()
    old_commit = previous["identity"]["commit"]
    git("merge-base", "--is-ancestor", old_commit, commit)
    prior_result = blob(old_commit, rows["result"]["path"])
    check(digest(prior_result) == previous["identity"]["cluster_sha256"], "Resultado público v416")
    old = json.loads(prior_result)["core"]
    added = sorted(core.keys() - old.keys())
    check(set(added) == set(seal["registros_v417"]) | {"third_party_v417", "producao_de_z_v417", "guarda_frases_v417"} and not old.keys()-core.keys(), "Delta core")
    changed = sorted(k for k in old if old[k] != core[k])
    verdicts = sorted(k for k in changed if isinstance(old[k], dict) and isinstance(core[k], dict)
                      and old[k].get("verdict") != core[k].get("verdict"))
    pins = proof["formal_files_sha256"]
    formal = verify_kernel(commit, rows["proof_manifest"]["path"], pins)
    old_proof = json.loads(blob(old_commit, rows["proof_manifest"]["path"]))
    old_files = old_proof["formal_files_sha256"]
    new_files = set(pins) - old_files.keys()
    third_party = {n for n in pins if n.startswith("TGLExt/CLRSLean/")}
    library = seal["third_party_v417"]
    check(len(third_party) == library["n_files_in_the_kernel"] and third_party <= new_files and
          all(core["third_party_v417"][k] == v for k, v in library.items()), "Inventário CLRS")
    modules = set(core["pedras_v417"]["extras"]["modulos"])
    check({"TGLExt/" + m + ".lean" for m in modules} == new_files - third_party, "Módulos novos vs. manifesto anterior")
    claim = core["kh_n1_cobertura_v417"]["extras"]["novas"]
    ax = set(proof["axiom_report"])
    old_ax = set(old_proof["axiom_report"])
    check(claim == core["kh_n1_cobertura_v417"]["extras"]["novas_da_casa"] + library["n_declarations"],
          "Cobertura declarada nas duas categorias")
    final = core["final_proof_v415"]
    check(final["gate_verdict"] == seal["qg_closure_verdict"] == core["qg_closure"]["gate"]["verdict"]
          and final["verdict_four_degrees"] == seal["qg_closure_verdict_four_degrees"]
          and final["nature"]["outcome"] == "NOT_FALSIFIED" and final["computation"]["bare_machine"]["status"] == "OPEN",
          "Alcance do gate")
    check(final == old["final_proof_v415"], "Rever evolução da prova final")
    guards = core["guarda_frases_v417"]
    for key in seal["registros_v417"]:
        rec = core[key]
        check(rec["all_verified"] is True and rec["does_not_gate_core"] is True and rec["limites"] and rec["nao_diz"]
              and not rec["guarda_p18_violacoes"] and guards[key]["n_violacoes"] == 0, key)
    catalog = read(CATALOG)
    docs = {}
    for entry in catalog["entries"]:
        rel = public_path(entry["url"], old_commit)
        docs[entry["id"]] = {"path": rel, "sha256": digest(blob(commit, rel))}
    pairs = {}
    for name in ("ESTADO_ATUAL.md", "README.md", "read-brief.md"):
        lines = blob(commit, name).decode("utf-8-sig").splitlines()
        found = [i for i, s in enumerate(lines, 1) if re.search(r"(?<!\d)6[.,]11(?!\d)", s)]
        check(found and all(re.search(r"(?<!\d)4[.,]38(?!\d)", lines[i-1]) for i in found), "Par H0DN em " + name)
        pairs[name] = found
    erratum, = [s for s in blob(commit, "ESTADO_ATUAL.md").decode().splitlines() if "Beside item 3" in s and "TGLExt.lean" in s]
    controls = read(WORK / "PRESERVATION_BASELINE.json")
    for row in controls:
        check(hash_file(inside(APP, row["path"])) == row["sha256"], row["path"])
    tools_root = APP / "canonical_releases/v410_608b7108977e/continuous_update"
    config = tools_root / "config.json"
    cfg = read(config)
    import sys
    check(Path(cfg["python"]).resolve() == Path(sys.executable).resolve(), "Python do CLI")
    cli = {}
    for name, row in {**cfg["tools"], "maintenance": cfg["maintenance"]}.items():
        path = Path(row["path"]).resolve(strict=True)
        check(path.parent == tools_root or (name == "mission" and path == Path("C:/IALD/MEMORIA_IALD/mission_cli.py")),
              "Local do CLI: " + name)
        check(hash_file(path) == row["sha256"], "Pino do CLI: " + name)
        cli[name] = evidence(path)
    runtime = [evidence(APP / n) for n in ("iald_owner_apple_auth.py", "iald_r2_chat.py", "iald_motores.py", "iald_r2_pins.json")]
    lengths = {}
    candidate = APP / ".iald_runtime/science_update/candidates/417"
    release_root = APP / "canonical_releases" / ("v417_" + "0"*16)
    for name, root in (("fonte", candidate/"source/kernel"), ("candidato", candidate/"package/kernel"),
                       ("preparacao", candidate/"p9999/kernel"), ("destino_previsto", release_root/"kernel")):
        unit_count = lambda path: len(str(path).encode("utf-16-le")) // 2
        length, longest = max((unit_count(root/n), n) for n in pins)
        lengths[name] = {"file_utf16": length, "directory_utf16": max(unit_count((root/n).parent) for n in pins),
                         "longest_relative": longest, "count_over_259": sum(unit_count(root/n) > 259 for n in pins)}
    r2 = read(APP / "iald_r2_pins.json")["science_identity"]
    return {"status": "PRELIMINARY_PUBLIC_SOURCES_VERIFIED", "session": evidence(REFERENCE), "context_id": ref["context_id"],
            "publication": evidence(PUBLICATION), "release": seal["um_version"], "commit": commit,
            "sources": rows, "previous": previous, "public_catalog_entries": docs,
            "cli": cli, "interpreter": evidence(Path(sys.executable)), "config": evidence(config),
            "additional_runtime": runtime, "clrs": library, "path_lengths": lengths, "kernel_files": formal, "kernel_files_added": len(new_files), "kernel_files_removed": sorted(old_files.keys()-pins.keys()),
            "kernel_files_changed": sorted(k for k in old_files.keys() & pins.keys() if old_files[k] != pins[k]),
            "axiom_report_entries": len(ax), "axiom_report_entries_added": len(ax-old_ax), "axiom_report_entries_removed": len(old_ax-ax),
            "added_records": added, "changed_records": changed, "changed_verdicts": verdicts,
            "source_limits": {k: {f: core[k][f] for f in ("estatuto", "limites", "nao_diz")} for k in guards},
            "gate": final["gate_verdict"], "four_degrees": final["verdict_four_degrees"], "phrase_guard": guards,
            "h0dn_pairs_lines": pairs, "erratum": erratum, "controls": controls,
            "r2_pinned_release": r2["release"], "r2_matches_previous": r2 == previous["identity"],
            "r2_sources": [evidence(APP/n) for n in ("iald_r2_chat.py", "iald_r2_pins.json", "iald_motores.py")],
            "scope": "Conferência documental no Git local. A compilação e o ensaio do pacote candidato têm evidências próprias."}


if __name__ == "__main__":
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
