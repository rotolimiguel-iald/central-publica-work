from pathlib import Path
from collections import Counter
import ast, hashlib, json, os, re, subprocess
import proposta

out = Path(__file__).resolve().parent
bench = out.parent
r2 = bench / "T17_R2"
v = proposta.V
rnd = proposta.ROUND
old = proposta.PREV
def read(p):
    return json.loads(p.read_bytes())
def sha(b):
    return hashlib.sha256(b).hexdigest()
def pin(p):
    return sha(p.read_bytes())
def git(repo,*args):
    return subprocess.check_output(["git","-C",str(repo),*args])
def write(name, data):
    with (out/name).open("x",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
def flags(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            if line.startswith("_LEAN_THEOREM_FLAGS = {"):
                lines=[line.partition("=")[2].strip()]
                for part in stream:
                    lines.append(part)
                    if part.startswith("}"):
                        return ast.literal_eval("\n".join(lines))
    raise ValueError("Tabela literal ausente")

m0,m1=[read(p/"tgl_kernel_proof_manifest.json") for p in (old,rnd)]
repo=Path("C:/IALD/Artigo/the_boundary")
pub={}
for ver,path in (("v416",old),("v417",rnd)):
    commit=git(repo,"log","-1","--format=%H","--fixed-strings","--grep=custodia("+ver+"):","refs/remotes/origin/main").decode().strip()
    assert commit
    for name,prefix in (("um_absoluto_selo.json",""),("tgl_kernel_proof_manifest.json","Lean/")):
        assert sha(git(repo,"show",commit+":Um (absoluto) — Grande Atrator/"+prefix+name))==pin(path/name)
    pub[ver]=commit
f0=m0["formal_files_sha256"]; f1=m1["formal_files_sha256"]
changed={k:[h,f1[k]] for k,h in f0.items() if k in f1 and f1[k]!=h}
deleted=sorted(f0.keys()-f1.keys())
added=f1.keys()-f0.keys()
cat=read(v/"PEDRAS_v417.json")
house={e["rel"]:e for e in cat["pedras"]}
deps={e["rel"]:e for e in cat["terceiros"]}
assert not deleted and set(changed)=={"TGLExt.lean"} and not house.keys() & deps.keys()
assert added==house.keys()|deps.keys() and len(added)==len(cat["pedras"])+len(cat["terceiros"])
src=read(v/"MANIFESTO_FONTES_v417.json")
lib=src["biblioteca"]
clone=Path("C:/IALD/Artigo/.iald_session/goal_p_np_deps/clrs_reference")
tree={}
for row in git(clone,"ls-tree","-rz",lib["commit"]).split(b"\0"):
    if row:
        entry,rel=row.split(b"\t",1)
        tree[rel.decode()]=entry.split()[-1].decode()
# Reuse only the two pure textual functions of the original builder.
builder=v/"montar_fontes_v417.py"
nodes=[n for n in ast.parse(builder.read_bytes()).body if isinstance(n,ast.FunctionDef) and n.name in {"cabecalho","terceiro"}]
ns={"re":re,"LIBROOT":"CLRSLean","LIBNEW":"TGLExt.CLRSLean"}
exec(compile(ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[])),str(builder),"exec"),ns)
listed={}
for entry in lib["modulos"]:
    original=entry["caminho_no_repositorio"]
    rel="TGLExt/"+original.removeprefix("src/")
    assert rel not in listed and tree[original]==entry["git_blob"]==deps[rel]["git_blob"]
    listed[rel]=entry
    data=(Path(src["pasta"])/"biblioteca"/original.removeprefix("src/")).read_bytes()
    assert sha(data)==entry["sha256"] and hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==tree[original]
    transformed,count,_=ns["terceiro"](data.decode(),lib,entry)
    assert count==len(entry["imports_biblioteca"]) and transformed.encode()==(rnd/"tgl_kernel"/rel).read_bytes()
