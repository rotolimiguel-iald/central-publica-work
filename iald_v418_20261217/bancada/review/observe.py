from pathlib import Path
import http.client,json,hashlib,datetime,sys,os
R=Path(__file__).resolve().parent
now=datetime.datetime.now().astimezone()
conn=http.client.HTTPConnection("127.0.0.1",18777,timeout=8)
summary=dict(momento=now.isoformat(),metodo="GET",rota="/api/contratos",endereco="127.0.0.1:18777")
try:
    conn.request("GET","/api/contratos",headers={"Connection":"close"})
    response=conn.getresponse()
    raw=response.read(2000001)
    if len(raw)>2000000:raise ValueError("size")
    data=json.loads(raw)
    summary.update(http=response.status,sha256=hashlib.sha256(raw).hexdigest(),
        campos={k:data[k] for k in ('ok','science_ready','code','canonical_version','deployment_id','canonical_manifest_sha256',
                      'um_py_sha256','seal_sha256','gate_effect') if k in data and isinstance(data[k],(str,bool,type(None)))})
finally:
    conn.close()
p=R/("GET_CONTRATOS_"+now.strftime("%Y%m%d_%H%M%S")+".json")
raw=json.dumps(summary,indent=2,ensure_ascii=False).encode()
t=p.with_suffix('.tmp')
with t.open('xb') as f:f.write(raw)
if t.read_bytes()!=raw or p.exists():raise ValueError("capture")
t.rename(p)
print(p.name,summary)
