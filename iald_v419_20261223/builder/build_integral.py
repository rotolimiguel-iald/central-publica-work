"""Constrói um candidato local e verifica os bytes, sem instalar. Use Python -B."""
import argparse
import json
import msvcrt
import os
import re
import runpy
import sys
from pathlib import Path
from uuid import uuid4

from prepare_offline import ROOT, MISSION, WORK, OLD, REF, RUN, CHAIN, mission, read, digest, roundtrip

APP = Path("C:/IALD/projetos_pyhton/IALD")
TOOLS = APP / "canonical_releases/v410_608b7108977e/continuous_update"
CANDIDATES = APP / ".iald_runtime/science_update/candidates"
PUBLIC = MISSION / "PUBLICACAO_CONFERIDA.json"
CATALOG = APP / "iald_nucleo_fixo.json"
REPO = Path("C:/IALD/Artigo/the_boundary")
VAULT = WORK.parent / "vault/originals_copy/um_unificado_v419"
MANIFEST = VAULT / "CUSTODY_MANIFEST.json"
VERSION = "v419"
ROLES = {"program":"um.py","seal":"um_absoluto_selo.json","result":"um_absoluto.json","proof_manifest":"tgl_kernel_proof_manifest.json"}
sys.path.extend([str(TOOLS), str(APP)])
from continuous_source_prepare import git, catalog_relative, immutable, dump, prepare_sources
from prepare_release import prepare, js

def hashfile(path):
    return digest(Path(path).read_bytes())

def synchronize():
    project = mission("project")
    task, = [r for r in project["projection"]["active"] if r["id"] == "update"]
    owner = read(MISSION / "UNIT.json")[0]["dono"]
    assert task["lease"]["owner"] == owner
    return mission("check", actor={"kind":"agent","id":owner}, task_id="update", lease_id=task["lease"]["id"],
                   expected_revision=project["receipt"]["revision"], projection_sha256=project["projection_sha256"])

def protect(event, args):
    if event.startswith("socket.") or event == "os.system":
        raise PermissionError("Operação externa vedada")
    if event == "subprocess.Popen":
        from subprocess import list2cmdline
        line = list2cmdline(args[1]) if isinstance(args[1], list) else args[1]
        if line == list2cmdline([sys.executable,"-B","-X","utf8","C:/IALD/MEMORIA_IALD/mission_cli.py"]):
            return
        git_prefix=["git","-c","safe.directory="+REPO.as_posix(),"-c","core.quotepath=false","-C",str(REPO)]
        if not any(line.startswith(list2cmdline(git_prefix+[op])+" ") for op in ("cat-file","ls-tree","rev-parse","show")):
            raise PermissionError("Somente leituras locais de Git")
    if event == "open" and isinstance(args[0], (str, bytes)):
        name = Path(os.fsdecode(args[0])).name.lower()
        if name == ".env" or name.startswith((".env.","iald_psion_state")) or name == "iald_stack_v7.py":
            raise PermissionError("Entrada confidencial")

def sources(public, base, catalog):
    assert public["release"] == VERSION and re.fullmatch("[a-f0-9]{40}",public["remote_main"])
    commit = public["remote_main"]
    assert git(REPO,"rev-parse","--verify",commit+"^{commit}").decode().strip() == commit
    rows = {r["role"]:r for r in public["sources"]}
    assert set(rows) == ROLES.keys() and len(public["sources"]) == len(rows)
    for role,row in rows.items():
        rel = row["path"]
        assert Path(rel).name == ROLES[role] and rel == catalog_relative(catalog["published_evidence"][role]["url"])
        blob = git(REPO,"rev-parse",commit+":"+rel).decode().strip()
        assert blob == row["git_blob"]
        data = git(REPO,"cat-file","blob",blob)
        assert len(data) == row["bytes"] and digest(data) == row["sha256"] == hashfile(VAULT / ROLES[role])
    assert rows["program"]["sha256"] == base["fonte"]["sha256"] and rows["seal"]["sha256"] == base["selo"]["sha256"]
    cm = read(MANIFEST)
    assert cm["version"] == VERSION and cm["mismatches"] == 0
    files = {r["file"]:r["sha256"] for r in cm["artifacts"]}
    assert len(files) == len(cm["artifacts"])
    assert all(files[ROLES[k]] == r["sha256"] for k,r in rows.items())
    return dict(release=VERSION,commit=commit,source_sha256=rows["program"]["sha256"])

