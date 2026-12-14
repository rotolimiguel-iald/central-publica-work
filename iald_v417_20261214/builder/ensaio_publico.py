"""Ensaio de bytes públicos. Os únicos produtos são arquivos da fixture f/."""
import ast
import copy
import json
import os
import re
import runpy
import sys
from pathlib import Path
from urllib.parse import quote

import build_integral as b
from continuous_source_prepare import catalog_relative, digest, dump, git, immutable
from prepare_release import prepare
from iald_kernel import extract_sources
import iald_jev_control

FIX=b.ROOT/"f"
COMMIT=b.read(b.PUBLIC)["remote_main"]

# Mesma transformação documental do preparador contínuo. A fixture começa
# nos blobs publicados, sem entradas, declarações ou recibos de custódia.
def public_inputs(candidate,output,seal):
    out=output.resolve()
    repo=b.REPO
    commit=COMMIT
    jev_module=iald_jev_control
    m=copy.deepcopy(json.loads(Path(candidate['installed_catalog']).read_bytes()))
    tracked=set(git(repo,'ls-tree','-r','--name-only',commit).decode().splitlines())
    admitted=Path(candidate['admitted_catalog']) if 'admitted_catalog' in candidate else Path(r'C:\IALD\Central de Patentes\Chatgpt\IALD_ORQUESTRACAO_20260923\project_fisica\MANIFESTO_LOCAL.json')
    corpus=json.loads(admitted.read_bytes())['files'];coverage=[]
    known={catalog_relative(row['url']) for row in m['entries']}
    for item in corpus:
        source_path=Path(item['source'])
        if source_path.suffix.lower()=='.pdf': continue
        basename=source_path.name
        matches=[p for p in tracked if Path(p).name==basename]
        if len(matches)>1:
            admitted_matches=[p for p in matches if p in known]
            if len(admitted_matches)==1: matches=admitted_matches
        if source_path.is_relative_to(repo):
            exact=source_path.relative_to(repo).as_posix();matches=[p for p in matches if p==exact]
        if len(matches)!=1:
            coverage.append({'source_name':item['name'],'status':'NOT_PUBLIC_NOT_ADMITTED' if not matches else 'AMBIGUOUS_NOT_ADMITTED'})
            continue
        rel=matches[0];raw=git(repo,'show',commit+':'+rel)
        # DA_IRMA and any local-only document never become remote context merely
        # because they were admitted by the independent scientific queue.
        coverage.append({'source_name':item['name'],'status':'PUBLIC_PINNED','path':rel,'sha256':digest(raw)})
        if rel not in known and basename!='um.py':
            m['entries'].append({'id':'canonical_'+digest(rel.encode())[:20],'path':'pending',
                                  'role':'Fonte científica integral pública admitida; estatutos originais preservados',
                                  'url':'https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/'+commit+'/'+quote(rel,safe='/'),
                                  'public_sha256':digest(raw)})
            known.add(rel)
    m['admitted_corpus_coverage']=coverage
    rows=m['entries']+[m['published_evidence'][k] for k in ('program','seal','result','proof_manifest')]
    artifacts=[]
    for row in rows:
        rel=catalog_relative(row['url'])
        if rel not in tracked: raise ValueError('Catalog path absent in pinned commit')
        raw=git(repo,'show',commit+':'+rel)
        # Stable content catalog ID avoids Windows MAX_PATH from public titles.
        target=out/'sources'/(digest(rel.encode())[:20]+Path(rel).suffix)
        if not target.resolve().is_relative_to(out): raise ValueError('Source traversal')
        immutable(target,raw)
        row['path']=str(target);row['public_sha256']=digest(raw)
        row['url']='https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/'+commit+'/'+quote(rel,safe='/')
        artifacts.append({'path':target.relative_to(out).as_posix(),'sha256':digest(raw),'bytes':len(raw)})
    evidence=m['published_evidence']
    for name in ('program','result','proof_manifest'):
        p=Path(evidence[name]['path'])
        source_name=Path(catalog_relative(evidence[name]['url'])).name
        if digest(p.read_bytes())!=seal['sha256'][source_name]: raise ValueError('Seal artifact mismatch')
    proof=json.loads(Path(evidence['proof_manifest']['path']).read_bytes())
    if proof['formal_source_hash']!=seal['formal_source_hash']: raise ValueError('Formal source mismatch')
    program=Path(evidence['program']['path']).read_text(encoding='utf-8-sig')
    embedded=extract_sources(program)
    for name,pin in proof['formal_files_sha256'].items():
        matches=[p for p in tracked if p.endswith('/'+name)]
        if name in embedded: raw=embedded[name].encode()
        elif len(matches)==1: raw=git(repo,'show',commit+':'+matches[0])
        else: raise ValueError('Formal artifact missing or ambiguous')
        if digest(raw)!=pin: raise ValueError('Formal source bytes mismatch')
        target=out/'kernel'/name
        if not target.resolve().is_relative_to(out/'kernel'): raise ValueError('Kernel traversal')
        immutable(target,raw)
        artifacts.append({'path':target.relative_to(out).as_posix(),'sha256':pin,'bytes':len(raw)})
    kernel_records=[{'path':Path(r['path']).relative_to('kernel').as_posix(),'sha256':r['sha256'],'bytes':r['bytes']}
                    for r in artifacts if Path(r['path']).parts[0]=='kernel']
    kernel_manifest={'format':1,'source_program':'um.py','source_sha256':candidate['identity']['source_sha256'],
                     'created_at':seal['timestamp'],'method':'AST extraction only; no execution',
                     'lean_toolchain':embedded['lean-toolchain'].strip(),'verification':'SOURCE_BYTES_VERIFIED__COMPILATION_NOT_RUN',
                     'files':kernel_records}
    immutable(out/'kernel/kernel_manifest.json',dump(kernel_manifest))
    verification={'source_sha256':candidate['identity']['source_sha256'],'scope':'PUBLISHED_COMPILATION_REPORT_HASH_MATCHED__NOT_RERUN',
                  'compiler':'Lean 4','created_at':seal['timestamp'],
                  'dependencies':{'allowed_axioms':['propext','Classical.choice','Quot.sound'],
                                  'published_manifest_sha256':digest(Path(evidence['proof_manifest']['path']).read_bytes()),
                                  'reported_terms':len(proof['axiom_report'])},
                  'files':{r['path']:{'file_sha256':r['sha256'],'status':'SOURCE_MATCHES_PUBLISHED_FORMAL_REPORT'}
                           for r in kernel_records if r['path'].endswith('.lean')}}
    immutable(out/'kernel_verification.json',dump(verification))
    for rel in ('kernel/kernel_manifest.json','kernel_verification.json'):
        raw=(out/rel).read_bytes();artifacts.append({'path':rel,'sha256':digest(raw),'bytes':len(raw)})
    m['kernel_bundle']=str(out/'kernel');m['kernel_verification']=str(out/'kernel_verification.json')
    # Preserve trusted instruction/core bytes as inputs. Builder generates bounded
    # core/JEV/index and pins their final bytes in its separate package manifest.
    for name in ('mother_instruction','operational_core'):
        row=m[name];raw=Path(row['path']).read_bytes()
        if digest(raw)!=row['sha256']: raise ValueError('Installed trusted core changed')
        target=out/'trusted_inputs'/(name+'.txt');immutable(target,raw);row['path']=str(target)
        artifacts.append({'path':target.relative_to(out).as_posix(),'sha256':digest(raw),'bytes':len(raw)})
    for row in evidence.get('hypothesis_sources',[]):
        name=row['catalog_path'];matches=[p for p in tracked if p.endswith('/'+name)]
        if len(matches)!=1: raise ValueError('Hypothesis path ambiguous')
        row['url']='https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/'+commit+'/'+quote(matches[0],safe='/')
    control_raw=Path(m['jev_control']['path']).read_bytes()
    if digest(control_raw)!=m['jev_control']['sha256']: raise ValueError('JEV baseline changed')
    control=json.loads(control_raw)
    result_raw=Path(evidence['result']['path']).read_bytes();result=json.loads(result_raw)
    release=candidate['identity']['release'];source=candidate['identity']['source_sha256']
    control.update(release=release,source_sha256=source,result_sha256=digest(result_raw),
                   proof_manifest_sha256=digest(Path(evidence['proof_manifest']['path']).read_bytes()),
                   core_record=result['core']['iald_executive_runtime'])
    nodes=[n for n in ast.parse(program).body if isinstance(n,ast.FunctionDef) and n.name=='prove_iald_executive_runtime']
    if len(nodes)!=1: raise ValueError('JEV source function missing or ambiguous')
    control['source']['lines']=[nodes[0].lineno,nodes[0].end_lineno]
    for row in control['anchors']:
        path=out/'kernel'/row['file']
        if not path.resolve().is_relative_to(out/'kernel'): raise ValueError('JEV anchor traversal')
        raw=path.read_bytes();row['sha256']=digest(raw)
        if not all(symbol in raw.decode('utf8') for symbol in row['symbols']): raise ValueError('JEV anchor missing')
    if 'core_packet' in control:
        canonical=next(r for r in m['entries'] if r['id']=='um_forma_canonica_integral')
        packet=Path(canonical['path']).read_text(encoding='utf-8-sig')[:8000].encode()
        name='core_packet_'+release+'_bound.txt';target=out/name;immutable(target,packet)
        control['core_packet'].update(arquivo=name,sha256=digest(packet),um_version=release)
        artifacts.append({'path':name,'sha256':digest(packet),'bytes':len(packet)})
    jev_module.validate_contract(control)
    raw=jev_module.canonical_bytes(control);target=out/('jev_control_'+release+'.json');immutable(target,raw)
    m['jev_control'].update(path=str(target),sha256=digest(raw),release=release,source_sha256=source)
    artifacts.append({'path':target.name,'sha256':digest(raw),'bytes':len(raw)})
    m.pop('active_cluster',None) # Full result/kernel remain available; no legacy prompt expansion.
    m['source_identity']=candidate['identity'];m['source_commit']=commit
    m['source_artifacts']=artifacts
    target=out/'source_manifest.json';immutable(target,dump(m))
    return {'source_manifest':str(target),'source_manifest_sha256':digest(target.read_bytes())}



