import os,json,sys,tempfile,hashlib
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from flask import Flask
d=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(d/'stage'),str(d.parent/'integration'),str(Path('C:/IALD/projetos_pyhton/IALD'))]
import iald_pilot as p
import liveproof
def check(ok):
    app=Flask(__name__)
    p.register(app,lookup=lambda u:None,guard=None)
    app.extensions['iald_pilot_wire']=True
    if not ok:del app.view_functions['iald_pilot_status']
    with tempfile.TemporaryDirectory(dir=d/'tests') as path:
        root=Path(path)
        p.ROOT=root
        (root/'.iald_runtime/pilot').mkdir(parents=True)
        names=['iald_auto_router','iald_pilot_wire','iald_task_verification','iald_science_snapshot']
        files=['iald_pilot.py','iald_web_server.py','.iald_runtime/pilot/owner.json']+[k+'.py' for k in names]
        pins=[]
        for k in files:
            raw=b'fixture'
            (root/k).write_bytes(raw)
            pins.append({'key':k,'after':hashlib.sha256(raw).hexdigest()})
        with patch.dict(sys.modules,{k:SimpleNamespace(__file__=str(root/(k+'.py'))) for k in names}),patch.object(p,'__file__',str(root/'iald_pilot.py')):
            p.startup(app)
        receipt={'new_web_pid':os.getpid()}
        try:liveproof.check_root(root,receipt,{'rows':pins})
        except RuntimeError:assert not ok
        else:assert ok and 'registration' in receipt
check(True);check(False)
print(json.dumps({'live_proof':'REGISTERED_ONLY','absent_rejected':True}))
