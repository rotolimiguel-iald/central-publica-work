"""Build only in the assigned candidate. The installed tools pin public blobs and extract Lean by AST."""
import json
import os
import re
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parent
APP = Path(r'C:\IALD\projetos_pyhton\IALD')
TOOLS = APP / 'canonical_releases/v410_608b7108977e/continuous_update'
sys.path[:0] = [str(TOOLS), str(APP)]
from continuous_source_prepare import digest, dump, git, immutable, prepare_sources
from prepare_release import js, prepare
import iald_kernel
import iald_jev_control

def read(path):
    return json.loads(Path(path).read_bytes())

def evidence(path):
    return {'path': str(path), 'sha256': digest(Path(path).read_bytes())}

cfg = read(TOOLS / 'config.json')
catalog = Path(cfg['installed_catalog'])
custody = WORK.parents[1] / 'custodia_v415_26nov'
request_file = custody / 'app/PEDIDO_APP_v415.json'
request = read(request_file)
ordered_commit = request['commit_espelho']
commit = (WORK/'PUBLIC_REMOTE.txt').read_text().split()[0]
assert re.fullmatch('[a-f0-9]{40}', commit)
candidates = Path(cfg['state_root']) / 'candidates'
out = candidates / ('v415_R4_' + commit[:8])
package = out / 'package'
vault = Path(cfg['vault_root']) / 'um_unificado_v415'

def build():
    assert not out.exists()
    assert request['versao'] == 'v415' and request['enviado'] and request['rc'] == 0
    for item in ('texto', 'ordem'):
        assert evidence(Path(request[item]))['sha256'] == request[item + '_sha256']
    baseline = evidence(catalog)
    selected = read(catalog)['selected_science_identity']
    assert selected['release'] == 'v413'
    for label in ('prepare', 'count'):
        tool = cfg['tools'][label]
        assert evidence(Path(tool['path']))['sha256'] == tool['sha256']
    original, = [p for p in candidates.glob('*/candidate.json') if read(p)['identity']['release']=='v415']
    desc = read(original)
    assert Path(desc['vault']).resolve() == vault.resolve()
    assert Path(desc['repository']).resolve() == Path(cfg['repository']).resolve()
    assert Path(desc['installed_catalog']).resolve() == catalog.resolve()
    assert evidence(Path(desc['source_manifest']))['sha256'] == desc['source_manifest_sha256']
    seal = read(vault / 'um_absoluto_selo.json')
    manifest = read(vault / 'CUSTODY_MANIFEST.json')
    assert seal['fail_closed_selftest'] == 'FAIL_CLOSED_SELFTEST_PASSED'
    assert manifest['mismatches'] == 0 and manifest['version'] == seal['um_version'] == 'v415'
    assert request['pin'] == seal['sha256']['um.py'] == desc['identity']['source_sha256'] == evidence(vault/'um.py')['sha256']
    head = (WORK/'PUBLIC_REMOTE.txt').read_text().split()[0]
    repo = desc['repository']
    git(repo, 'merge-base', '--is-ancestor', ordered_commit, desc['commit'])
    git(repo, 'merge-base', '--is-ancestor', desc['commit'], commit)
    from continuous_source_prepare import catalog_relative
    blobs = {}
    for key in ('program','seal','result','proof_manifest'):
        rel = catalog_relative(read(catalog)['published_evidence'][key]['url'])
        ordered = git(repo, 'rev-parse', ordered_commit + ':' + rel).strip().decode('ascii')
        final = git(repo, 'rev-parse', commit + ':' + rel).strip().decode('ascii')
        assert ordered == final, key
        blobs[key] = {'path':rel, 'git_blob':final}
    git(repo, 'merge-base', '--is-ancestor', commit, head)
    old = desc['commit']
    desc['commit'] = desc['identity']['commit'] = commit
    out.mkdir(exist_ok=False)
    desc.update(prepare_sources(desc, out/'source', iald_kernel.extract_sources, iald_jev_control))
    immutable(out/'candidate.json', dump(desc))
    prepare(out/'candidate.json', package)
    assert baseline == evidence(catalog)
    immutable(WORK/'SOURCE_VERIFICATION.json', dump({'pedido':evidence(request_file), 'original_order':evidence(Path(request['ordem'])), 'pedido_text':evidence(Path(request['texto'])), 'worker_descriptor':evidence(original),'worker_commit':old,'requested_commit':ordered_commit,'candidate_commit':commit,'science_blobs_equal':blobs,'public_remote':head,'baseline':baseline,'custody':evidence(vault/'CUSTODY_MANIFEST.json'),'seal':evidence(vault/'um_absoluto_selo.json'),'custody_artifacts_checked':len(manifest['artifacts']),'descriptor':evidence(out/'candidate.json'),'installed_tools':[evidence(Path(cfg['tools'][k]['path'])) for k in ('prepare','count')]}))
    print('PACKAGE_PREPARED',out,flush=True)

if __name__ == '__main__':
    build()
