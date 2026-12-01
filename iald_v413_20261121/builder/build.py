"""Build the v413 data candidate with the installed R4 tools."""
import json
import os
from pathlib import Path
import re
import sys

WORK = Path(__file__).resolve().parent
APP = Path(r'C:\IALD\projetos_pyhton\IALD')
TOOLS = APP/'canonical_releases/v410_608b7108977e/continuous_update'
sys.path[:0] = [str(TOOLS), str(APP)]
from continuous_source_prepare import digest, dump, git, immutable, prepare_sources
from prepare_release import js, prepare
import iald_kernel
import iald_jev_control

def read(path):
    return json.loads(path.read_bytes())

def evidence(path):
    return {'path':str(path),'sha256':digest(path.read_bytes())}

def replace(path, raw):
    tmp = path.with_suffix(path.suffix+'.building')
    immutable(tmp, raw)
    os.replace(tmp, path)

cfg = read(TOOLS/'config.json')
candidates = Path(cfg['state_root'])/'candidates'
remote_head = (WORK/'PUBLIC_REMOTE.txt').read_text().split()[0]
pedido = WORK.parents[1]/'custodia_v413_preparo_20nov/app/PEDIDO_APP_v413.md'
request_text = pedido.read_text(encoding='utf8')
remote, = re.findall(r'commit `([0-9a-f]{40})`',request_text)
source_pin, = re.findall(r'sha256 `([0-9a-f]{64})` \(lido do selo',request_text)
out = candidates/('v413_R4_'+remote[:8])
package = out/'package'

def sources():
    assert not out.exists()
    assert read(Path(cfg['installed_catalog']))['selected_science_identity']['release']=='v412'
    for label in ('prepare','count'):
        row = cfg['tools'][label]
        assert evidence(Path(row['path']))['sha256']==row['sha256']
    descs = [p for p in candidates.glob('*/candidate.json') if read(p)['identity']['release']=='v413']
    original, = descs
    desc = read(original)
    git(desc['repository'],'merge-base','--is-ancestor',desc['commit'],remote)
    old_commit = desc['commit']
    assert desc['identity']['source_sha256']==source_pin
    git(desc['repository'],'merge-base','--is-ancestor',remote,remote_head)
    conf=read(pedido.parent.parent/'CONFERENCIA_FINAL_v413.json')
    assert conf['ok']==conf['total'] and conf['pin']==source_pin and conf['versao']=='v413'
    desc.update(commit=remote)
    desc['identity']['commit'] = remote
    desc.update(prepare_sources(desc,out/'source',iald_kernel.extract_sources,iald_jev_control))
    immutable(out/'candidate.json',dump(desc))
    prepare(out/'candidate.json',package)
    immutable(WORK/'SOURCE_VERIFICATION.json',dump({'custody_commit':old_commit,'public_remote':remote_head,'requested_commit':remote,'pedido':evidence(pedido),'original_candidate':evidence(original),'descriptor':evidence(out/'candidate.json'),'vault':desc['vault'],'custody':evidence(Path(desc['vault'])/'CUSTODY_MANIFEST.json'),'baseline':evidence(Path(cfg['installed_catalog']))}))

def qualify():
    release_file = package/'release.json'
    release = read(release_file)
    units = read(package/'units.json')
    state = 'estado_atual_publico_integral'
    section, = [u for u in units if u['document_id']==state and 'ressalvas_secao8' in u['text'][:900] and u['text'].startswith('## ')]
    t = section['text']
    assert re.findall(r'(?m)^([1-7])\. ',t)==list('1234567')
    assert len(re.findall(r'(?m)^- ',t.split('**O que o teste não decide')[1]))==5
    entry, = [r for r in read(out/'source/source_manifest.json')['entries'] if r['id']==state]
    rel = {'document_id':state,'unit_id':section['id'],'url':entry['url'],'sha256':section['sha256'],'document_sha256':entry['public_sha256'],'line_start':section['line_start'],'line_end':section['line_end'],'required_for':'ANY_H0DN_USE'}
    pair_units = []
    for u in units:
        norm = u['text'].replace(',','.')
        if re.search(r'(?<!\d)6\.11(?!\d)',norm):
            assert re.search(r'(?<!\d)4\.38(?!\d)',norm), u['id']
            u['related_sources']=[rel.copy()]
            pair_units.append(u['id'])
    required = ['readme_publico_integral_section_0','readme_publico_integral_section_3','indice_publico_dos_conceitos_integral_section_0']
    assert set(required)<=set(pair_units)
    panel = next(u['text'] for u in units if u['id']==required[0])
    assert all(x in panel.lower() for x in ('13/11/2026','descoberta autoevidente em dados públicos, carente de creditação acadêmica','a self-evident discovery in public data, lacking academic accreditation'))
    displays = [doc for doc in release['documents'] if doc['id'] in (state,'indice_publico_dos_conceitos_integral','readme_publico_integral')]
    for doc in displays:
        txt=(package/doc['path']).read_text(encoding='utf8')
        for line in txt.splitlines():
            if re.search(r'(?<!\d)6[.,]11(?!\d)',line):
                assert re.search(r'(?<!\d)4[.,]38(?!\d)',line), (doc['id'],line[:80])
        for stale in ('decisive open factor','What nature decides is not proved','What is NOT proved'):
            assert stale.casefold() not in txt.casefold(), (doc['id'],stale)
    appendix=('\nORIENTAÇÃO DO HOST — Para QUALQUER uso de H0DN, inclusive menção, busca, resposta ou síntese, aplicar integralmente a seção canônica residente abaixo e seus limites; apresentar primário e Cefeidas livres no mesmo item. O vínculo é obrigatório independentemente da unidade recuperada.\nFonte pinada: '+entry['url']+'\nUnidade: '+section['id']+'\n'+panel+'\n'+t).encode()
    for name in ('prefix.md','native_prefix.md'):
        path=package/name
        raw=path.read_bytes()+appendix
        assert len(raw)<=release['limits']['fixed_prefix_bytes']
        replace(path,raw)
    replace(package/'units.json',js(units))
    alias='jev_control_v413.json'
    immutable(package/alias,(package/'jev.json').read_bytes())
    release['jev_file']=alias
    release['artifacts'].append({'path':alias})
    for row in release['artifacts']:
        raw=(package/row['path']).read_bytes()
        if row['path'] not in ('prefix.md','native_prefix.md','units.json',alias):
            assert row['sha256']==digest(raw) and row['bytes']==len(raw)
        row.update(sha256=digest(raw),bytes=len(raw))
    replace(release_file,js(release))
    immutable(WORK/'QUALIFIERS.json',dump({'historical_assert':'ESTADO_ATUAL absent from source catalog before addition','current_assert':'Existing full pinned document; seven numbered reservations and five limitations; exact same-line pair on three public displays; original dated author terms','title':t.splitlines()[0],'title_sha256':digest(t.splitlines()[0].encode()),'section':rel,'bound_units':pair_units,'panel':required[0],'references':[evidence(p) for p in [WORK.parents[1]/'iald_v411_20261113/LICOES_v411.md',*Path('C:/IALD/TUNEL_CLAUDE_APP').glob('ORDEM_015*.md'),WORK.parents[1]/'iald_v411_20261113/review/PARECER_INDEPENDENTE_R2_FINAL.json',WORK.parents[1]/'iald_v412_20261119/review/PARECER_FINAL_PACKAGE_R4.json']]}))

if __name__=='__main__':
    sources()
    qualify()
