"""Prepare the v416 public science snapshot using the v410 offline builder."""
import argparse
import json
import re
import sys
from pathlib import Path
from uuid import uuid4

WORK = Path(__file__).resolve().parent
MISSION = Path(r"C:\IALD\Central de Patentes\work\iald_v416_20261201")
APP = Path(r"C:\IALD\projetos_pyhton\IALD")
TOOLS = APP / "canonical_releases/v410_608b7108977e/continuous_update"
if WORK != MISSION / "builder" or not __debug__:
    raise RuntimeError("Use the assigned builder directory with assertions enabled")
sys.path[:0] = [str(TOOLS), str(APP)]
from continuous_source_prepare import catalog_relative, digest, dump, git, immutable, prepare_sources
from prepare_release import prepare

def read(p):
    return json.loads(Path(p).read_bytes())

def pin(p):
    return {"path": str(p), "sha256": digest(Path(p).read_bytes())}

cfg = read(TOOLS / "config.json")
catalog = Path(cfg["installed_catalog"])
repo = Path(cfg["repository"])
vault = Path(cfg["vault_root"]) / "um_unificado_v416"
previous = vault.with_name("um_unificado_v415")
request_path = MISSION.parent / "custodia_v416_01dez/app/PEDIDO_APP_v416.json"
publication = MISSION / "PUBLICACAO_CONFERIDA.json"
reference = MISSION / "SESSION_REFERENCE.json"
candidates = APP / ".iald_runtime/science_update/candidates"
commit = read(publication)["remote_main"]
assert re.fullmatch(r"[0-9a-f]{40}", commit)
assert commit == git(repo, "rev-parse", "29a5695d^{commit}").decode().strip()
NEW = {"pedras_v416", "kh_n1_cobertura_v416", "guarda_frases_v416"}

def request_receipt():
    if not request_path.exists():
        return None
    order = read(request_path)
    assert order["versao"] == "v416"
    assert order["pin"] == next(x["sha256"] for x in read(publication)["sources"] if x["role"] == "program")
    git(repo, "merge-base", "--is-ancestor", order["commit_espelho"], commit)
    for row in read(publication)["sources"]:
        assert git(repo, "rev-parse", order["commit_espelho"]+":"+row["path"]).decode().strip() == row["git_blob"]
    for k in ("texto", "ordem"):
        assert pin(order[k])["sha256"] == order[k+"_sha256"]
        print(Path(order[k]).read_text(encoding="utf-8-sig")[:12000],flush=True)
    return {"pedido": pin(request_path), "texto": pin(order["texto"]), "ordem": pin(order["ordem"])}

def preflight():
    active = read(catalog)
    assert active["selected_science_identity"]["release"] == "v415"
    for label in ("prepare", "count"):
        row = cfg["tools"][label]
        assert pin(row["path"])["sha256"] == row["sha256"]
    rows = {}
    for entry in read(publication)["sources"]:
        role, rel = entry["role"], entry["path"]
        assert rel == catalog_relative(active["published_evidence"][role]["url"])
        raw = git(repo,"cat-file","blob",commit+":"+rel)
        assert len(raw)==entry["bytes"] and digest(raw)==entry["sha256"]
        if role != "program":
            rows[role] = json.loads(raw)
    core, seal, proof = rows["result"]["core"], rows["seal"], rows["proof_manifest"]
    assert seal["um_version"]=="v416" and seal["fail_closed_selftest"]=="FAIL_CLOSED_SELFTEST_PASSED"
    for entry in read(publication)["sources"]:
        if entry["role"] != "seal":
            assert seal["sha256"][Path(entry["path"]).name]==entry["sha256"]
    assert proof["formal_source_hash"]==seal["formal_source_hash"]
    old=read(previous/"um_absoluto.json")["core"]
    assert core.keys()-old.keys()==NEW and not old.keys()-core.keys()
    final=core["final_proof_v415"]
    assert (seal["qg_closure_verdict"],seal["qg_closure_verdict_four_degrees"])==(final["gate_verdict"],final["verdict_four_degrees"])
    assert final["nature"]["outcome"]=="NOT_FALSIFIED" and final["computation"]["bare_machine"]["status"]=="OPEN"
    for k in NEW-{"guarda_frases_v416"}:
        assert core[k]["all_verified"] is True and core[k]["does_not_gate_core"] is True
        assert not core[k]["guarda_p18_violacoes"] and core["guarda_frases_v416"][k]["n_violacoes"]==0
    data={"identity":{"release":"v416","commit":commit,"source_sha256":seal["sha256"]["um.py"]},
          "publication":pin(publication),"reference":pin(reference),"baseline":pin(catalog),
          "previous_result":pin(previous/"um_absoluto.json"),"formal_files":len(proof["formal_files_sha256"]),
          "reported_terms":len(proof["axiom_report"]),"new":sorted(NEW),
          "changed_existing":sorted(k for k in old if old[k]!=core[k]),
          "statutes":{k:{f:core[k][f] for f in ("estatuto","verdict","limites","nao_diz")} for k in sorted(NEW-{"guarda_frases_v416"})},
          "phrase_guard":core["guarda_frases_v416"],"gate":seal["qg_closure_verdict"],
          "four_degrees":seal["qg_closure_verdict_four_degrees"]}
    prior = WORK/"PUBLIC_INPUTS.json"
    immutable(prior,dump(data))
    return data

