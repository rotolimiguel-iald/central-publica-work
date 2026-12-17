"""Offline exact-mode comparison on exactly the synthetic JSON bytes sent to the JS test."""
from pathlib import Path
import hashlib,subprocess,json,base64,sys,zlib,statistics,time,importlib.util
HERE=Path(__file__).resolve().parent
SOURCE=Path('C:/IALD/Central de Patentes/patents/BR102025026951-1_ACOM/dispositivo')
def sha(data):return hashlib.sha256(data).hexdigest()
def run():
    pins={}
    for name in ['acom_codec','acom_auto']:
        p=SOURCE/(name+'.py')
        pins[name]=sha(p.read_bytes())
        spec=importlib.util.spec_from_file_location(name,p)
        module=importlib.util.module_from_spec(spec)
        sys.modules[name]=module
        spec.loader.exec_module(module)
        assert sha(p.read_bytes())==pins[name]
    src=(HERE/'codec.mjs').read_text('utf8')
    assert src.count(' const cost=[]')==1
    src=src[:src.index(' const cost=[]')]+" console.log(Buffer.from(raw).toString('base64'))\n}"
    stream=subprocess.check_output(['node','--input-type=module','-e',src],cwd=HERE).splitlines()
    bench=json.loads((HERE/'MEDICOES.json').read_bytes())['wire']['rows']
    assert len(stream)==len(bench)==3
    out=[]
    for record,b64 in zip(bench,stream):
        raw=base64.b64decode(b64,validate=True)
        assert len(raw)==record['bytes']
        wall=[]
        for i in range(4):
            tick=time.perf_counter()
            blob,report=module.compress_auto(raw,name='input.json',fidelity='exata')
            back=module.decompress_auto(blob)[0]
            wall.append((time.perf_counter()-tick)*1000)
            assert report.lossless and back==raw and sha(back)==sha(raw)
        z=zlib.compress(raw,6)
        assert zlib.decompress(z)==raw
        obj=json.loads(raw)
        acct=obj["account"]
        binding={"kind":"request","request_id":obj["request_id"],"conversation":obj["iald_conv"]}
        def wrap(codec,b):
            env=dict(protocol="iald-byte-envelope/1",codec=codec,scope=acct,binding=binding,raw_bytes=len(raw),sha256=sha(raw),data=base64.b64encode(b).decode())
            return json.dumps(dict(account=acct,request_id=obj["request_id"],iald_conv=obj["iald_conv"],iald_transport=env),separators=(",",":")).encode()
        full=wrap("acom-exata-base64",blob)
        dt=json.loads(full)["iald_transport"]
        recovered=module.decompress_auto(base64.b64decode(dt["data"],validate=True))[0]
        assert raw==recovered and sha(recovered)==dt["sha256"] and dt["binding"]==binding and dt["scope"]==acct
        # Envelope sizes for deflate count actual JS byte lengths in MEDICOES.json.
        out.append(dict(acom_full_bytes=len(full),best=min(record["wire"],len(full)),delta=record["wire"]-len(full),name=record['name'],sha256=sha(raw),raw=len(raw),current_wire=record['wire'],acom_bytes=len(blob),backend=report.backend,zlib_bytes=len(z),acom_base64_no_envelope=len(base64.b64encode(blob)),exact=True,roundtrip_ms_median=round(statistics.median(wall[1:]),2)))
    return dict(scope='JSON sintético idêntico. Envelope ACOM experimental com mesmo formato, Base64, escopo, digest e identificador de codec próprio. Sem compatibilidade atual no servidor. Zlib medido sem protocolo. Uma rodada de aquecimento e três medidas por exemplo. Sem rede, GPU ou API.',pins=pins,rows=out)
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False))
