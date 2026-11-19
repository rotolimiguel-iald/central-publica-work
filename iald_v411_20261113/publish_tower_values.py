"""Complete only the established Tower handoff directory; never open the other house."""
import contextlib,importlib.util,io,json
from pathlib import Path
from datetime import datetime
import mission as m
root=Path(r'C:\IALD\TORRE_IALD')
dest=Path.home()/'.claude/projects/c--IALD-Central-de-Patentes/memory/fila/para_casas/ESCRITORIO'
spec=importlib.util.spec_from_file_location('tower_handoff',root/'torre.py');t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
writer=t.escreve;backups=[]
def scoped(path,data,*args,**kw):
    path=Path(path).resolve();assert path.parent==dest.resolve()
    if path.exists():
        raw=path.read_bytes();bak=path.with_name(path.name+'.bak_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
        with bak.open('xb') as f:f.write(raw)
        assert bak.read_bytes()==raw;backups.append(m.evidence(bak))
    return writer(path,data,backup=False)
t.escreve=scoped
with contextlib.redirect_stdout(io.StringIO()):result=t.publicar_para_casas('v411')
assert result and (dest/'TORRE_v411.json').read_bytes()==(root/'TORRE_v411.json').read_bytes()
out={'status':'PASS','operation':'Existing public Tower values handoff only','destination':str(dest),'contract':m.evidence(dest/'TORRE_v411.json'),'manifest':m.evidence(dest/'MANIFESTO.json'),'backups':backups,'erratum':'The first generator wrapper confined writes to C:/IALD and did not publish the optional handoff outside that root. This operation completes only that exact existing directory; no office corpus read or write.'}
m.write_new(m.W/'TORRE_HANDOFF.json',out)
print(json.dumps({'status':'PASS','backups':len(backups)}))