def output():
    name=read(WORK/"MANUAL_CANDIDATE.json")["name"]
    if not re.fullmatch(r"v416_manual_29a5695d_[0-9a-f]{10}",name):
        raise ValueError("Unexpected manual candidate name")
    dest=candidates/name
    assert dest.resolve().parent==candidates.resolve()
    assert (dest/"SESSION_REFERENCE.json").read_bytes()==reference.read_bytes()
    return dest

def build():
    data=preflight()
    order=request_receipt()
    custody=vault/"CUSTODY_MANIFEST.json"
    if not custody.is_file():
        raise SystemExit("AGUARDA_COFRE "+str(custody))
    cm=read(custody)
    assert cm["version"]=="v416" and cm["mismatches"]==0 and cm["artifacts"]
    assert cm["gate"]==data["gate"] and cm["gate_quatro_degraus"]==data["four_degrees"]
    assert cm["formal_source_hash"]==read(vault/"um_absoluto_selo.json")["formal_source_hash"]
    for e in read(publication)["sources"]:
        p=vault/Path(e["path"]).name
        assert pin(p)["sha256"]==e["sha256"] and p.stat().st_size==e["bytes"]
    recorded={r["file"] for r in cm["artifacts"]}
    assert all(Path(r["path"]).name in recorded for r in read(publication)["sources"])
    if (WORK/"MANUAL_CANDIDATE.json").is_file():
        dest=output()
    else:
        dest=candidates/("v416_manual_"+commit[:8]+"_"+uuid4().hex[:10])
        assert dest.resolve().parent==candidates.resolve()
        dest.mkdir(exist_ok=False)
        immutable(dest/"SESSION_REFERENCE.json",reference.read_bytes())
        immutable(WORK/"MANUAL_CANDIDATE.json",dump({"name":dest.name,"directory":str(dest),"reference":pin(reference)}))
    desc={"identity":data["identity"],"commit":commit,"vault":str(vault),"custody_sha256":pin(custody)["sha256"],
          "seal_sha256":pin(vault/"um_absoluto_selo.json")["sha256"],"installed_catalog":str(catalog),"repository":str(repo)}
    import iald_kernel, iald_jev_control
    desc.update(prepare_sources(desc,dest/"source",iald_kernel.extract_sources,iald_jev_control))
    immutable(dest/"candidate.json",dump(desc))
    if not (dest/"package/release.json").exists():
        prepare(dest/"candidate.json",dest/"package")
    assert data["baseline"]==pin(catalog)
    immutable(WORK/"BUILD.json",dump({"descriptor":pin(dest/"candidate.json"),"source_manifest":pin(desc["source_manifest"]),
        "custody":pin(custody),"custody_artifacts":len(cm["artifacts"]),"pedido_at_build":order,
        "reference":pin(reference),"baseline":data["baseline"],"publication":pin(publication)}))
    print("PREPARED",dest,flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("step",choices=("preflight","build"))
    if parser.parse_args().step=="build":
        build()
    else:
        data=preflight()
        print("PUBLIC_INPUTS_VERIFIED",data["identity"],"cofre",(vault/"CUSTODY_MANIFEST.json").is_file(),"pedido",request_receipt())