def verify_science(folder):
    seal = read(folder / ROLES["seal"])
    assert seal["um_version"] == VERSION and seal["fail_closed_selftest"] == "FAIL_CLOSED_SELFTEST_PASSED"
    for role in ("program","result","proof_manifest"):
        assert hashfile(folder / ROLES[role]) == seal["sha256"][ROLES[role]]
    guard = read(CHAIN / "GUARDA_PRIVADA_v419_pos.json")
    assert guard["candidato_sha256"] == seal["sha256"]["um.py"] and not guard["barrados"] and guard["termos_novos"] == 0
    proof = read(folder / ROLES["proof_manifest"])
    assert proof["formal_source_hash"] == seal["formal_source_hash"]
    core = read(folder / ROLES["result"])["core"]
    for key,r in seal["registros_v419"].items():
        assert r["all_verified"] and core[key]["all_verified"] and core[key]["verdict"] == r["verdict"]
    lib = seal["third_party_v417"]
    assert lib["library"] == "CLRS-Lean" and all(core["third_party_v417"][k]==v for k,v in lib.items())
    assert len(core["h0dn_bg1_v411"]["ressalvas_secao8"]) == 7
    return core,seal

def qualify(pkg, desc, core, seal):
    release = read(pkg / "release.json")
    units = read(pkg / "units.json")
    src = read(Path(desc["source_manifest"]))
    docs = {e["id"]:e for e in src["entries"]}
    h = core["h0dn_bg1_v411"]
    limits, = [u for u in units if u["document_id"]=="estado_atual_publico_integral" and
               "ressalvas_secao8" in u["text"] and all(s in u["text"] for s in h["ressalvas_secao8"])]
    assert len(h["o_que_o_teste_nao_decide"])==5 and all(s in limits["text"] for s in h["o_que_o_teste_nao_decide"])
    doc = docs[limits["document_id"]]
    ref = {k:limits[k] for k in ("document_id","line_start","line_end","sha256")}
    ref.update(unit_id=limits["id"],url=doc["url"],document_sha256=doc["public_sha256"],required_for="ANY_H0DN_USE")
    main = re.compile(r"(?<!\d)6[.,]11(?!\d)")
    stress = re.compile(r"(?<!\d)4[.,]38(?!\d)")
    for u in units:
        if main.search(u["text"]):
            assert stress.search(u["text"]),u["id"]
        if main.search(u["text"]) or "h0dn" in (u["text"]+u.get("label","")).lower():
            u["related_sources"]=[ref]
    anchor, = [u for u in units if u["document_id"]=="um_forma_canonica_integral" and u["text"].startswith("## A cadeia canônica (do Um à massa)")]
    panel, = [u for u in units if u["id"]=="readme_publico_integral_section_0"]
    assert all(t in panel["text"] for t in (seal["qg_closure_verdict"], VERSION, seal["sha256"]["um.py"]))
    assert panel["related_sources"] == [ref]
    labels = {u["label"]:u for u in units if u.get("label","").endswith("_v419")}
    assert labels.keys() == {k for k in core if k.endswith("_v419")}
    block = [panel["text"],seal["qg_closure_verdict_four_degrees"],limits["text"],doc["url"]]
    for key,u in sorted(labels.items()):
        assert json.loads(u["text"])=={"core":{key:core[key]}}
        block.append(key+" · fetch_tgl "+u["id"]+" 0")
        if key in seal["registros_v419"]:
            block.extend([core[key]["estatuto"],core[key]["verdict"],*core[key]["limites"]])
    block.append("Dependência de terceiros herdada da v417, conforme o selo desta versão.")
    block.append(json.dumps(seal["third_party_v417"], ensure_ascii=False))
    appendix=("\nQUALIFICADORES DO SELO v419\n"+"\n".join(block)+"\n").encode()
    alias="jev_control_v419.json"
    changes={"units.json":js(units),alias:(pkg/"jev.json").read_bytes()}
    for name in ("prefix.md","native_prefix.md"):
        changes[name]=(pkg/name).read_bytes()+appendix
        assert len(changes[name]) <= release["limits"]["fixed_prefix_bytes"]
    release["artifacts"].append({"path":alias})
    for row in release["artifacts"]:
        name=row["path"]
        if name in changes:
            data=changes[name]
            (pkg/name).write_bytes(data)
            row.update(bytes=len(data),sha256=digest(data))
        assert hashfile(pkg/name)==row["sha256"]
    release["jev_file"]=alias
    (pkg/"release.json").write_bytes(js(release))
    return {k:{f:u[f] for f in ("id","sha256")} for k,u in (("panel",panel),("anchor",anchor),("qualifiers",limits))}

