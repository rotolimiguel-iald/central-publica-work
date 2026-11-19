"""Refresh the established Tower views with immediate byte backups."""
from pathlib import Path
from datetime import datetime
import contextlib,hashlib,importlib.util,io,json
import mission as m
installed=json.loads((m.W/'INSTALLED_VERIFICATION.json').read_bytes())['identity']
q=m.W.parent/'scientific_memory_sync_20261113_v411'
assert json.loads((q/'FINAL_CHECK.json').read_bytes())['active']['release']==installed['release']=='v411'
root=Path(r'C:\IALD\TORRE_IALD')
spec=importlib.util.spec_from_file_location('current_tower',root/'torre.py')
tower=importlib.util.module_from_spec(spec);spec.loader.exec_module(tower)
writer=tower.escreve;backups=[]
def guarded(path,data,*args,**kwargs):
    path=Path(path).resolve()
    assert path.is_relative_to(Path(r'C:\IALD').resolve()),'Tower destination outside authorized house'
    if path.is_file():
        old=path.read_bytes();bak=path.with_name(path.name+'.bak_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
        with bak.open('xb') as f:f.write(old)
        assert bak.read_bytes()==old
        backups.append({'path':str(path),'backup':m.evidence(bak)})
    return writer(path,data,backup=False)
tower.escreve=guarded
with contextlib.redirect_stdout(io.StringIO()):code=tower.cmd_gerar()
contract=root/'TORRE_v411.json';d=json.loads(contract.read_bytes());jev=d['jev']['contrato']
measured=json.loads((root/'MEDIDA_ULTIMA.json').read_bytes())
assert jev['release']=='v411' and jev['source_sha256']==installed['source_sha256']
result={'tower_status':code,'jev_current':True,'release':'v411','contract':m.evidence(contract),'summary':measured['resumo'],'backups':backups,'outstanding':[(r['superficie'],r['item'],r['estado']) for r in measured['itens'] if r['estado'] in ('PENDENTE_OPERADOR','FALHA','DEFASADO')]}
m.write_new(m.W/'TORRE_RESULT.json',result)
print(json.dumps({k:v for k,v in result.items() if k!='backups'},ensure_ascii=False))
