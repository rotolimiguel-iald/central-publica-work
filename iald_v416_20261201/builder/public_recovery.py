"""Page through the public v416 documents with the installed app reader before vault reconciliation."""
from pathlib import Path
from build import WORK, catalog, read, repo, commit, git, digest, dump, pin, immutable
from continuous_source_prepare import catalog_relative
from iald_science_snapshot import ScienceSnapshot,terms
from preview import public_sections
from verify import roundtrip

class PublicPages:
    fetch=ScienceSnapshot.fetch
    execute_tool=ScienceSnapshot.execute_tool
    search=ScienceSnapshot.search

def main():
    fixture=PublicPages()
    fixture.identity={"release":"v416","commit":commit,"scope":"PUBLIC_READER_FIXTURE_BEFORE_CUSTODY"}
    fixture._documents={}
    fixture._units=[]
    raw_catalog=read(catalog)
    entries=raw_catalog["entries"]
    stage=read(WORK/"QUALIFIERS_PUBLIC.json")
    for row in entries+[dict(raw_catalog["published_evidence"]["program"],id="programa_publicado_integral")]:
        rel=catalog_relative(row["url"])
        raw=git(repo,"cat-file","blob",commit+":"+rel)
        doc_id=row["id"]
        fixture._documents[doc_id]={"id":doc_id,"sha256":digest(raw),"bytes":len(raw),"text":raw.decode()}
        if doc_id!="programa_publicado_integral":
            for u in public_sections(row,raw):
                u["_terms"]=frozenset(terms(u["id"]+" "+u["text"]))
                fixture._units.append(u)
    fixture.check=lambda:dict(fixture.identity)
    docs=[roundtrip(fixture,k,v["sha256"]) for k,v in fixture._documents.items()]
    new={}
    for key,r in stage["records"].items():
        rows=fixture.execute_tool("search_tgl",{"query":key,"limit":8})["results"]
        rank=next(i for i,entry in enumerate(rows,1) if entry["fetch_id"]==r["id"])
        new[key]={**roundtrip(fixture,r["id"],r["sha256"]),"rank":rank}
    report={"status":"PUBLIC_PAGINATION_VERIFIED","scope":"Documentos públicos no commit e unidades novas. O leitor instalado operou sobre os blobs Git, antes da captura final do manifesto de release.",
            "identity":fixture.identity,"documents":docs,"new":new,"reader":pin(Path(__import__("iald_science_snapshot").__file__)),
            "qualifiers":pin(WORK/"QUALIFIERS_PUBLIC.json")}
    immutable(WORK/"PUBLIC_RECOVERY.json",dump(report))
    print("PUBLIC_PAGINATION_VERIFIED",len(docs),"documents",sum(d["pages"] for d in docs),"pages",sum(d["bytes"] for d in docs),"bytes")
if __name__=="__main__":
    main()
