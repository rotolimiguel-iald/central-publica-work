"""Validate the manual candidate using the installed reader and immutable Git objects."""
import hashlib
import json
from pathlib import Path
from build import WORK, MISSION, NEW, commit, catalog, repo, vault, pin, read, output, immutable, dump, git, digest, request_receipt
from custody_rules import check as check_custody_rules
from continuous_source_prepare import catalog_relative
from iald_science_snapshot import ScienceSnapshot

def verify_files(root,rows):
    checked={}
    for row in rows:
        path=(root/row["path"]).resolve(strict=True)
        assert path.is_relative_to(root.resolve()) and path.stat().st_size==row["bytes"]
        sha=pin(path)["sha256"]
        assert sha==row["sha256"] and checked.get(row["path"],sha)==sha
        checked[row["path"]]=sha
    return checked

def roundtrip(snap,ident,expected):
    sha=hashlib.sha256()
    offset=pages=size=0
    while True:
        page=snap.execute_tool("fetch_tgl",{"id":ident,"offset":offset,"max_chars":50000})
        assert page["offset"]==offset and page["identity"]==snap.check() and page["sha256"]==expected
        raw=page["text"].encode()
        pages+=1
        size+=len(raw)
        sha.update(raw)
        if page["next_offset"] is None:
            break
        assert page["next_offset"]>offset
        offset=page["next_offset"]
    assert sha.hexdigest()==expected
    return {"id":ident,"bytes":size,"pages":pages,"sha256":expected}

def main():
    dest=output()
    pkg=dest/"package"
    release=read(pkg/"release.json")
    report=read(WORK/"QUALIFIERS.json")
    pub=read(WORK/"PUBLIC_INPUTS.json")
    assert pin(catalog)==pub["baseline"] and pin(pkg/"release.json")==report["manifest"]
    assert release["jev_file"]=="jev_control_v416.json" and (pkg/release["jev_file"]).read_bytes()==(pkg/"jev.json").read_bytes()
    desc=read(dest/"candidate.json")
    assert pin(desc["source_manifest"])["sha256"]==desc["source_manifest_sha256"]==release["source_manifest_sha256"]
    src=read(desc["source_manifest"])
    source_files=verify_files(dest/"source",src["source_artifacts"])
    packaged=verify_files(pkg,release["artifacts"])
    cm=read(vault/"CUSTODY_MANIFEST.json")
    assert cm["custodia"] and len({r["file"] for r in cm["artifacts"]})==len(cm["artifacts"])==cm["n_artifacts"]
    assert cm["um_py_pin"]==pub["identity"]["source_sha256"]
    for r in cm["artifacts"]:
        path=(vault/r["file"]).resolve(strict=True)
        assert path.is_relative_to(vault) and pin(path)["sha256"]==r["sha256"]
    public={}
    def blob(row,path):
        rel=catalog_relative(row["url"])
        assert "/"+commit+"/" in row["url"]
        if rel not in public:
            public[rel]=digest(git(repo,"cat-file","blob",commit+":"+rel))
        assert pin(path)["sha256"]==public[rel]
        return public[rel]
    snap=ScienceSnapshot.capture(pkg/"release.json")
    assert all(snap.identity[k]==v for k,v in pub["identity"].items())
    packet=snap.routing_memory()[1]
    assert packet["release"]=="v416" and snap.catalog.source_sha==pub["identity"]["source_sha256"]
    docs={d["id"]:d for d in release["documents"]}
    for row in src["entries"]:
        d=docs[row["id"]]
        assert row["url"]==d["url"] and blob(row,pkg/d["path"])==row["public_sha256"]
    for k in ("program","seal","result","proof_manifest"):
        row=src["published_evidence"][k]
        assert blob(row,row["path"])==row["public_sha256"]
    for row in src["published_evidence"].get("hypothesis_sources",[]):
        blob(row,pkg/"kernel"/row["catalog_path"])
    proof=read(src["published_evidence"]["proof_manifest"]["path"])
    for name,sha in proof["formal_files_sha256"].items():
        assert packaged["kernel/"+name]==sha==source_files["kernel/"+name]
    assert set(proof["formal_files_sha256"])==set(snap.catalog.records)
    core=read(vault/"um_absoluto.json")["core"]
    assert read(pkg/docs["resultado_publicado_integral"]["path"])["core"]==core
    appendix=(WORK/"PREFIX_APPENDIX.txt").read_bytes()
    for prefix in (snap.prefix,snap.native_prefix):
        assert prefix.encode().endswith(appendix)
    recovered=[roundtrip(snap,ident,r["sha256"]) for ident,r in snap._documents.items()]
    new={}
    for key in sorted(NEW|{"h0dn_bg1_v411","final_proof_v415"}):
        u,=[u for u in snap._units if u.get("label")==key]
        assert json.loads(u["text"])["core"][key]==core[key]
        if key in NEW:
            assert u["id"]==report["records"][key]["id"] and u["id"] in snap.prefix
        results=snap.execute_tool("search_tgl",{"query":key,"limit":8})["results"]
        rank=next((i for i,r in enumerate(results,1) if r["fetch_id"]==u["id"]),None)
        assert rank is not None,key
        new[key]={**roundtrip(snap,u["id"],u["sha256"]),"rank":rank}
    by_id={u["id"]:u for u in snap._units}
    for ident in report["bound"]:
        assert by_id[ident]["related_sources"]==[report["H0DN"]]
    checks=[]
    for q in ("pedras_v416","kh_n1_cobertura_v416","H0DN BG1 Cefeidas livres","Haja Luz"):
        selected=snap.pre_retrieve([{"role":"user","content":q}])
        assert all(r["whole_unit"] for r in selected["receipt"]["units"])
        size=len(selected["prompt"].encode())
        assert size<=release["limits"]["retrieval_bytes"]
        checks.append({"query":q,"bytes":size,"sources":selected["receipt"]["source_ids"]})
    assert pin(catalog)==pub["baseline"]
    immutable(WORK/"RECOVERY.json",dump({"identity":snap.check(),"documents":recovered,"units":len(snap._units),
        "new_and_continuity":new,"public_blobs":public,"formal_files":len(snap.catalog.records),
        "reported_terms":len(proof["axiom_report"]),"package_files":len(packaged),"source_files":len(source_files),
        "routing_packet":packet,"selection":checks,"custody_semantics":check_custody_rules(core),"pedido_at_verification":request_receipt(),
        "scope":"Recuperação integral por páginas e hash. Conferência dos bytes formais contra o relatório publicado."}))
    print("RECOVERED",len(recovered),len(snap._units),len(snap.catalog.records))
if __name__=="__main__":
    main()
