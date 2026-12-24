"""Read-only post-count entry point. No upload, acceptance, binding or installation."""
import json
import sys
from pathlib import Path
import audit_package_final as review
from audit_public import (APP, CATALOG, WORK, REVIEW, check, evidence, hash_file, read, unique, inside)

def post():
    check(sys.dont_write_bytecode and __debug__, "Execute com python -B")
    c=review.CANDIDATES/"419"
    pkg=c/"package"
    native=pkg/"native"
    paths=[WORK/n for n in ("ACEITE_CONTAGENS.json","COUNTS.json","PACKAGE_SUBMISSION.json","CANDIDATE_REFERENCE.json")]
    paths.extend(c/n for n in ("REVIEW_REQUEST_V419.json","install_plan.json","historical_catalog.json",
                                    "next_catalog.json","expected_active.json"))
    for branch in ("haiku55","sonnet"):
        paths.extend(native/branch/n for n in ("manifest.json","prefix.md","permanent_intent.json",
                                 "permanent_result.json","whole_request_intent.json","whole_request_result.json"))
    missing=[str(p.relative_to(WORK) if p.is_relative_to(WORK) else p.relative_to(c)) for p in paths if not p.is_file()]
    if missing:
        print(json.dumps({"status":"PENDING_NO_REVIEW_OR_ACCEPTANCE","missing":missing},ensure_ascii=False))
        return 2
    check(not (c/"REVIEW_BINDING.json").exists(),"Vínculo já existente. Consultar o recibo vigente.")
    pre=read(REVIEW/"PRE_REVISAO_R1.json")
    for row in pre["tools"] + [pre["source_comparison"],pre["preflight"],pre["release"],pre["original"],pre["reference"]]:
        check(evidence(Path(row["path"]))==row,"Alteração desde a revisão preliminar")
    check(not (WORK/"ACTIVATION_INTENT.json").exists(),"Reavaliar estado de implantação")
    pins=[evidence(p) for p in paths]
    ledger=read(WORK/"COUNTS.json")
    auth=read(WORK/"ACEITE_CONTAGENS.json")
    request=read(native/"PREFLIGHT.json")
    check(auth["preflight"]==evidence(native/"PREFLIGHT.json") and bool(auth["origem"]) and
          ledger["approval"]==evidence(WORK/"ACEITE_CONTAGENS.json") and ledger["endpoint"]==request["endpoint"]
          and ledger["generation"] is False and request["generation"] is False,"Autorização e escopo das contagens")
    intents=unique(request["requests"],"request_sha256")
    by_phase={(x["package"],x["phase"]):x for x in intents.values()}
    items=ledger["items"]
    check(len(items)==len(intents)==len(by_phase)==4,"Quatro fases")
    used=set()
    for item in items:
        rel=Path(item["intent"]["path"])
        branch=rel.parent.name
        phase=item["phase"]
        check((branch,phase) in by_phase and (branch,phase) not in used,"Modelo e fase")
        used.add((branch,phase))
        folder=native/branch
        i=inside(folder,phase+"_intent.json")
        r=inside(folder,phase+"_result.json")
        cert=read(folder/"manifest.json")
        row=by_phase[branch,phase]
        check(i==rel and evidence(i)==item["intent"] and read(i)==row and
              evidence(r)==item["result"] and read(r)["intent_sha256"]==hash_file(i) and
              read(r)["input_tokens"]==item["tokens"] and type(item["tokens"]) is int and
              item["tokens"]>0 and item["model"]==row["model"]==cert["model"],"Contagem vinculada")
        check(cert["schema"]=="iald.claude.memory.v1" and cert["memory_policy"]=="BOUNDED_VERSIONED_RETRIEVAL"
              and cert["prefix_file"]=="prefix.md" and Path(cert["measurement_receipt"])==folder/"whole_request_result.json",
              "Certificado")
    plan=read(c/"install_plan.json")
    check(plan["schema"]=="iald.app.data-only-plan.v1" and plan["runtime_updates"] is False and
          Path(plan["files"][-1]["destination"])==CATALOG and Path(plan["files"][-1]["source"])==c/"next_catalog.json",
          "Plano de dados e ponteiro")
    target=APP/"canonical_releases"/plan["target_name"]
    current=read(CATALOG)
    future=read(c/"next_catalog.json")
    package=read(pkg/"release.json")
    source=read(c/"source/source_manifest.json")
    check(source["source_identity"]==read(c/"candidate.json")["identity"] and
          source["source_commit"]==future["selected_science_identity"]["commit"],"Identidade da origem")
    check(current["policy"]==future["policy"] and current["document_mode"]==future["document_mode"],"Preservação")
    docs=unique(package["documents"],"id")
    entries=unique(future["entries"],"id")
    check(entries.keys()==unique(source["entries"],"id").keys(),"Inventário público do catálogo")
    for entry in source["entries"]:
        rel=docs[entry["id"]]["path"]
        check(entries[entry["id"]]==dict(entry,path=str(target/rel),public_sha256=hash_file(inside(pkg,rel))),
              "Vínculo futuro de documento")
    check(Path(future["kernel_bundle"])==target/package["kernel_root"] and
          Path(future["kernel_verification"])==target/package["kernel_verification"],"Kernel futuro")
    for k,rel in (("mother_instruction","mother.txt"),("operational_core","operational_core.md"),("jev_control",package["jev_file"])):
        check(Path(future[k]["path"])==target/rel and future[k]["sha256"]==hash_file(inside(pkg,rel)),k)
    for k in review.FILES:
        entry=future["published_evidence"][k]
        rel="evidence/"+k+Path(entry["path"]).suffix
        check(Path(entry["path"])==target/rel and entry["public_sha256"]==hash_file(inside(pkg,rel)),k)
    for entry in future["published_evidence"]["hypothesis_sources"]:
        rel=Path("kernel")/entry["catalog_path"]
        check(Path(entry["path"])==target/rel and entry["sha256"]==hash_file(inside(pkg,rel)),"Hipóteses")
    print(json.dumps({"status":"POST_COUNT_INPUTS_CHECKED_ONLY","source_identity_metadata":future.get("source_identity",{}).get("release"),
        "selected_science":future["selected_science_identity"]["release"],
        "note":"A autorização humana continua sujeita à leitura independente de origem, texto e escopo."},ensure_ascii=False))
    rc=review.main()
    check(rc==0 and pins==[evidence(p) for p in paths],"Submissão ausente ou recibos alterados")
    return 0
if __name__=="__main__":
    sys.exit(post())
