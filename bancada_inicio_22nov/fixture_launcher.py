"""Exercise unmodified staged function bodies; only fixture resource bindings differ."""
import importlib.util,json,os,sys,time,urllib.request,hashlib
from pathlib import Path
W=Path(__file__).resolve().parent
def load():
    s=importlib.util.spec_from_file_location('candidate',W/'staged/iniciar_persistente.py');h=importlib.util.module_from_spec(s);s.loader.exec_module(h)
    original_server=str(h.SERVER)
    h.ROOT=W/'fixture';h.STATE=h.ROOT/'estado';h.SERVER=W/'fixture_server_40496718.py'
    h.MANIFEST=h.ROOT/'fixture_contracts.json';h.PENDING=h.STATE/'sat_instalacao_pendente.json'
    h.INSPECT=h.INSPECT.replace('18777','48777').replace(original_server,str(h.SERVER)).replace(r'um_bancada\.py',r'fixture_server_40496718\.py')
    assert original_server not in h.INSPECT and '18777' not in h.INSPECT and r'um_bancada\.py' not in h.INSPECT
    def api(route,*,post=False):
        assert route=='contratos' and not post,'Forbidden fixture health request'
        op=urllib.request.build_opener(urllib.request.ProxyHandler({}),h.NoRedirect())
        with op.open('http://127.0.0.1:48777/api/contratos',timeout=10) as response:
            assert response.status==200;return json.load(response)
    h.api=api
    return h
def save(path,data):
    raw=json.dumps(data,indent=2).encode();t=path.with_suffix('.tmp');t.write_bytes(raw);assert t.read_bytes()==raw;t.rename(path)
if __name__=='__main__':
    h=load();mode='cold' if not (W/'COLD_RUN.json').exists() else 'idempotence'
    path=W/(mode.upper()+'_RUN.json')
    if path.exists(): raise RuntimeError('Do not duplicate a completed test')
    r={'kind':mode,'runner_pid':os.getpid(),'started':time.time(),'exe':sys.executable,'startup_sha256':hashlib.sha256((W/'staged/iniciar_persistente.py').read_bytes()).hexdigest()}
    try:
        r['before']=h.process()
        assert r['before']['state']==('absent' if mode=='cold' else 'listening')
        h.ensure()
        r['after']=h.process();r['contract']=h.api('contratos')
        assert r['after']['state']=='listening'
        if mode=='idempotence':assert h.same_process(r['before'],r['after'])
        r['result']='PASS';r['finished']=time.time();save(path,r)
    except Exception as e:
        r.update(result='FAIL',error=repr(e),step=getattr(e,'bancada_step',None),finished=time.time());save(path,r);sys.exit(1)
