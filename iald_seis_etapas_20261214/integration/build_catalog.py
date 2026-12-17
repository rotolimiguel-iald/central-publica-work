"""Build immutable data, never import candidate files or um.py."""
from pathlib import Path
import sys,base64,re,json,hashlib,gzip,os
def sha(data):return hashlib.sha256(data).hexdigest()
def encoded(obj):return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def read(f):return json.loads(f.read_bytes())
def fresh(f,data):
    if f.exists():
        if f.read_bytes()!=data:raise ValueError('new generation required')
        return
    temp=f.with_suffix(f.suffix+'.tmp')
    with temp.open('xb') as out:out.write(data)
    assert temp.read_bytes()==data and data
    temp.rename(f)
def build(folder,pr):
    here=Path(__file__).resolve().parent
    base=Path(folder)
    meta=read(pr/'head.json')
    assert pr.name==meta['head'] and meta['url']=='https://github.com/rotolimiguel-iald/the_boundary/pull/1'
    release=read(base/'release.json')
    identity=release['identity']
    assert identity['release']=='v417'
    program=base/'documents/program.py'
    raw=program.read_bytes()
    assert sha(raw)==identity['source_sha256']
    verification=read(base/'kernel_verification.json')
    assert verification['source_sha256']==identity['source_sha256']
    pins={}
    counts={}
    def put(key,data,layer):
        assert key not in pins
        sha256=sha(data)
        text=data.decode('utf-8-sig')
        labels=[]
        if key.endswith('.lean'):
            # Lookup hints only. Source bytes below retain comments, notation,
            # multiline binders, exact namespaces, hypotheses and proofs.
            pat=re.compile(r'^[ \t]*(?:@\[[^\n]*?\]\s*)?(?:(?:private|protected|noncomputable|unsafe|partial)\s+)*(?:def|theorem|abbrev|lemma|class|structure|inductive|instance|opaque|axiom)\s+([^\s\[\{\(:]+)')
            for n,line in enumerate(text.splitlines(),1):
                m=pat.search(line)
                if m:labels.append([m[1],n])
        item=dict(layer=layer,sha256=sha256,bytes=len(data))
        if labels:item['hints']=labels
        if layer=='PR_CANDIDATE':item['base64']=base64.b64encode(data).decode()
        pins[key]=item
        counts[layer]=counts.get(layer,0)+1
    for name,proof in verification['files'].items():
        f=base/'kernel'/name
        assert f.resolve().is_relative_to((base/'kernel').resolve()) and f.is_file()
        data=f.read_bytes()
        assert sha(data)==proof['file_sha256'] and proof['status']=='SOURCE_MATCHES_PUBLISHED_FORMAL_REPORT'
        put('kernel/'+name,data,'THIRD_PARTY' if 'CLRSLean/' in name or name.startswith('CLRSLean.') else 'SEALED_RELEASE')
    for name in ['program.py','um_forma_canonica_integral.md','resultado_publicado_integral.json','um_selo_publicado_integral.json','um_artigo_publicado_integral.txt']:
        key='documents/'+name
        data=(base/key).read_bytes()
        entry,=[x for x in release['artifacts'] if x['path']==key]
        assert entry['sha256']==sha(data)
        put(key,data,'RELEASE_DOCUMENT')
    items=read(pr/'verified.json')
    for entry in items:
        key='pr/'+entry['path']
        blob=(pr.parent/'blobs'/(entry['git_blob']+'.data')).read_bytes()
        assert sha(blob)==entry['sha256']
        assert hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest()==entry['git_blob']
        put(key,blob,'PR_CANDIDATE')
        pins[key]['blob']=entry['git_blob']
    form=(base/'documents/um_forma_canonica_integral.md').read_text('utf8')
    pos=form.index('## P = nP')
    stop=form.index('\n## ',pos+9)
    text=form[pos:stop]
    kernel='kernel/TGLExt/'
    must=['PIgualNP','TraducaoTuring','ADescidaPinada','ADescidaPinadaEmMemoria','OAlgoritmoPenP','FinTM2VerificadorNoContrato']
    for name in must:assert kernel+name+'.lean' in pins
    for check in ('p_igual_np_nas_classes_do_dicionario','p_igual_np_no_modo_selecao','uma_leitura_decide_SAT'):
        assert any(check==n for k,v in pins.items() if k.startswith(kernel) for n,_ in v.get('hints',[]))
    out=dict(schema='iald-pins-1',release=base.name,identity=identity,manifest=sha((base/'release.json').read_bytes()),pr=meta,counts=counts,pins=pins,canonical_section=text)
    compressed=gzip.compress(encoded(out),compresslevel=5,mtime=0)
    location=here/'stage/.iald_runtime/pilot'
    location.mkdir(parents=True,exist_ok=True)
    file=location/('pins_'+meta['head'][:16]+'.json.gz')
    fresh(file,compressed)
    info=dict(file=file.name,sha256=sha(compressed),bytes=len(compressed),counts=counts,manifest=out['manifest'],program=sha(raw),pr=meta)
    fresh(here/('catalog_'+meta['head'][:16]+'.json'),encoded(info))
    print(info)
if __name__=='__main__':build(sys.argv[1],Path(sys.argv[2]))
