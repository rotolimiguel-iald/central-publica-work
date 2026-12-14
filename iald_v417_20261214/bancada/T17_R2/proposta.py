from pathlib import Path
import hashlib
import json
import re
import unicodedata
from collections import Counter

OUT=Path(__file__).resolve().parent
V=Path(r"C:/IALD/Central de Patentes/work/cadeia_de_selo/v417")
B=OUT.parent
ROUND=B/"insumos/rodada"
PREV=V.parent.parent/"iald_v416_20261201/bancada/R2/insumos/v416"

def read(p):
    return json.loads(p.read_bytes())

def sha(b):
    return hashlib.sha256(b).hexdigest()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def third_party(rel, raw, library, listed, frozen):
    require(rel in listed,"origem ausente no catálogo anterior")
    entry=listed[rel]
    original=frozen.joinpath(*Path(entry["caminho_no_repositorio"]).parts[1:]).read_bytes()
    require(sha(original)==entry["sha256"],"hash do original")
    git=hashlib.sha1(b"blob "+str(len(original)).encode()+b"\0"+original).hexdigest()
    require(git==entry["git_blob"],"blob da origem")
    head,body=raw.split(b"-/",1)
    require(library["commit"].encode() in head and git.encode() in head,"atribuição da origem")
    restored=re.sub(rb"(?m)^((?:(?:public|private|meta|all|import)[ \t]+)+)TGLExt\.(?=CLRSLean(?:\.|\s|$))",rb"\1",body.removeprefix(b"\r\n") if body.startswith(b"\r\n") else body.removeprefix(b"\n"))
    require(restored==original,"bytes além da realocação de imports")
    return entry

def house(name, module, audit, axioms, flags, flag):
    require(flags.get(flag) is True,"bandeira da casa ausente")
    require(audit.get(name)==module,"declaração sem proveniência no módulo esperado")
    require(name in axioms and set(axioms[name]) <= {"propext","Quot.sound","Classical.choice"},"axiomas da casa")

