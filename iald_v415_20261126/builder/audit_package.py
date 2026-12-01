"""Verify the app's source addresses, public commit, immutable receipts and seven new records locally."""
from build import WORK, out, package, cfg, vault, read, digest, dump, evidence, immutable, git, commit, catalog
from continuous_source_prepare import catalog_relative
from iald_science_snapshot import ScienceSnapshot
from pathlib import Path
import json

def inventory(root, entries):
    files = {}
    for row in entries:
        path=(root/row['path']).resolve(strict=True)
        assert path.is_relative_to(root) and path.stat().st_size==row['bytes']
        assert evidence(path)['sha256']==row['sha256']
        files[path]=row['sha256']
    return files

snap=ScienceSnapshot.capture(package/'release.json')
source=read(out/'source/source_manifest.json')
release=read(package/'release.json')
src_files=inventory(out/'source', source['source_artifacts'])
pkg_files=inventory(package, release['artifacts'])
docs={r['id']:r for r in release['documents']}
repo=cfg['repository']
public={}
def check_blob(row, path, pin):
    assert '/'+commit+'/' in row['url']
    rel=catalog_relative(row['url'])
    if rel not in public:
        public[rel]=digest(git(repo,'cat-file','blob',commit+':'+rel))
    assert public[rel]==row[pin]==evidence(path)['sha256']

for row in source['entries']:
    doc=docs[row['id']]
    assert doc['url']==row['url']
    check_blob(row,package/doc['path'],'public_sha256')
for key in ('program','seal','result','proof_manifest'):
    row=source['published_evidence'][key]
    check_blob(row,Path(row['path']),'public_sha256')
for row in source['published_evidence'].get('hypothesis_sources', []):
    path=package/'kernel'/row['catalog_path']
    check_blob({**row,'sha256':evidence(path)['sha256']}, path,'sha256')
proof=read(source['published_evidence']['proof_manifest']['path'])
for name,pin in proof['formal_files_sha256'].items():
    assert pkg_files[(package/'kernel'/name).resolve()]==pin
seal=read(vault/'um_absoluto_selo.json')
cm=read(vault/'CUSTODY_MANIFEST.json')
assert seal['qg_closure_verdict']==cm['gate'] and seal['qg_closure_verdict_four_degrees']==cm['gate_quatro_degraus']
assert proof['formal_source_hash']==seal['formal_source_hash']==cm['formal_source_hash']
new=read(WORK/'NOVIDADES.json')
records={}
for key,row in new['records'].items():
    uid=row['unit_id']
    results=snap.execute_tool('search_tgl',{'query':key,'limit':8})['results']
    page=snap.execute_tool('fetch_tgl',{'id':uid,'offset':0,'max_chars':50000})
    pieces=[page['text']]
    while page['next_offset'] is not None:
        page=snap.execute_tool('fetch_tgl',{'id':uid,'offset':page['next_offset'],'max_chars':50000})
        pieces.append(page['text'])
    text=''.join(pieces)
    assert digest(text.encode())==row['sha256']==page['sha256'] and len(text)==row['chars']
    assert uid in snap.prefix and uid in snap.native_prefix if row['kind']=='record' else True
    records[key]={'unit_id':uid,'sha256':page['sha256'],'pages':len(pieces),'bytes':len(text.encode()),'search_rank':next((i for i,r in enumerate(results,1) if r['fetch_id']==uid),None),'kind':row['kind']}
assert sum(r['kind']=='record' for r in records.values())==7
assert 'final_proof_v415' in records and records['final_proof_v415']['search_rank'] is not None
prefix=snap.prefix.encode()
native=package/'native'
for name in ('haiku55','sonnet'):
    assert (native/name/'prefix.md').read_bytes()==prefix
rp=read(WORK.parent/'CANDIDATE_REFERENCE.json')
assert Path(rp['directory']).resolve()==out.resolve() and rp['commit']==commit
for key in ('session_reference','candidate_session_reference','manifest','original_order'):
    assert rp[key]==evidence(rp[key]['path'])
assert (out/'SESSION_REFERENCE.json').read_bytes()==(WORK.parent/'SESSION_REFERENCE.json').read_bytes()
assert read(WORK/'SOURCE_VERIFICATION.json')['baseline']==evidence(catalog)
routing=snap.routing_memory()[1]
receipt={'status':'LOCAL_VERIFICATION_PASSED','identity':snap.check(),'source_artifact_paths':len(src_files),'package_artifacts':len(pkg_files),'public_git_blobs':public,'formal_source_files':len(proof['formal_files_sha256']),'axiom_report_terms':len(proof['axiom_report']),'routing_packet':routing,'new_retrievable_units':records,'alias_pin':evidence(out/'SESSION_REFERENCE.json'),'candidate_reference':evidence(WORK.parent/'CANDIDATE_REFERENCE.json'),'gate':seal['qg_closure_verdict'],'four_degrees':seal['qg_closure_verdict_four_degrees'],'scope':'Conferência local dos blobs e teste das ferramentas search_tgl/fetch_tgl. O relatório formal foi conferido por hash; a compilação pertence à rodada selada.'}
immutable(WORK/'ALCANCE_VERIFICADO.json',dump(receipt))
print(receipt['status'],len(public),len(records),flush=True)
