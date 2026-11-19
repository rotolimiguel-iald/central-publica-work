"""Data-only R2 construction; no activation, network count, or ACOM writes."""
import sys
sys.dont_write_bytecode = True
import json, hashlib, subprocess, re, os, difflib
from pathlib import Path
from urllib.parse import quote

ROOT = Path(r'C:\IALD\projetos_pyhton\IALD')
TOOLS = ROOT/'canonical_releases/v410_608b7108977e/continuous_update'
OLD = ROOT/'.iald_runtime/science_update/candidates/b8cb520dc3c783e1d206e941c67f09a7e4217f9273d16037951670fc13f1c5c6'
OUT = ROOT/'.iald_runtime/science_update/candidates/v411_reviewed_R2'
WORK = Path(__file__).resolve().parent
sys.path[:0] = [str(TOOLS), str(ROOT)]
from continuous_source_prepare import prepare_sources, git, dump, digest
from prepare_release import prepare, js
import iald_kernel, iald_jev_control

def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name+'.tmp')
    with tmp.open('xb') as f: f.write(raw)
    assert tmp.read_bytes() == raw
    os.replace(tmp, path)

def inventory(root):
    return {str(p.relative_to(root)):digest(p.read_bytes()) for p in root.rglob('*') if p.is_file()}