def exercise(report):
    assert b.synchronize()["ready"]
    os.environ["GIT_NO_LAZY_FETCH"]="1"
    sys.addaudithook(b.protect)
    identity=dict(release="v417",commit=COMMIT,source_sha256=b.read(b.MISSION/"BASELINE.json")["fonte"]["sha256"])
    local=b.read(b.CATALOG)
    public=b.read(b.PUBLIC)
    assert public["release"]==identity["release"] and re.fullmatch("[0-9a-f]{40}",COMMIT)
    assert {r["role"] for r in public["sources"]}==set(b.ROLES) and len(public["sources"])==4
    inputs={}
    for row in public["sources"]:
        rel=catalog_relative(local["published_evidence"][row["role"]]["url"])
        assert rel==row["path"] and git(b.REPO,"rev-parse",COMMIT+":"+rel).decode().strip()==row["git_blob"]
        raw=git(b.REPO,"cat-file","blob",row["git_blob"])
        assert digest(raw)==row["sha256"] and len(raw)==row["bytes"]
        inputs[row["role"]]=row["sha256"]
        if row["role"]=="seal":
            seal=json.loads(raw)
        if row["role"]=="result":
            core=json.loads(raw)["core"]
    assert identity["source_sha256"]==inputs["program"] and seal["um_version"]=="v417"
    assert all(seal["sha256"][name]==inputs[role] for role,name in b.ROLES.items() if role!="seal")
    allowed={catalog_relative(r["url"]) for r in local["entries"]+[local["published_evidence"][role] for role in b.ROLES]}
    admitted=[]
    for item in local["admitted_corpus_coverage"]:
        if item["status"]=="PUBLIC_PINNED":
            assert item["path"] in allowed
            admitted.append(dict(name=item["source_name"],source=str(b.REPO/item["path"])))
    immutable(FIX/"admitted.json",dump(dict(files=admitted)))
    desc=dict(identity=identity,commit=COMMIT,installed_catalog=str(b.CATALOG),repository=str(b.REPO),
              admitted_catalog=str(FIX/"admitted.json"),scope="ENSAIO_PUBLICO_SEM_CUSTODIA")
    report.update(stage="public_sources",identity=identity,inputs=inputs)
    desc.update(public_inputs(desc,FIX/"source",seal))
    immutable(FIX/"fixture.json",dump(desc))
    report["stage"]="prepare_release"
    pkg=FIX/"package"
    if not pkg.exists():
        prepare(FIX/"fixture.json",pkg)
    report["stage"]="qualify"
    rel=b.read(pkg/"release.json")
    report["budget"]=rel["limits"]["fixed_prefix_bytes"]
    if not (FIX/"roles.json").exists():
        report["before"]={name:(pkg/name).stat().st_size for name in ("prefix.md","native_prefix.md")}
        roles=b.qualify(pkg,desc,core,seal)
        immutable(FIX/"roles.json",dump(roles))
    report["prefixes"]={name:dict(bytes=(pkg/name).stat().st_size,sha256=b.hashfile(pkg/name))
                        for name in ("prefix.md","native_prefix.md")}
    report["stage"]="capture"
    from iald_science_snapshot import ScienceSnapshot
    snap=ScienceSnapshot.capture(pkg/"release.json")
    assert all(snap.identity[k]==v for k,v in identity.items())
    proof_paths=b.read(b.RUN/b.ROLES["proof_manifest"])["formal_files_sha256"]
    assert proof_paths.keys()==snap.catalog.records.keys()
    for name,value in proof_paths.items():
        assert b.hashfile(pkg/"kernel"/name)==value
    report["paths_target_utf16"]=b.path_limits(b.CANDIDATES/"417",proof_paths)
    report["formal_files"]=len(proof_paths)
    report["units"]=len(snap._units)
    report["docs"]=len(snap._documents)
    report["roles"]=b.read(FIX/"roles.json")
    report["stage"]="preparation_of_four_requests"
    tool=b.read(b.TOOLS/"config.json")["tools"]["count"]
    assert Path(tool["path"])==b.TOOLS/"count_bounded_public.py" and b.hashfile(tool["path"])==tool["sha256"]
    output=FIX/"requests"
    if not output.exists():
        output_tmp=FIX/("requests_"+b.uuid4().hex[:8])
        sys.argv=[tool["path"],"--release",str(pkg/"release.json"),"--output",str(output_tmp)]
        runpy.run_path(tool["path"],run_name="__main__")
        output_tmp.rename(output)
    requests=b.read(output/"PREFLIGHT.json")
    assert requests["generation"] is False and requests["identity"]==snap.check()
    assert len(requests["requests"])==len({r["request_sha256"] for r in requests["requests"]})==4
    assert {(r["package"],r["phase"]) for r in requests["requests"]}=={(k,v) for k in ("sonnet","haiku55") for v in ("permanent","whole_request")}
    for r in requests["requests"]:
        assert r["prefix_sha256"]==b.hashfile(pkg/"prefix.md")==b.hashfile(output/r["package"]/"prefix.md")
    report.update(requests=requests["requests"],request_preflight_sha256=b.hashfile(output/"PREFLIGHT.json"))
    report["stage"]="native"
    report["native"]={}
    for q in ["H0DN BG1 Cefeidas livres","CLRS-Lean","clausula_integral_v417"]:
        got=snap.pre_retrieve([dict(role="user",content=q)],max_bytes=20000)
        report["native"][q]=dict(bytes=len(got["prompt"].encode()),sources=got["receipt"]["source_ids"])
    report.update(status="ENSAIO_PUBLICO_CONCLUIDO",stage="done",fixture_manifest=b.hashfile(pkg/"release.json"))

if __name__=="__main__":
    assert __debug__ and sys.dont_write_bytecode
    assert FIX.resolve()==b.ROOT/"f"
    report=dict(scope="Fixture local de publicação, sem custódia; sem aceite, sem promoção ou contagem remota.",
                builder=b.hashfile(b.ROOT/"build_integral.py"),prepare_release=b.hashfile(b.TOOLS/"prepare_release.py"),
                public_source_adapter=b.hashfile(Path(__file__)),publication=b.hashfile(b.PUBLIC),remote_counts=0)
    try:
        exercise(report)
    except Exception as err:
        import traceback
        tb=traceback.extract_tb(err.__traceback__)
        report.update(status="ENSAIO_RECUSADO",error_type=type(err).__name__,
                      error=str(err)[:700],location=[dict(file=Path(f.filename).name,line=f.lineno) for f in tb[-4:]])
        receipt=FIX/("ENSAIO_RECUSADO_"+b.uuid4().hex[:8]+".json")
        immutable(receipt,dump(report))
        print(receipt,report["location"],report["error"],flush=True)
        raise SystemExit(1)
    immutable(FIX/"ENSAIO_PUBLICO.json",dump(report))
    print(report["status"],report["prefixes"],len(report["requests"]),flush=True)
