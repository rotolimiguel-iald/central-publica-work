"""Exercise bounded qualifiers on pinned publication bytes before custody arrives."""
import json
import re
from build import WORK, cfg, catalog, repo, commit, read, git, immutable, dump, digest, catalog_relative
from qualify import qualifier

def public_sections(entry,raw):
    text=raw.decode("utf8")
    doc_id=entry["id"]
    if doc_id=="resultado_publicado_integral":
        for name,value in json.loads(raw)["core"].items():
            body=json.dumps({"core":{name:value}},ensure_ascii=False,indent=2)
            yield {"id":"topic_"+digest(name.encode())[:20],"document_id":doc_id,"label":name,"text":body,
                   "sha256":digest(body.encode()),"json_pointer":"/core/"+name.replace("~","~0").replace("/","~1")}
        return
    marks=[m.start() for m in re.finditer(r"(?m)^(?:#{1,2} |\\(?:section|chapter)\*?\{)",text)]
    cuts=sorted({0,*marks,len(text)})
    for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
        body=text[a:b]
        yield {"id":doc_id+"_section_"+str(i),"document_id":doc_id,"text":body,"sha256":digest(body.encode()),
               "line_start":text.count("\n",0,a)+1,"line_end":text.count("\n",0,b)+1}

def main():
    from urllib.parse import quote
    tracked=[]
    units=[]
    for entry in read(catalog)["entries"]:
        rel=catalog_relative(entry["url"])
        blob=git(repo,"cat-file","blob",commit+":"+rel)
        path=repo/rel
        assert path.read_bytes()==blob
        row=dict(entry,path=str(path),public_sha256=digest(blob),
                 url="https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/"+commit+"/"+quote(rel,safe="/"))
        tracked.append(row)
        units.extend(public_sections(row,blob))
        if row["id"]=="resultado_publicado_integral":
            core=json.loads(blob)["core"]
        if row["id"]=="um_selo_publicado_integral":
            seal=json.loads(blob)
    appendix,receipt=qualifier(units,tracked,core,seal)
    immutable(WORK/"PREFIX_APPENDIX.txt",appendix)
    immutable(WORK/"QUALIFIERS_PUBLIC.json",dump({**receipt,"appendix_sha256":digest(appendix),"commit":commit,
              "scope":"Prévia dos qualificadores nos documentos admitidos do commit. A conferência final usa o snapshot do candidato."}))
    print("PUBLIC_QUALIFIERS",len(receipt["bound"]),"units linked;",len(appendix),"bytes")
if __name__=="__main__":
    main()