def main():
    assert not OUT.exists(), 'R2 exists: do not overwrite a frozen candidate'
    old_pins = inventory(OLD)
    baseline = digest((ROOT/'iald_nucleo_fixo.json').read_bytes())
    d = json.loads((OLD/'candidate.json').read_bytes())
    previous_commit = d['commit']
    commit = 'f770aab8e9be01b4968c63d32cf0099d550d5de4'
    repo = d['repository']
    git(repo, 'merge-base', '--is-ancestor', previous_commit, commit)
    assert git(repo, 'rev-list', '--count', previous_commit+'..'+commit).strip() == b'1'
    d['commit'] = commit
    d['identity']['commit'] = commit
    d.pop('source_manifest', None); d.pop('source_manifest_sha256', None)
    # Re-read EVERY admitted public source at the new commit using the installed builder.
    prepared = prepare_sources(d, OUT/'source', iald_kernel.extract_sources, iald_jev_control)
    source_path = Path(prepared['source_manifest'])
    s = json.loads(source_path.read_bytes())
    tracked = git(repo, 'ls-tree', '-r', '--name-only', commit).decode().splitlines()
    paths = [p for p in tracked if p == 'ESTADO_ATUAL.md']
    assert len(paths) == 1
    rel = paths[0]; raw = git(repo, 'show', commit+':'+rel)
    added = OUT/'source/sources/ESTADO_ATUAL.md'; put(added, raw)
    url = 'https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/'+commit+'/'+quote(rel, safe='/')
    doc_id = 'estado_atual_publico_integral'
    assert not any(e['id']==doc_id for e in s['entries'])
    s['entries'].append({'id':doc_id,'path':str(added),'url':url,'public_sha256':digest(raw),
        'role':'Estado público integral pinado; ressalvas H0DN e limites preservados verbatim'})
    s['source_artifacts'].append({'path':'sources/ESTADO_ATUAL.md','sha256':digest(raw),'bytes':len(raw)})
    s['admitted_corpus_coverage'].append({'source_name':rel,'status':'PUBLIC_PINNED','path':rel,'sha256':digest(raw)})
    put(WORK/'source_manifest_before_addendum.json', source_path.read_bytes())
    put(source_path, dump(s))
    d.update(source_manifest=str(source_path), source_manifest_sha256=digest(source_path.read_bytes()))
    put(OUT/'candidate.json', dump(d))
    prepare(OUT/'candidate.json', OUT/'package')
    package = OUT/'package'; release = json.loads((package/'release.json').read_bytes())
    units = json.loads((package/'units.json').read_bytes())
    matches = [u for u in units if u['document_id']==doc_id and u['text'].startswith('## The H0DN × BG1 test: the seven reservations')]
    assert len(matches)==1
    section = matches[0]; text = section['text']
    assert re.findall(r'(?m)^([1-7])\. ', text)==list('1234567')
    assert 'o_que_o_teste_nao_decide' in text
    ids = ['readme_publico_integral_section_0','readme_publico_integral_section_3','indice_publico_dos_conceitos_integral_section_0']
    related = {'document_id':doc_id,'unit_id':section['id'],'url':url,'sha256':section['sha256'],
        'document_sha256':digest(raw),'line_start':section['line_start'],'line_end':section['line_end'],
        'required_for':'ANY_H0DN_USE'}
    bound=[]
    for uid in ids:
        u=next(u for u in units if u['id']==uid)
        normalized=u['text'].replace(',', '.')
        assert '6.11' in normalized and '4.38' in normalized
        u['related_sources']=[related.copy()];bound.append(u)
    core=next(u for u in units if u.get('label')=='h0dn_bg1_v411')
    old_units=json.loads((OLD/'package/units.json').read_bytes())
    old_core=next(u for u in old_units if u['id']==core['id'])
    assert core==old_core, 'Core unit must remain EXACTLY original'
    guidance=('\nORIENTAÇÃO DO HOST — Para QUALQUER uso de H0DN, inclusive menção, busca, resposta ou síntese, '
        'aplicar integralmente a seção canônica residente abaixo e seus limites; apresentar primário e Cefeidas livres '
        'no mesmo item. O vínculo é obrigatório independentemente da unidade recuperada.\n'
        'Fonte pinada: '+url+'\nUnidade: '+section['id']+'\n')
    # Both quotations are verbatim source sections. No new scientific prose.
    appendix=(guidance+bound[0]['text']+'\n'+text).encode()
    for name in ('prefix.md','native_prefix.md'):
        before=(package/name).read_bytes(); after=before+appendix
        assert len(after)<=release['limits']['fixed_prefix_bytes']
        put(WORK/(name+'.before'), before);put(package/name, after)
    put(package/'units.json', js(units))
    alias='jev_control_v411.json';put(package/alias,(package/'jev.json').read_bytes())
    release['jev_file']=alias
    release['artifacts'].append({'path':alias,'sha256':digest((package/alias).read_bytes()),'bytes':(package/alias).stat().st_size})
    for r in release['artifacts']:
        payload=(package/r['path']).read_bytes();r.update(sha256=digest(payload),bytes=len(payload))
    put(package/'release.json',js(release))
    from iald_science_snapshot import ScienceSnapshot
    snap=ScienceSnapshot.capture(str(package/'release.json'))
    assert snap.identity['commit']==commit
    assert (package/'documents'/Path(added).name).exists() is False  # document uses stable catalog ID
    for r in release['artifacts']:
        payload=(package/r['path']).read_bytes();assert digest(payload)==r['sha256'] and len(payload)==r['bytes']
    old_release=json.loads((OLD/'package/release.json').read_bytes())
    unchanged=[]
    for r in old_release['artifacts']:
        if r['path'].startswith('kernel/') or r['path'] in ('mother.txt','operational_core.md','documents/program.py'):
            assert (package/r['path']).read_bytes()==(OLD/'package'/r['path']).read_bytes()
            unchanged.append(r['path'])
    # Prepare count requests only: omission of --count is deliberate and mandatory here.
    command=[sys.executable,'-B','-X','utf8',str(TOOLS/'count_bounded_public.py'),'--release',str(package/'release.json'),'--output',str(package/'native')]
    result=subprocess.run(command,capture_output=True,text=True,encoding='utf8')
    put(WORK/'count_offline_stdout.txt',result.stdout.encode());put(WORK/'count_offline_stderr.txt',result.stderr.encode())
    assert result.returncode==0, 'Offline count preparation failed; see receipts'
    from continuous_update_plan import build_plan
    cfg=json.loads((TOOLS/'config.json').read_bytes())
    try:
        build_plan(OUT,cfg)
        raise AssertionError('Unexpected certificates present')
    except FileNotFoundError as exc:
        assert 'manifest.json' in str(exc) and 'native' in str(exc)
        plan_status={'status':'READY_FOR_COUNTS','reason':'Native capacity certificates absent: no COUNT executed',
            'missing_certificate':str(exc.filename),'builder':str(TOOLS/'continuous_update_plan.py'),
            'future_jev_file':alias,'expected_jev_pointer':str(ROOT/'canonical_releases'/('v411_'+snap.manifest_sha256[:16])/alias)}
    put(WORK/'PLAN_STATUS.json',dump(plan_status))
    assert inventory(OLD)==old_pins
    assert digest((ROOT/'iald_nucleo_fixo.json').read_bytes())==baseline
    changes=[]
    for old_doc in old_release['documents']:
        new_doc=next(r for r in release['documents'] if r['id']==old_doc['id'])
        oldraw=(OLD/'package'/old_doc['path']).read_bytes();newraw=(package/new_doc['path']).read_bytes()
        if oldraw!=newraw:
            changes.append({'id':old_doc['id'],'old_sha256':digest(oldraw),'new_sha256':digest(newraw)})
    put(WORK/'PUBLICATION_DIFF.txt',git(repo,'diff',previous_commit,commit,'--stat'))
    put(WORK/'PREFIX_ADDITION.diff',''.join(difflib.unified_diff((WORK/'prefix.md.before').read_text(encoding='utf8').splitlines(True),(package/'prefix.md').read_text(encoding='utf8').splitlines(True),fromfile='prepared_prefix',tofile='R2_prefix')).encode())
    put(WORK/'PROVENANCE.json',dump({'previous_commit':previous_commit,'commit':commit,'estado_path_from_ls_tree':rel,
        'document_sha256':digest(raw),'related_sources':related,'bound_unit_ids':ids,'changed_public_documents':changes,
        'core_unit_exact_original':True,'preserved_artifacts':unchanged,
        'tools':{name:digest((TOOLS/name).read_bytes()) for name in ('prepare_release.py','continuous_source_prepare.py','continuous_update_plan.py','count_bounded_public.py')},
        'original_candidate_pins_unchanged':old_pins,'installed_catalog_baseline_sha256':baseline}))
    report={'status':'READY_FOR_COUNTS','candidate':str(OUT),'identity':dict(snap.identity),
        'manifest_sha256':snap.manifest_sha256,'source_manifest_sha256':d['source_manifest_sha256'],
        'documents':len(release['documents']),'units':len(units),'prefix_bytes':(package/'prefix.md').stat().st_size,
        'native_prefix_bytes':(package/'native_prefix.md').stat().st_size,'section_bytes':len(text.encode()),
        'seven_reservations_resident':True,'related_units':ids,'jev_alias':alias,'core_unit_sha256':core['sha256'],
        'original_candidate_unchanged':True,'runtime_catalog_unchanged':True,'counts_executed':0,'activation':False,
        'plan_status':plan_status,'review':'PENDING_INDEPENDENT_REVIEW'}
    put(WORK/'BUILD_R2_RESULT.json',dump(report));print(json.dumps(report,ensure_ascii=False))

if __name__=='__main__': main()