def main():
    cat=read(V/"PEDRAS_v417.json")
    cand=read(V/"CANDIDATO_v417.json")
    install=read(V/"APLICADO_AO_CANONICO_20261214_033959.json")
    require(sha((V/"CANDIDATO_v417.json").read_bytes())[:16]==install["candidato"]["sha16_arquivo"],"pino do candidato")
    require(sha((V/"PEDRAS_v417.json").read_bytes())==cand["pedras_v417_sha256"],"pino do catálogo")
    sources=V/"MANIFESTO_FONTES_v417.json"
    require(sha(sources.read_bytes())==cat["manifesto_fontes_sha256"],"pino do manifesto de fontes")
    src=read(sources)
    deps={"TGLExt/"+e["caminho_no_repositorio"].removeprefix("src/"):e for e in src["biblioteca"]["modulos"]}
    house_files={e["rel"]:e for e in cat["pedras"]}
    sealed={e["rel"]:e for e in cat["terceiros"]+cat["pedras"]}
    old=read(PREV/"tgl_kernel_proof_manifest.json")
    new=read(ROUND/"tgl_kernel_proof_manifest.json")
    for path,version in [(ROUND,417),(PREV,416)]:
        seal=read(path/"um_absoluto_selo.json")
        for f in ["um.py","um_absoluto.json","tgl_kernel_proof_manifest.json"]:
            require(sha((path/f).read_bytes())==seal["sha256"][f],f)
    diff={p for p,h in new["formal_files_sha256"].items() if old["formal_files_sha256"].get(p)!=h}
    require(not (old["formal_files_sha256"].keys()-new["formal_files_sha256"].keys()),"fonte anterior perdida")
    require(diff-{"TGL/Audit.lean","TGLExt.lean"}==set(sealed)==set(deps)|set(house_files),"partição do delta")
    require(not (set(deps)&set(house_files)),"dupla classificação")
    for rel,e in sealed.items():
        raw=(ROUND/"tgl_kernel"/rel).read_bytes()
        require(sha(raw)==e["sha256_limpa"]==new["formal_files_sha256"][rel],rel)
        if rel in deps:
            third_party(rel,raw,src["biblioteca"],deps,Path(src["pasta"])/"biblioteca")
    for kind in ("audit","build"):
        cap=(ROUND/("tgl_kernel_"+kind+"_capture.txt")).read_bytes().replace(b"\r\n",b"\n")
        stdout=cap.split(b"--- STDOUT ---\n",1)[1].rsplit(b"\n--- STDERR ---",1)[0]
        require(sha(stdout)==new[kind+"_stdout_sha256"],kind)
        if kind=="audit":
            audit_text=stdout.decode()
    prov=dict(re.findall(r"(?m)^TGL_DECL_SOURCE\t([^\t\n]+)\t([^\t\n]+)$",audit_text))
    ax=new["axiom_report"]
    require(all(name in ax and set(ax[name])==set(v) for name,v in old["axiom_report"].items()),"assinatura de axiomas anterior perdida")
    measured=dict(zip(("decl","thm","fora_do_trio"),map(int,re.search(r"TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)",audit_text).groups())))
    require(measured==cand["cobertura"],"cobertura")
    flags=read(V/"kernel/FLAGS_v417.json")
    actual=read(ROUND/"um_absoluto.json")["core"]["kernel_formalization"]
    expected=flags["flags"]
    for flag,name,module,_ in expected:
        require(module.replace(".","/")+".lean" in house_files,"bandeira fora do catálogo da casa")
        house(name,module,prov,ax,actual,flag)
    require({row[2].replace(".","/")+".lean" for row in expected}==set(house_files),"cobertura dos módulos da casa")
    rejected=read(OUT/"testemunhos_n1k.json")
    details=[]
    for rel,r in rejected.items():
        e=deps[rel]
        source=(ROUND/"tgl_kernel"/rel).read_text(encoding="utf-8-sig")
        reasons=Counter()
        examples={}
        for name in r["provenance"]:
            term=name.split(".")[-1].strip("«»")
            if name in r["private"]:
                reason="privado"
            elif name not in r["in_manifest"]:
                reason="ausente do manifesto"
            elif not re.search(r"(?<![\w'.])"+re.escape(term)+r"(?![\w'])",source):
                reason="somente após ponto" if re.search(r"\."+re.escape(term)+r"(?![\w'])",source) else "sem token curto aceito na fonte"
            elif unicodedata.normalize("NFKC",name)!=name:
                reason="nome instável sob NFKC"
            elif name not in r["in_normalized_log"]:
                reason="ausente do log normalizado"
            else:
                raise ValueError("testemunho N1k inesperado: "+name)
            reasons[reason]+=1
            examples.setdefault(reason,name)
        details.append(dict(path=rel,source=e["caminho_no_repositorio"],origin_sha256=e["sha256"],git_blob=e["git_blob"],sealed_sha256=sealed[rel]["sha256_limpa"],catalog_theorems=e["teoremas"],declarations=len(r["provenance"]),flag_count=sum(1 for row in expected if row[2].replace(".","/")+".lean"==rel),reasons=dict(reasons) or {"nenhuma proveniência no Audit":1},examples=examples))
    rel=next(iter(rejected)); raw=(ROUND/"tgl_kernel"/rel).read_bytes()
    frozen=Path(src["pasta"])/"biblioteca"
    flag,name,module,_=expected[0]
    controls={}
    for label,call in [
        ("corpo externo alterado",lambda:third_party(rel,raw+b"\n",src["biblioteca"],deps,frozen)),
        ("módulo da casa apresentado como dependência",lambda:third_party(next(iter(house_files)),raw,src["biblioteca"],deps,frozen)),
        ("origem Git divergente",lambda:third_party(rel,raw,src["biblioteca"],{rel:dict(deps[rel],git_blob="0"*40)},frozen)),
        ("bandeira retirada",lambda:house(name,module,prov,ax,{},flag)),
        ("proveniência trocada",lambda:house(name,module+".X",prov,ax,actual,flag)),
        ("axioma extra",lambda:house(name,module,prov,{name:["extra"]},actual,flag))]:
        try: call()
        except ValueError as exc: controls[label]=str(exc)
        else: raise RuntimeError(label)
    result=dict(scope="Proposta em cópia. O T17 oficial permanece sem recibo admitido.",measured=measured,
      previous_axiom_sets=len(old["axiom_report"]),house_files=len(house_files),flags_checked=len(expected),
      dependencies=len(deps),library_commit=src["biblioteca"]["commit"],details=details,controls=controls,
      sources={str(p):sha(p.read_bytes()) for p in [V/"CANDIDATO_v417.json",V/"PEDRAS_v417.json",sources,V/"kernel/FLAGS_v417.json",OUT/"recusa.json"]})
    with (OUT/"RESULTADO_PROPOSTA.json").open("x",encoding="utf-8") as f:
        json.dump(result,f,indent=2,ensure_ascii=False)
    print(len(details),len(expected),len(deps),len(controls))
if __name__=="__main__":
    main()