def stage(dest, identity, core, seal, catalog):
    from iald_kernel import extract_sources
    import iald_jev_control
    from iald_science_snapshot import ScienceSnapshot
    immutable(dest/"SESSION_REFERENCE.json",REF.read_bytes())
    # Preserve the v418 public admission list. No private queue corpus traversal.
    admitted=[]
    for item in catalog["admitted_corpus_coverage"]:
        if item["status"]=="PUBLIC_PINNED":
            rel=item["path"]
            assert rel in {catalog_relative(r["url"]) for r in catalog["entries"]+[catalog["published_evidence"][role] for role in ROLES]}
            admitted.append(dict(name=item["source_name"],source=str(REPO/rel)))
    immutable(dest/"admitted.json",dump({"files":admitted}))
    desc=dict(identity=identity,commit=identity["commit"],vault=str(VAULT),custody_sha256=hashfile(MANIFEST),
              seal_sha256=hashfile(VAULT/ROLES["seal"]),installed_catalog=str(CATALOG),repository=str(REPO),
              admitted_catalog=str(dest/"admitted.json"))
    desc.update(prepare_sources(desc,dest/"source",extract_sources,iald_jev_control))
    immutable(dest/"candidate.json",dump(desc))
    pkg=dest/"package"
    if not pkg.exists():
        # Diretórios curtos conservam margem inclusive ao retomar uma preparação interrompida.
        draft=next(dest/("p"+str(i)) for i in range(10000) if not (dest/("p"+str(i))).exists())
        prepare(dest/"candidate.json",draft)
        roles=qualify(draft,desc,core,seal)
        immutable(dest/"R2_ROLES.json",dump(roles))
        draft.rename(pkg)
    snap=ScienceSnapshot.capture(pkg/"release.json")
    assert all(snap.identity[k]==v for k,v in identity.items()) and snap.routing_memory()[1]["release"]==VERSION
    actual={r["path"]:r["sha256"] for r in read(pkg/"release.json")["artifacts"]}
    proof=read(VAULT/ROLES["proof_manifest"])
    assert set(snap.catalog.records)==proof["formal_files_sha256"].keys()
    assert all(actual["kernel/"+n]==v for n,v in proof["formal_files_sha256"].items())
    docs=[roundtrip(snap,i,r["sha256"]) for i,r in snap._documents.items()]
    units=[u for u in snap._units if u.get("label","").endswith("_v419")]
    recovered=[]
    for u in units:
        key=u["label"]
        assert json.loads(u["text"])["core"][key] == core[key]
        assert u["id"] in snap.native_prefix and u["id"] in snap.prefix
        recovered.append(roundtrip(snap,u["id"],u["sha256"]))
    native={}
    for q in ["H0DN BG1 Cefeidas livres", "CLRS-Lean", "kh_n1_cobertura_v419", "pedras_v419 cota do leitor AFronteira"]:
        r=snap.pre_retrieve([{"role":"user","content":q}],max_bytes=20000)
        native[q]={"bytes":len(r["prompt"].encode()),"sources":r["receipt"]["source_ids"]}
        assert native[q]["sources"]
    # Bind R2 in staging only. No change to backend code or catalog.
    r2=read(OLD/"r2/PLAN.json")
    # Preserve the audited integration installed after the last catalog.
    baseline=read(MISSION/"BASELINE.json")
    prior=WORK/"iald_continuidade_20261219"
    assert hashfile(prior/"stage6.json")==read(prior/"INSTALLED.json")["plan_sha256"]==baseline["continuity_plan"]["sha256"]
    current,=[row for row in read(prior/"stage6.json") if row["key"]=="iald_motores.py"]
    assert current["after"]==hashfile(APP/"iald_motores.py")==baseline["motores"]["sha256"]
    for f in r2["files"]:
        assert hashfile(f["source"])==f["after"]
        if Path(f["source"]).name=="iald_motores.py":
            f["after"]=current["after"]
            f["source"]=str(APP/"iald_motores.py")
        assert hashfile(APP/Path(f["source"]).name)==f["after"]
    roles=read(dest/"R2_ROLES.json")
    for u in roles.values():
        roundtrip(snap,u["id"],u["sha256"])
    control=read(APP/"iald_r2_pins.json")
    assert control["science_identity"]==catalog["selected_science_identity"]==r2["identity"]
    immutable(dest/"r2/iald_r2_pins.json",dump(dict(control,science_identity=snap.check(),science_units=roles)))
    immutable(dest/"r2/BASELINE.json",dump(r2))
    # Same four local request fingerprints as v418; never pass --count.
    if not (pkg/"native").exists():
        target=pkg/("preflight_"+uuid4().hex[:10])
        tool=read(TOOLS/"config.json")["tools"]["count"]
        assert Path(tool["path"])==TOOLS/"count_bounded_public.py" and hashfile(tool["path"])==tool["sha256"]
        sys.argv=[tool["path"],"--release",str(pkg/"release.json"),"--output",str(target)]
        runpy.run_path(tool["path"],run_name="__main__")
        target.rename(pkg/"native")
    pre=read(pkg/"native/PREFLIGHT.json")
    assert pre["identity"]==snap.check() and pre["generation"] is False
    assert {(r["package"],r["phase"]) for r in pre["requests"]}=={(k,v) for k in ("haiku55","sonnet") for v in ("permanent","whole_request")}
    report=dict(status="CANDIDATO_INTEGRAL_OFFLINE",identity=snap.check(),directory=str(dest),
                public_receipt=hashfile(PUBLIC),custody_manifest=hashfile(MANIFEST),session=hashfile(REF),
                documents=docs,records=recovered,native_recovery=native,r2_roles=roles,formal_files=len(snap.catalog.records),
                remote_counts=0,activation=False,remaining=["Revisão independente do candidato e da admissão final.",
                "O backend R2 continua na v418; reconciliar o vínculo em entrega própria."])
    return report

