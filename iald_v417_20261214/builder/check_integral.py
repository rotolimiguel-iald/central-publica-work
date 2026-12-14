"""Ensaios locais do slot e da qualificação. As identidades de fixture são sintéticas."""
from pathlib import Path
from tempfile import TemporaryDirectory
import build_integral as build

def reject(action):
    try:
        action()
    except (ValueError, AssertionError):
        return
    raise AssertionError("Controle negativo foi admitido")

def run(root):
    dest=root/"417"
    state=root/"state.json"
    exp={"identity":"fixture"}
    build.check_slot(dest,state,exp)
    dest.mkdir()
    reject(lambda: build.check_slot(dest,state,exp))
    build.immutable(state,build.dump(exp))
    reject(lambda: build.check_slot(dest,state,exp))
    build.immutable(dest/"STAGING_OWNER.json",build.dump(exp))
    build.check_slot(dest,state,exp)
    reject(lambda: build.check_slot(dest,state,{"identity":"outra"}))
    assert build.read(state)==exp
    core,seal=build.verify_science(build.RUN)
    docs=[dict(id="estado_atual_publico_integral",url="fixture-local",public_sha256="fixture")]
    build.immutable(root/"source.json",build.dump({"entries":docs}))
    def unit(name,text,document):
        return dict(id=name, document_id=document,text=text,sha256=build.digest(text.encode()),line_start=1,line_end=2)
    h=core["h0dn_bg1_v411"]
    section="ressalvas_secao8\n"+"\n".join(h["ressalvas_secao8"]+h["o_que_o_teste_nao_decide"])
    items=[unit("readme_publico_integral_section_0","fixture H0DN v417 "+seal["qg_closure_verdict"]+" "+seal["sha256"]["um.py"],"readme_publico_integral"),
           unit("qualificadores",section,"estado_atual_publico_integral"),
           unit("ancora","## A cadeia canônica (do Um à massa)","um_forma_canonica_integral")]
    for key in core:
        if key.endswith("_v417"):
            row=unit("topic_"+build.digest(key.encode())[:20],build.js({"core":{key:core[key]}}).decode(),"resultado_publicado_integral")
            row["label"]=key
            items.append(row)
    for mode in ("ok","ressalva_ausente","painel_obsoleto"):
        pkg=root/mode
        pkg.mkdir()
        rows=[dict(u) for u in items]
        if mode=="ressalva_ausente":
            rows[1]["text"]=section.replace(h["ressalvas_secao8"][-1],"")
        if mode=="painel_obsoleto":
            rows[0]["text"]=rows[0]["text"].replace("v417","v416")
        files={"units.json":build.js(rows),"native_prefix.md":b"fixture","prefix.md":b"fixture","jev.json":b"{}"}
        artifacts=[]
        for name,raw in files.items():
            build.immutable(pkg/name,raw)
            artifacts.append(dict(path=name,sha256=build.digest(raw),bytes=len(raw)))
        build.immutable(pkg/"release.json",build.js(dict(artifacts=artifacts,limits=dict(fixed_prefix_bytes=150000))))
        def qualify():
            return build.qualify(pkg,{"source_manifest":str(root/"source.json")},core,seal)
        if mode=="ok":
            roles=qualify()
            assert set(roles)=={"anchor","panel","qualifiers"}
            assert (pkg/"jev_control_v417.json").read_bytes()==files["jev.json"]
            assert seal["third_party_v417"]["commit"] in (pkg/"native_prefix.md").read_text(encoding="utf8")
        else:
            reject(qualify)

if __name__=="__main__":
    assert build.synchronize()["ready"]
    with TemporaryDirectory() as work:
        run(Path(work))
    print("PASS: slot livre, 3 recusas de colisão/vínculo, retomada, qualificação do selo, 2 recusas semânticas")
