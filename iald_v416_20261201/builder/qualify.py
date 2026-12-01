"""Qualify both fixed prefixes from sealed fields and bind H0DN references."""
import json
import os
import re
from pathlib import Path
from build import WORK, NEW, output, read, pin, immutable, dump, digest, vault
from prepare_release import js

def replace(path, raw):
    stage=path.with_name(path.name+".qualifying")
    immutable(stage,raw)
    os.replace(stage,path)
    assert path.read_bytes()==raw

def qualifier(units, documents, core, seal):
    source={r["id"]:r for r in documents}
    by_label={u["label"]:u for u in units if "label" in u}
    panel,=[u for u in units if u["id"]=="readme_publico_integral_section_0"]
    section,=[u for u in units if u["document_id"]=="estado_atual_publico_integral"
              and u["text"].startswith("## ") and "ressalvas_secao8" in u["text"][:900]]
    h=core["h0dn_bg1_v411"]
    limits=section["text"].split("**O que o teste não decide",1)[1]
    assert re.findall(r"(?m)^[1-7]\. ([^\r\n]+)",section["text"])==h["ressalvas_secao8"] and len(h["ressalvas_secao8"])==7
    assert re.findall(r"(?m)^- ([^\r\n]+)",limits)==h["o_que_o_teste_nao_decide"] and len(h["o_que_o_teste_nao_decide"])==5
    doc=source[section["document_id"]]
    ref={k:section[k] for k in ("document_id","sha256","line_start","line_end")}
    ref.update(unit_id=section["id"],url=doc["url"],document_sha256=doc["public_sha256"],required_for="ANY_H0DN_USE")
    main=re.compile(r"(?<!\d)6[.,]11(?!\d)")
    stress=re.compile(r"(?<!\d)4[.,]38(?!\d)")
    bound=[]
    for u in units:
        t=u["text"]
        if main.search(t):
            assert stress.search(t), u["id"]
        if main.search(t) or "h0dn" in (t+u.get("label","")).casefold():
            u["related_sources"]=[ref.copy()]
            bound.append(u["id"])
    for ident in ("estado_atual_publico_integral","readme_publico_integral","indice_publico_dos_conceitos_integral"):
        for line in Path(source[ident]["path"]).read_text(encoding="utf8").splitlines():
            if main.search(line):
                assert stress.search(line), ident
    gate,four=seal["qg_closure_verdict"],seal["qg_closure_verdict_four_degrees"]
    assert all(v in panel["text"] for v in (gate,"four degrees unchanged, beside (row 10)","13/11/2026",
                "descoberta autoevidente em dados públicos, carente de creditação acadêmica",
                "a self-evident discovery in public data, lacking academic accreditation"))
    state=Path(doc["path"]).read_text(encoding="utf8")
    assert "Beside item 3 of the errata" in state
    arc,=[line for u in units if u["document_id"]=="readme_publico_integral"
          and u["text"].startswith("## P = nP in the classes") for line in u["text"].splitlines() if "O arco:**" in line]
    assert all(v in arc for v in ("AlvoDaMaquinaComLeitor","a_maquina_com_o_leitor_decide_SAT","AlvoFechamentoComputacional","[OPEN]","v416"))
    lines=["CIÊNCIA VIGENTE DO SELO v416",panel["text"],"qg_closure_verdict_four_degrees = "+four,arc,
           "H0DN × BG1 requer as duas linhas, as sete ressalvas e os cinco limites em toda leitura.",doc["url"],section["id"],section["text"]]
    records={}
    for key in sorted(NEW):
        u=by_label[key]
        assert json.loads(u["text"])=={"core":{key:core[key]}}
        records[key]={k:u[k] for k in ("id","document_id","json_pointer","sha256")}
        records[key].update(document_sha256=source[u["document_id"]]["public_sha256"],url=source[u["document_id"]]["url"])
        lines.append(f"{key} · fetch_tgl {u['id']} · {u['json_pointer']}")
        if key=="guarda_frases_v416":
            lines.append("[REAL — guarda registrada no resultado selado] "+json.dumps(core[key],ensure_ascii=False))
        else:
            v=core[key]
            lines.extend([v["estatuto"],v["verdict"],*v["limites"],*["O registro exclui a afirmação de "+t for t in v["nao_diz"]]])
    lines.extend(["As leituras do operador conservam o estatuto [INPUT/ONTO] do registro pedras_v416.",
                  source["resultado_publicado_integral"]["url"]])
    return ("\n"+"\n".join(lines)+"\n").encode(),{"H0DN":ref,"bound":bound,"reservations":7,"limits":5,"records":records,
           "panel":panel["id"],"gate":gate,"four_degrees":four,"arc":arc}

def main():
    dest=output()
    pkg=dest/"package"
    release=read(pkg/"release.json")
    assert release["identity"]["release"]=="v416"
    if (WORK/"QUALIFIERS.json").exists():
        assert read(WORK/"QUALIFIERS.json")["manifest"]==pin(pkg/"release.json")
        return
    assert release["jev_file"]=="jev.json"
    units=read(pkg/"units.json")
    docs=read(dest/"source/source_manifest.json")["entries"]
    block,report=qualifier(units,docs,read(vault/"um_absoluto.json")["core"],read(vault/"um_absoluto_selo.json"))
    alias="jev_control_v416.json"
    changes={"units.json":js(units),alias:(pkg/"jev.json").read_bytes()}
    for name in ("native_prefix.md","prefix.md"):
        raw=(pkg/name).read_bytes()
        changes[name]=raw if raw.endswith(block) else raw+block
        assert len(changes[name])<=release["limits"]["fixed_prefix_bytes"]
    for name,raw in changes.items():
        if name==alias:
            immutable(pkg/name,raw)
        else:
            replace(pkg/name,raw)
    release["jev_file"]=alias
    release["artifacts"].append({"path":alias})
    for item in release["artifacts"]:
        raw=(pkg/item["path"]).read_bytes()
        if item["path"] not in changes:
            assert len(raw)==item["bytes"] and digest(raw)==item["sha256"]
        item.update(bytes=len(raw),sha256=digest(raw))
    replace(pkg/"release.json",js(release))
    report.update(manifest=pin(pkg/"release.json"),alias=pin(pkg/alias),prefixes=[pin(pkg/n) for n in ("prefix.md","native_prefix.md")])
    immutable(WORK/"QUALIFIERS.json",dump(report))
    print("QUALIFIED",len(report["bound"]))
if __name__=="__main__":
    main()
