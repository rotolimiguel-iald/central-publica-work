from pathlib import Path
import hashlib, json, difflib
app=Path("C:/IALD/projetos_pyhton/IALD")
root=Path(__file__).resolve().parent
stage=root/'stage'
stage.mkdir(exist_ok=True)
probe_name='iald_jev_probe_1_16_0.json'
probe=(root.parent/'JEV_PROBE.json').read_bytes()
data=json.loads(probe)
assert data['model']==data['requested']=='jev-1.16.0' and data['status']=='ready' and data['http_status']==200 and data['input_tokens']==336
pin=hashlib.sha256(probe).hexdigest()
(stage/probe_name).write_bytes(probe)
manifest={probe_name:dict(source='JEV_PROBE.json',stage=pin)}
diff=[]
for name in ('iald_jev_control','iald_auto_router','iald_wallet_runtime','iald_web_server'):
    path=app/(name+'.py')
    raw=path.read_bytes()
    before=raw.decode('utf8')
    nl='\r\n' if '\r\n' in before else '\n'
    s=before.replace('\r\n','\n')
    def change(old,new):
        global s
        assert s.count(old)==1,old
        s=s.replace(old,new)
    if name=='iald_jev_control':
        change('MODEL = "jev-1.13.0"', '''MODEL = "jev-1.16.0"


def input_rate(instant):
    """USD per million input tokens, frozen at request admission. Output is free."""
    from datetime import datetime, timezone
    if instant.utcoffset() is None:
        raise ValueError("Missing routing timezone")
    return 0.021 if instant < datetime(2027, 1, 1, tzinfo=timezone.utc) else 0.042


def input_cost(tokens, rate):
    if type(tokens) is not int or tokens < 0 or rate not in (0.021, 0.042):
        raise ValueError("Invalid routing charge")
    return (tokens * (21 if rate == 0.021 else 42)) / 1_000_000_000


''')
    elif name=='iald_auto_router':
        i=s.index('    # Legacy repair')
        j=s.index('def available():',i)
        s=s[:i]+'''    return False


def _probe_time():
    # Installed by the integrator after a real synthetic probe. No remote I/O.
    raw=(Path(ROOT)/'iald_jev_probe_1_16_0.json').read_bytes()
    if hashlib.sha256(raw).hexdigest()!='PROBE_PIN':
        raise ValueError('JEV probe hash mismatch')
    probe=json.loads(raw)
    digest=probe['response_sha256']
    stamp=datetime.fromisoformat(probe['timestamp'])
    if (probe['model']!=jev_control.MODEL or probe['status']!='ready'
            or type(probe['http_status']) is not int or probe['http_status']!=200
            or type(probe['input_tokens']) is not int or probe['input_tokens']<=0
            or type(digest) is not str or len(digest)!=64
            or any(c not in '0123456789abcdef' for c in digest)
            or stamp.utcoffset()!=timezone.utc.utcoffset(None)
            or stamp>datetime.now(timezone.utc)):
        raise ValueError('Invalid JEV activation evidence')
    return stamp


def _available(rows):
    try:
        if backend().availability().get('status')!='ready':return False
        baseline=_probe_time()
        for row in rows():
            # A newer verified probe supersedes older connectivity history.
            if datetime.fromisoformat(row['utc']) < baseline:continue
            if row.get('status')=='started':continue
            if row.get('requested_model')!=jev_control.MODEL:return False
            if _verified_local_routing_refusal(row):continue
            return row.get('status')=='selected' and row.get('model')==jev_control.MODEL
        return True
    except Exception:return False

'''+s[j:]
        change('PROBE_PIN',pin)
        s=s.replace("'jev-1.13.0'","jev_control.MODEL")
        change("    record={'id':rid,'utc':datetime.now(timezone.utc).isoformat(),'status':'started',","""    admitted=datetime.now(timezone.utc)
    rate=jev_control.input_rate(admitted)
    cap=jev_control.input_cost(wire_size(body),rate)
    record={'id':rid,'utc':admitted.isoformat(),'status':'started',
            'requested_model':jev_control.MODEL,'input_usd_per_million':rate,'reservation_usd':cap,""")
        change('routing_begin(wire_size(body)*0.042/1000000)','routing_begin(cap)')
        change("if isinstance(data,dict):billing_usage=data.get('usage')","if isinstance(data,dict) and data.get('model')==jev_control.MODEL:billing_usage=data.get('usage')")
        change("usage['input_tokens']*0.042/1000000","jev_control.input_cost(usage['input_tokens'],rate)")
        change("        wallet_runtime.routing_end(wallet_event,billing_usage)", """        count=billing_usage.get('input_tokens') if type(billing_usage) is dict else None
        if type(count) is int and count>=0:
            record['billed_input_tokens']=count
            record['estimated_cost_usd']=jev_control.input_cost(count,rate)
            record['cost_basis']='reported_input_tokens'
        else:
            record['estimated_cost_usd']=cap
            record['cost_basis']='reserved_bound_unverified_usage'
        wallet_runtime.routing_end(wallet_event,billing_usage)""")
        change('routing_end(wallet_event,billing_usage)','routing_end(wallet_event,billing_usage,rate=rate)')
    elif name=='iald_wallet_runtime':
        change('import uuid','import uuid\nimport iald_jev_control as jev_control')
        change("'jev-1.13.0'","jev_control.MODEL")
        change('def routing_end(event, usage=None):','def routing_end(event, usage=None, *, rate):')
        change('count * 0.042 / 1_000_000','jev_control.input_cost(count, rate)')
    else:
        change("'jev-1.13.0'","app_router.jev_control.MODEL")
    assert 'jev-1.13.0' not in s
    # Preserve original line endings, including mixed files, on unchanged lines.
    old=before.splitlines(True)
    new=s.splitlines(True)
    output=[]
    for op,a,b,c,d in difflib.SequenceMatcher(None,[x.replace('\r\n','\n') for x in old],new).get_opcodes():
        output.extend(old[a:b] if op=='equal' else [x.replace('\n',nl) for x in new[c:d]])
    blob=''.join(output).encode()
    compile(blob,path.name,'exec')
    (stage/path.name).write_bytes(blob)
    diff.extend(difflib.unified_diff([x.replace('\r\n','\n') for x in old],new,'a/'+path.name,'b/'+path.name))
    manifest[path.name]=dict(original=hashlib.sha256(raw).hexdigest(),stage=hashlib.sha256(blob).hexdigest())
(root/'changes.diff').write_bytes(''.join(diff).encode())
(root/'manifest.json').write_bytes(json.dumps(manifest,indent=2).encode())
print(list(manifest))