assert listed.keys()==deps.keys()
# Check the old and new signed programs' flag maps without executing them.
previous,current=[flags(p/"um.py") for p in (old,rnd)]
newflags={k:n for k,n,_,_ in read(v/"kernel/FLAGS_v417.json")["flags"]}
assert len(newflags)==3003 and not (previous.keys() & newflags.keys()) and previous|newflags==current
actual=read(rnd/"um_absoluto.json")["core"]["kernel_formalization"]
assert all(actual.get(k) is True for k in current)
report=read(out/"RESULTADO_PROPOSTA.json")
base=read(r2/"RESULTADO_PROPOSTA.json")
assert all(report[k]==base[k] for k in base if k!="sources")
assert read(out/"testemunhos_n1k.json")==read(r2/"testemunhos_n1k.json")
rr=read(out/"recusa.json"); ref=read(r2/"recusa.json")
assert all(rr[k]==ref[k] for k in ("rejected","reason","generator","criteria_source"))
rejected=set(rr["rejected"]); assert rejected<=deps.keys() and rejected.isdisjoint(house)
# Counterchecks distinguish the helper predicate from the pinned whole-file gate.
rel=next(iter(sorted(rejected)))
raw=(rnd/"tgl_kernel"/rel).read_bytes()
frozen=Path(src["pasta"])/"biblioteca"
header_edit=raw.replace(b"Third-party source",b"Third-party sample",1)
assert header_edit!=raw
proposta.third_party(rel,header_edit,lib,listed,frozen)
assert sha(header_edit)!=f1[rel]
with_import=next(r for r in deps if deps[r]["imports_trocados"])
body=(rnd/"tgl_kernel"/with_import).read_bytes()
edited=re.sub(rb"(?m)^(.*?\bimport\s+(?:all\s+)?)TGLExt\.(CLRSLean\b)",rb"\1\2",body,count=1)
assert edited!=body
proposta.third_party(with_import,edited,lib,listed,frozen)
assert sha(edited)!=f1[with_import]
# Compare reducer key surfaces; a missing flag row can leave every module represented.
rows=read(v/"kernel/FLAGS_v417.json")["flags"]
many=Counter(x[2] for x in rows)
cut=next(i for i,row in enumerate(rows) if many[row[2]]>1)
reduced=rows[:cut]+rows[cut+1:]
assert {x[2] for x in reduced}=={x[2] for x in rows} and len(reduced)!=len(newflags)
summary=dict(reviewer=os.environ["CODEX_THREAD_ID"],status="DIAGNOSTICO_REPRODUZIDO_PROPOSTA_CONDICIONAL",commits=pub,library_commit=lib["commit"],external_files=len(listed),house_files=len(house),added=len(added),modified_existing=changed,deleted=deleted,rejected=len(rejected),old_flags=len(previous),new_flags=len(newflags),all_flags=len(current),previous_axioms=report["previous_axiom_sets"],measured=report["measured"],rejected_without_provenance=sum(not d["declarations"] for d in report["details"]),reasons=dict(sum((Counter(d["reasons"]) for d in report["details"]),Counter())),negative_controls=report["controls"],extra_controls={"changed_header_accepted_by_inverse":rel,"one_import_left_unrelocated_accepted_by_inverse":with_import,"both_full_pins_reject":True,"flag_removed_same_module_coverage":rows[cut][0]},sources={str(path):pin(path) for path in (v/"CANDIDATO_v417.json",v/"PEDRAS_v417.json",v/"MANIFESTO_FONTES_v417.json",v/"kernel/FLAGS_v417.json",builder,r2/"proposta.py",r2/"diagnosticar.py",out/"recusa.json",out/"testemunhos_n1k.json",out/"RESULTADO_PROPOSTA.json",Path(__file__))})
write("REVISAO.json",summary)
print({k:summary[k] for k in ("old_flags","all_flags","added","modified_existing","reasons")})
