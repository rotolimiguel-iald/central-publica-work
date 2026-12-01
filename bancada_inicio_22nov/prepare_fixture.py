import json
from activity import m,W
root=W/'fixture';(root/'estado').mkdir(parents=True,exist_ok=True)
server=W/'fixture_server_40496718.py'
seal=b'SYNTHETIC FIXTURE ONLY; NO SCIENTIFIC CLAIM'
import hashlib
manifest={'fixture_only':True,'deployment_id':'isolated-startup-40496718','canonical':{'version':'fixture-v413','script':{'sha256':m.sha(server)},'seal':{'sha256':hashlib.sha256(seal).hexdigest()}}}
m.write_new(root/'fixture_contracts.json',manifest)
print(json.dumps({'fixture':str(root),'port':48777,'manifest':m.evidence(root/'fixture_contracts.json')}))
