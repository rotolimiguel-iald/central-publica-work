"""Reconcile new records against available vault facts and custody corrections."""
import re
from build import WORK, NEW, vault, request_path, read, pin

def check(core):
    records=NEW-{"guarda_frases_v416"}
    report={"records":sorted(records),"receipts":{},"missing":[]}
    sources=report["receipts"]
    facts=vault/"FATOS_CUSTODIA.json"
    if facts.exists():
        v=read(facts)
        assert v["versao"]=="v416" and v["anterior"]=="v415"
        assert set(v["registros_novos"])==records and set(v["blocos_auxiliares_novos"])==NEW-records and not v["registros_sumidos"]
        sources["facts"]=pin(facts)
    else:
        report["missing"].append(facts.name)
    base=vault/"SEMANTICA_CUSTODIA.json"
    revisions=[(0,base)] if base.exists() else []
    for path in vault.glob("SEMANTICA_CUSTODIA.rev*.json"):
        number=re.fullmatch(r"SEMANTICA_CUSTODIA\.rev(\d+)\.json",path.name)
        if number:
            revisions.append((int(number[1]),path))
    if revisions:
        revisions.sort()
        v=read(revisions[-1][1])
        assert v["versao"]=="v416" and set(v["blocos"])==records
        for key,rule in v["blocos"].items():
            assert all(t in core[key]["verdict"] for t in rule["verdict_deve_conter"])
            assert all(t not in core[key]["verdict"] for t in rule["verdict_nao_deve_conter"])
        sources["semantics"]=[pin(p) for _,p in revisions]
        report["current_semantics"]=pin(revisions[-1][1])
        report["semantic_fields_for_reviewer"]={k:r.get("campos",[]) for k,r in v["blocos"].items()}
        report["permitted_changes"]=v["mudados_permitidos"]
    else:
        report["missing"].append(base.name)
    custody=request_path.parent.parent
    comparison=custody/"medicao_v416_contra_v415.json"
    if comparison.exists():
        v=read(comparison)
        assert set(v["blocos_novos_desde_v415"]["nomes"])==records
        sources["comparison"]=pin(comparison)
        report["comparison_pass_as_recorded"]=v["pass"]
    else:
        report["missing"].append(comparison.name)
    scopes=custody/"textos_blocos_novos.json"
    if scopes.exists():
        v=read(scopes)
        assert set(v)==records
        for key,fields in v.items():
            for field,row in fields.items():
                assert row["valor"]==core[key][field],(key,field)
        sources["scopes"]=pin(scopes)
    else:
        report["missing"].append(scopes.name)
    return report