def path_limits(dest,names):
    assert dest.parent.resolve()==CANDIDATES.resolve() and dest.resolve()==CANDIDATES.resolve()/"419"
    roots=("source/kernel","package/kernel","p9999/kernel")
    def size(path):
        return len(str(path).encode("utf-16-le"))//2
    result={}
    for root in roots:
        files=[dest/root/n for n in names]
        assert all(p.resolve().is_relative_to((dest/root).resolve()) for p in files)
        result[root]=dict(file=max(size(p) for p in files),directory=max(size(p.parent) for p in files))
        assert result[root]["file"]<=259 and result[root]["directory"]<=247, result[root]
    return result

def check_slot(dest,state,expected):
    if state.exists() and read(state)!=expected:
        raise ValueError("O vínculo anterior do builder diverge")
    if dest.exists():
        owner=dest/"STAGING_OWNER.json"
        if not state.is_file() or not owner.is_file() or read(owner)!=expected:
            raise ValueError("Slot ocupado por outro candidato, preservado")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("action",choices=("check","build"))
    action=parser.parse_args().action
    assert __debug__ and sys.dont_write_bytecode and ROOT==MISSION/"builder"
    assert synchronize()["ready"]
    os.environ["GIT_NO_LAZY_FETCH"]="1"
    os.environ["GIT_TERMINAL_PROMPT"]="0"
    sys.addaudithook(protect)
    base=read(MISSION/"BASELINE.json")
    config=read(TOOLS/"config.json")
    assert config["tools"]["prepare"]["sha256"]==hashfile(TOOLS/"prepare_release.py")
    catpin=hashfile(CATALOG)
    assert catpin==base["catalogo"]["sha256"]
    catalog=read(CATALOG)
    assert catalog["selected_science_identity"]["release"]=="v418"
    if action=="check":
        core,seal=verify_science(RUN)
        assert hashfile(RUN/ROLES["seal"])==base["selo"]["sha256"]
        from iald_kernel import extract_sources
        embedded=extract_sources((RUN/ROLES["program"]).read_text(encoding="utf-8-sig"))
        proof=read(RUN/ROLES["proof_manifest"])["formal_files_sha256"]
        checked=0
        for name,expected in proof.items():
            if name in embedded:
                assert digest(embedded[name].encode())==expected,name
                checked+=1
        print("CAMINHOS_UTF16",path_limits(CANDIDATES/"419",proof))
        print("FONTES_FORMAIS_EMBUTIDAS",checked,"DE",len(proof))
        print("FONTES_LOCAIS_VERIFICADAS",len(seal["registros_v419"]),len(core["h0dn_bg1_v411"]["ressalvas_secao8"]))
        print("PUBLICACAO",PUBLIC.is_file(),"COFRE",(MANIFEST.is_file() if PUBLIC.is_file() else "verificação após publicação"))
        return
    if not PUBLIC.is_file() or not MANIFEST.is_file():
        raise SystemExit("Aguardando PUBLICACAO_CONFERIDA.json e CUSTODY_MANIFEST.json; nenhum candidato criado.")
    identity=sources(read(PUBLIC),base,catalog)
    core,seal=verify_science(VAULT)
    dest=CANDIDATES/"419"
    lengths=path_limits(dest,read(VAULT/ROLES["proof_manifest"])["formal_files_sha256"])
    coordinator={"name":dest.name,"directory":str(dest),"identity":identity,"reference_sha256":hashfile(REF),
                 "publication_sha256":hashfile(PUBLIC),"custody_sha256":hashfile(MANIFEST),
                 "catalog_sha256":catpin,"paths_utf16":lengths}
    assert synchronize()["ready"]
    with (ROOT/"INTEGRAL.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        state=ROOT/"INTEGRAL_STAGING.json"
        check_slot(dest,state,coordinator)
        immutable(state,dump(coordinator))
        if not dest.exists():
            dest.mkdir(exist_ok=False)
            immutable(dest/"STAGING_OWNER.json",dump(coordinator))
        result=stage(dest,identity,core,seal,catalog)
        assert hashfile(CATALOG)==catpin
        immutable(ROOT/"INTEGRAL_DELIVERY.json",dump(result))
        print(result["status"],dest)
if __name__=="__main__":
    main()
