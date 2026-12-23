import json, hashlib, re
from pathlib import Path
base=Path(__file__).parent
def read_verified(f):
    b=(base/f['name']).read_bytes()
    assert hashlib.sha256(b).hexdigest()==f['sha256']
    return b.decode('utf8')
files=json.loads((base/'PR.json').read_text(encoding='utf8'))['files']
first,second=map(read_verified,files)
imp='import TGLExt.OFechoComoProjecao'
assert second.startswith(imp+'\n')
data=first+'\n'+second[len(imp):]+'\n'
for item,doc in zip(files,[first,second]):
    for decl in re.findall(r'^theorem (\w+)',doc,re.M):
        data+='#print axioms TGLExt.'+Path(item['name']).stem+'.'+decl+'\n'
out=base/'ReadPR.lean'
if out.is_file():
    assert out.read_bytes()==data.encode()
else:
    temp=out.with_suffix('.lean.tmp')
    with temp.open('xb') as f:
        f.write(data.encode())
    assert temp.read_bytes()==data.encode()
    temp.rename(out)
print(len(data),data.count('#print axioms'))
