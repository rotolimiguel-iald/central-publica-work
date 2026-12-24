"""Verify pinned inputs, import once under observation, seal only local review outputs."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import offline_guard as watch
from derive import *
import importlib, datetime
def main():
    assert not watch.events
    meta=j(D/'DERIVACAO.json')
    results=j(D/'TESTES.json')
    net=j(D/'REDE_CAMINHOS.json')
    baseline=root()
    assert checked(results['derivation'])==D/'DERIVACAO.json'
    assert checked(results['network'])==D/'REDE_CAMINHOS.json'
    assert checked(net['guard'])==D/'offline_guard.py'
    assert checked(net['runner'])==checked(results['runner'])==D/'test_reader.py'
    assert checked(results['candidate'])==checked(net['candidate'])==checked(meta['candidate'])==D/READER
    assert all(checked(x) for x in meta['sources'])
    src,r1,r2=rebuild(j(R/'DERIVACAO.json'))
    assert r2.encode()==(D/READER).read_bytes()
    for path,orig,label in [(checked(meta['diff']),src,'R3_7'),(checked(meta['delta']),r1,'R3_8_v419_r1')]:
        assert path.read_bytes()==diff(orig,r2,label)
    def definitions(text):
        return [ast.dump(n) for n in ast.parse(text).body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))]
    defs=definitions(r1)
    assert defs and defs==definitions(r2)
    assert r1==r2.replace(STATIC,LEGACY).replace('import re\nimport subprocess\n','import re\nimport socket\nimport subprocess\n',1)
    assert results['checks']==j(R/'TESTES.json')['checks'] and len(set(results['checks']))==59
    assert len(set(net['path_and_static_checks']))==results['extra_count']==21
    assert len(net['blocked_synthetic_controls'])==5
    assert net['attempts']==net['import_attempts']==[]
    assert [x['status'] for x in net['cli']]==9*[2]+[0]
    assert [x['reads'] for x in net['cli']]==9*[0]+[73]
    assert all(x['allowed_files_only'] and not x['attempts'] for x in net['cli'])
    assert results['reader_cli']==j(R/'TESTES.json')['reader_cli']
    assert results['reader_cli']['index']==sha(D/'LOCK.json')
    assert not (D/'__pycache__').exists()
    assert 'sincronizar_bancada' not in sys.modules
    watch.phase='standard_import'
    module=importlib.import_module('sincronizar_bancada')
    assert Path(module.__file__)==D/READER and not watch.events and module._LOCK419==sha(D/'LOCK.json')
    assert not (D/'__pycache__').exists()
    n=fixture(copy=False)
    assert n==baseline['fixture_count']==72
    assert not watch.events
    out=dict(status='CANDIDATE_R2_FOR_C1_REVIEW_ONLY',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        candidate=pin(D/READER),r1_delivery=pin(R/'ENTREGA.json'),r1_negative=meta['negative_r1'],r1_sha256_and_inventory_verified=True,
        source=meta['source'],diff=meta['diff'],delta=meta['delta'],reproduced=True,unchanged_top_level_definitions=len(defs),
        lock=pin(D/'LOCK.json'),fixture_count=n,independent_copies=True,collection=False,reader_regressions=59,additional_checks=21,
        tripwire_controls=5,guarded_cli=10,standard_import_attempts=watch.events,observed_network_attempts=0,
        limits='CPython and instrumented socket entry points only. No OS network capture. No historical preseal or official release.',
        receipt=results['reader_cli'],official_rehearsal=False,preseal_v419=None,production=False,independent_review=False,
        authorization=False,files=[pin(x) for x in sorted(D.iterdir()) if x.is_file() and x.name!='ENTREGA.json'])
    save(D/'ENTREGA.json',out)
    assert j(D/'ENTREGA.json')==out
    for entry in out['files']:checked(entry)
    print(out['status'],len(defs),pin(D/'ENTREGA.json'),out['candidate'],len(out['files']))
if __name__=='__main__':main()
