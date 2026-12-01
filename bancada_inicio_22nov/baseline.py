from pathlib import Path
import importlib.util, json, sys
import activity
from activity import m,W
TARGET=Path(r'C:\IALD\Bancada_Um\ferramentas\iniciar_persistente.py')
s=importlib.util.spec_from_file_location('startup_existing',TARGET);h=importlib.util.module_from_spec(s);s.loader.exec_module(h)
def snapshot():
    contract=h.api('contratos')
    data=json.loads(h.MANIFEST.read_bytes())
    return {'process':h.process(),'contract':{k:contract.get(k) for k in ['ok','canonical_version','deployment_id','canonical_manifest_sha256','um_py_sha256','seal_sha256']},'startup':m.evidence(TARGET),'manifest':m.evidence(h.MANIFEST),'server':m.evidence(h.SERVER),'helper_in_manifest':any(x.get('path','').replace('\\','/').endswith('iniciar_persistente.py') for x in data['code'])}
if __name__=='__main__':
    result=snapshot();m.write_new(W/(sys.argv[1]+'.json'),result)
    print(json.dumps(result,ensure_ascii=False))
