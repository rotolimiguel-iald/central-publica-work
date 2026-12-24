"""Validate the existing candidate without counts, services, mission operations or writes."""
import sys
import json
from datetime import datetime, timezone
from pathlib import Path
import audit_package_final as audit
from audit_context import inventory
from audit_public import (WORK, REVIEW, REFERENCE, CATALOG, APP, check, read, hash_file, unique,
                          evidence, inside, digest, audit as public_audit)

def pre():
    check(sys.dont_write_bytecode and __debug__, "Use python -B")
    candidate=audit.CANDIDATES / "419"
    package=candidate / "package"
    original=WORK/"ORIGINAL.txt"
    check(candidate.resolve()==candidate and candidate.parent.resolve()==audit.CANDIDATES and
          (candidate/"SESSION_REFERENCE.json").read_bytes()==REFERENCE.read_bytes() and
          read(REFERENCE)["objective_sha256"]==hash_file(original),"Origem da candidata")
    report=read(audit.RECEIPT)
    check(public_audit()==report,"Baseline pública, histórica ou de execução mudou")
    check(audit.custody(report)==read(WORK/"CUSTODIA_CONFERIDA.json")["manifest"],"Cofre")
    old=read(REVIEW/"HISTORY_V418_R1.json")
    check(old==inventory(Path(read(CATALOG)["science_snapshot"]["path"])),"Base v418")
    protected=report["controls"]+report["additional_runtime"]
    unique(protected,"path")
    prefile=package/"native/PREFLIGHT.json"
    prepin=evidence(prefile)
    m=read(package/"release.json")
    pins=unique(m["artifacts"],"path")
    fixed={"mother.txt","operational_core.md","jev.json","jev_control_v419.json","units.json",
          "prefix.md","native_prefix.md","kernel/kernel_manifest.json","kernel_verification.json",
          "evidence/program.py","evidence/seal.json","evidence/result.json","evidence/proof_manifest.json"}
    docs={d["path"] for d in m["documents"]}
    formal={"kernel/"+name for name in read(package/"evidence/proof_manifest.json")["formal_files_sha256"]}
    check(set(pins)==fixed|docs|formal and len(set(map(Path,pins)))==len(pins),"Inventário e colisão Windows")
    check(all(not Path(n).is_absolute() and ".." not in Path(n).parts for n in pins),"Arquivos relativos")
    check(all(n["count_over_259"]==0 for n in report["path_lengths"].values()),"Caminhos UTF-16")
    audit.local_execution()
    sys.path.insert(0,str(APP))
    snap=audit.science(candidate,report)
    identity=snap.check()
    check(identity==read(WORK/"builder/INTEGRAL_DELIVERY.json")["identity"],"Identidade do construtor")
    admissions=audit.admissions(snap,old["identity"])
    intents=audit.four_counts(package,snap,pre_only=True)
    packet,meta=snap.routing_memory()
    check(meta["characters"]==len(packet) and meta["packet_bytes"]==len(packet.encode()),"Tamanho do pacote JEV")
    check(all(hash_file(Path(r["path"]))==r["sha256"] for r in protected+[prepin,report["previous"]["catalog"]]),"Pinos ao encerrar")
    check(identity["manifest_sha256"]==hash_file(package/"release.json"),"Manifesto ao encerrar")
    nfiles=sorted(p.relative_to(package/"native").as_posix() for p in (package/"native").rglob("*") if p.is_file())
    nsubjects=len([u for u in snap._units if "json_pointer" in u])
    check(nsubjects==report["core_count"],"Cobertura")
    anchor=Path(REFERENCE)
    return {
      "status":"PRE_AUDIT_LOCAL_ONLY_PENDING_COUNTS_AND_SUBMISSION",
      "reviewer":audit.REVIEWER,"timestamp_utc":datetime.now(timezone.utc).isoformat(),
      "reference":evidence(anchor),"context_id":read(anchor)["context_id"],"original":evidence(original),
      "candidate_identity":identity,"candidate":str(candidate),"release":evidence(package/"release.json"),
      "protected":protected,"memory_v418":old,"preflight":prepin,"preflight_reconstructed":intents,
      "source_comparison":evidence(audit.RECEIPT),"inputs":[evidence(f) for f in (
          WORK/"CUSTODIA_CONFERIDA.json",WORK/"PRESERVATION_BASELINE.json",WORK/"builder/INTEGRAL_DELIVERY.json",
          REVIEW/"HISTORY_V418_R1.json",candidate/"candidate.json",candidate/"admitted.json",
          candidate/"source/source_manifest.json",package/"jev_control_v419.json",package/"kernel_verification.json")],
      "tools":[evidence(REVIEW/n) for n in ("audit_package_final.py","audit_public.py","audit_context.py","audit_routes.py","pre_audit.py")],
      "measured":{"custody_files":read(WORK/"CUSTODIA_CONFERIDA.json")["total"],
        "package_artifacts":len(pins),"science_artifact_bytes":sum(x["bytes"] for x in pins.values()),
        "source_artifacts":len(read(candidate/"source/source_manifest.json")["source_artifacts"]),
        "admitted":len(m["admitted_corpus_coverage"]),"public_documents":len(report["public_catalog_entries"]),
        "documents_paginated":len(snap._documents),"topics_paginated":nsubjects,
        "units_checked":len(snap._units),"formal":len(formal),"added":report["added_records"],
        "changed":len(report["changed_records"]),"verdict_changes":report["changed_verdicts"],
        "jev_anchors":len(snap.jev_control["anchors"]),"jev_packet":meta,
        "prefixes":{k:{"bytes":len(v.encode()),"sha256":digest(v.encode())} for k,v in [("shared",snap.prefix),("native",snap.native_prefix)]},
        "prefix_limit_bytes":m["limits"]["fixed_prefix_bytes"],"admissions":admissions},
      "native_inventory":nfiles,"pending":[n for n,p in {
        "count_authorization":WORK/"ACEITE_CONTAGENS.json","count_ledger":WORK/"COUNTS.json",
        "plan":candidate/"install_plan.json","new_catalog":candidate/"next_catalog.json","historical_catalog":candidate/"historical_catalog.json",
        "expected_active":candidate/"expected_active.json","package_submission":WORK/"PACKAGE_SUBMISSION.json",
        "review_request":candidate/"REVIEW_REQUEST_V419.json","haiku_certificate":package/"native/haiku55/manifest.json",
        "sonnet_certificate":package/"native/sonnet/manifest.json"}.items() if not p.is_file()],
      "limits":["[REAL] Objetos Git e referência origin/main locais. Sem consulta remota.",
         "[REAL] Os quatro pedidos de contagem foram reconstruídos a partir dos bytes locais. Nenhum envio ou aceite foi efetuado.",
         "[OPEN] Falta validar resultados de contagem, certificados, plano, catálogos e submissão vigente.",
         "[DERIVED] A guarda do teste Qwen4 do servidor rejeitaria o manifesto candidato se o recebesse diretamente. Não se aplica à rota nativa comum.",
         "Verificação documental e de interface. Não houve instalação, prova, execução de um.py, revisão de piloto, R2 ou Bancada."],
      "decision":None,"binding_written":False,"mission_changed":False}
if __name__=="__main__":
    print(json.dumps(pre(),ensure_ascii=False,indent=2))
