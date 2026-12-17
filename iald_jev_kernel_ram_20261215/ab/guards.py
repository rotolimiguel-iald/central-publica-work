"""Synthetic miniature catalog with authentic public contract and verified anchors."""
from pathlib import Path
import json,sys,threading,tempfile,weakref,gc,operator,inspect
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch
from dataclasses import FrozenInstanceError
sys.path.insert(0,str(Path(__file__).resolve().parent))
from retained import L,G,A,read as load,report,verify,versions,k,s,Snapshot,digest,stamp,pin
from iald_jev_control import validate_contract
def data(o):return json.dumps(o,ensure_ascii=False).encode()
assert sys.argv[1]=="B"
def fresh(p,b):
    assert p.resolve().is_relative_to(root)
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('xb') as f:f.write(b)
def deny(tag,fn,expected):
    try:fn()
    except ValueError as err:
        assert expected in str(err),(tag,type(err).__name__)
        labels.append(tag)
    else:raise AssertionError(tag)
labels=[]
pin=versions
source=load(A/'iald_nucleo_fixo.json')['science_snapshot']
manifest=Path(source['path'])
assert digest(manifest.read_bytes())==source['sha256']
cfg=load(manifest)
base=manifest.parent
jev_name=cfg['jev_file']
jev_data=s.checked(next(x for x in cfg['artifacts'] if x['path']==jev_name),base)
contract=json.loads(jev_data)
validate_contract(contract)
assert contract['release']==pin['identity']['release']
with tempfile.TemporaryDirectory(dir=L) as td:
    root=Path(td)
    assert root.resolve().parent==L
    kernel=root/'kernel'
    sources={'TGL.lean':b'alpha identity lemma\n','TGLExt.lean':b'omega identity\n',
             'lean-toolchain':b'fixture','lakefile.toml':b'fixture'}
    for anchor in contract['anchors']:
        path=anchor['file']
        assert k._valid_path(path)
        text=(base/cfg['kernel_root']/path).read_bytes()
        assert digest(text)==anchor['sha256']
        sources[path]=text
    def record(n,v):return {'path':n,'bytes':len(v),'sha256':digest(v)}
    for name,raw in sources.items():fresh(kernel/name,raw)
    manifest_data={'format':1,'files':[record(n,v) for n,v in sources.items()],
                   'lean_toolchain':'fixture','source_sha256':contract['source_sha256']}
    fresh(kernel/'kernel_manifest.json',data(manifest_data))
    verification={'files':{'TGL.lean':{'file_sha256':digest(sources['TGL.lean'])}},'scope':'synthetic',
                  'source_sha256':contract['source_sha256'],'compiler':'fixture','created_at':'fixture','dependencies':[]}
    fresh(root/'report',data(verification))
    files={'prefix':b'fixture','units':b'[]','jev':jev_data}
    for name,raw in files.items():fresh(root/name,raw)
    settings={'schema':s.SCHEMA,'identity':{'release':contract['release'],'source_sha256':contract['source_sha256']},
              'artifacts':[record(n,v) for n,v in files.items()],'kernel_root':'kernel','kernel_verification':'report',
              'documents':[],'prefix_file':'prefix','units_file':'units','jev_file':'jev'}
    manifest_path=root/'science'
    fresh(manifest_path,requested_manifest:=data(settings))
    link={"science_snapshot":{"path":str(manifest_path),"sha256":digest(requested_manifest)}}
    pointer=root/'active'
    expected=data(link)
    fresh(pointer,expected)
    def pilot(p=expected):return Snapshot.capture(pointer,expected_pointer=p)
    def prime():return Snapshot.capture(pointer,prime_public_index=True)
    def edit(p,raw):
        assert p.is_relative_to(root)
        tmp=p.with_suffix('.edit')
        fresh(tmp,raw)
        tmp.replace(p)
    def immutable(name,fn):
        try:fn()
        except (AttributeError,TypeError,FrozenInstanceError):labels.append(name)
        else:raise AssertionError(name)
    ordinary=Snapshot.capture(pointer)
    first=pilot()
    assert first.catalog._index is None
    reference=ordinary.catalog.search('alpha identity')
    assert first.catalog.search('alpha identity')==reference
    assert first.catalog._index is not ordinary.catalog._index
    assert pilot().catalog._index is None
    pre=prime()
    shared=pre.catalog._index
    assert shared is not None and shared is s._public_lean[1]
    assert pilot().catalog._index is shared
    assert shared is not ordinary.catalog._index
    normal=Snapshot.capture(pointer)
    assert normal.catalog._index is not shared and normal.catalog._index is not None
    assert normal.catalog.search('alpha identity')==reference
    assert normal.check()==pre.check()==first.check()
    assert not hasattr(shared,'__dict__')
    assert isinstance(shared.blocks,tuple) and all(isinstance(v,tuple) for v in shared.postings.values())
    immutable('blocks_attribute',lambda:setattr(shared,'blocks',()))
    immutable('postings_attribute',lambda:setattr(shared,'postings',{}))
    immutable('replace_block',lambda:operator.setitem(shared.blocks,0,None))
    immutable('edit_counts',lambda:operator.setitem(shared.blocks[0][4],'alpha',99))
    immutable('edit_posting',lambda:operator.setitem(shared.postings,'alpha',(7,)))
    immutable('edit_posting_ids',lambda:operator.setitem(shared.postings['alpha'],0,1))
    changed=pilot().catalog.search('alpha identity')
    changed['results'][0]['matched_terms'].clear()
    changed['results'].clear()
    assert pilot().catalog.search('alpha identity')==reference
    before=s._public_lean
    deny('conflicting_startup_and_request',lambda:Snapshot.capture(pointer,expected_pointer=expected,prime_public_index=True),'Only an eager')
    deny('mismatched_pointer',lambda:pilot(b'wrong'),'pointer not as requested')
    deny('invalid_query',lambda:pilot().catalog.search('!'),'2 a 200')
    deny('unknown_source',lambda:pilot().catalog.read_file('missing.lean'),'ausente')
    gate=threading.Barrier(8)
    def worker(i):
        gate.wait(timeout=10)
        snap=pilot()
        assert snap.catalog._index is shared
        assert snap.catalog.search('alpha identity')==reference
        return snap
    with patch.object(k,"PassageIndex",side_effect=AssertionError('unexpected rebuild')):
        with ThreadPoolExecutor(max_workers=8) as pool:many=list(pool.map(worker,range(8)))
    assert len({id(x) for x in many})==len({id(x.catalog) for x in many})==8
    assert len({id(x.catalog._index) for x in many})==1
    refs=[weakref.ref(x) for x in many]
    del many
    gc.collect()
    assert all(ref() is None for ref in refs)
    edit(pointer,expected+b'\n')
    deny('changed_pointer',pilot,'pointer not as requested')
    miss=pilot(pointer.read_bytes())
    assert miss.catalog._index is None and miss.catalog.search('alpha identity')==reference
    assert miss.catalog._index is not shared and s._public_lean is before
    edit(pointer,expected)
    entry=kernel/'TGL.lean'
    assert len(sources['TGL.lean'])==len(b'omega identity lemma\n')
    edit(entry,b'omega identity lemma\n')
    deny('source_same_size',pilot,'alterada')
    deny('bad_startup_source',prime,'alterada')
    assert s._public_lean is before
    edit(entry,sources['TGL.lean'])
    entry.rename(root/'absent')
    deny('missing_source',pilot,'validado')
    (root/'absent').rename(entry)
    edit(root/'report',data(dict(verification,source_sha256="0"*64)))
    deny('bad_verification',pilot,'outra versão')
    edit(root/'report',data(verification))
    edit(root/'prefix',b'corrupt')
    deny('bad_artifact',pilot,'integrity failure')
    edit(root/'prefix',files['prefix'])
    original=s.checked
    reads={}
    def changed_second(record,folder):
        key=record['path']
        reads[key]=reads.get(key,0)+1
        result=original(record,folder)
        return result+b'x' if reads[key]==2 else result
    with patch.object(s,'checked',side_effect=changed_second):
        deny('second_pass_race',pilot,'changed during capture')
    manifest_file=kernel/'kernel_manifest.json'
    edit(manifest_file,data(dict(manifest_data,files=list(reversed(manifest_data['files'])))))
    reordered=pilot()
    assert reordered.catalog._index is None and s._public_lean is before
    edit(manifest_file,data(manifest_data))
    other='TGLExt.lean'
    alt=b'novel fixture only\n'
    edit(kernel/other,alt)
    edit(manifest_file,data(dict(manifest_data,files=[record(other,alt) if x['path']==other else x for x in manifest_data['files']])))
    other_job=pilot()
    assert other_job.catalog._index is None and other_job.catalog.search("novel")["results"]
    assert other_job.catalog._index is not shared and s._public_lean is before
    edit(kernel/other,sources[other])
    edit(manifest_file,data(manifest_data))
    original_key=s._lean_key
    def race(*args):
        key=original_key(*args)
        edit(pointer,expected+b'\n')
        return key
    for name,func in [('prime_pointer_race',prime),('request_pointer_race',pilot)]:
        with patch.object(s,'_lean_key',side_effect=race):
            deny(name,func,'changed before index publication')
        assert s._public_lean is before
        edit(pointer,expected)
    assert pilot().catalog._index is shared and pilot().catalog.search('alpha identity')==reference
    replacement=prime()
    assert replacement.catalog._index is not shared and pilot().catalog._index is replacement.catalog._index
    assert pre.catalog.search('alpha identity')==reference
verify()
report(L/"GUARDS.json",dict(status="PASS",negatives=labels,caller_count=8,distinct_snapshots=8,shared_indexes=1,
    normalized_api="normal eager; no sharing outside expected_pointer",prime_replaces_one_slot=True,
    no_strong_request_references=True,ordinary_capture_private=True,fall_back_local_on=['pointer_bytes','manifest_order','source_digest'],
    version=pin(L/'retained/B/VERSIONS.json'),test=pin(Path(__file__).resolve())))
print(len(labels),'negative cases; 8 concurrent requests; one index')

