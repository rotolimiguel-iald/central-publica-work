"""Derive a lookup for the pinned release and a single immutable, unexecuted PR."""
import json, hashlib, gzip, base64, re
from pathlib import Path

def digest(raw):return hashlib.sha256(raw).hexdigest()
def encode(obj):return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
NAME=re.compile(r"^[\w][\w']{0,143}$",re.UNICODE)
PYTHON=re.compile(r'^ *(?:async +)?(def|class) +(\w+)\b')
LEAN=re.compile(r'(?:^|\s)(def|theorem|abbrev|lemma|class|structure|inductive|instance|opaque|axiom)\s+([^\s\[\{\(:]+)')
def index_bytes(release,raw):
    obj=json.loads(gzip.decompress(raw))
    counts={}
    for key,entry in obj['pins'].items():
        if entry['layer']=='PR_CANDIDATE':
            data=base64.b64decode(entry['base64'],validate=True)
        else:
            path=(release/key).resolve(strict=True)
            assert path.is_relative_to(release)
            data=path.read_bytes()
        assert digest(data)==entry['sha256'] and len(data)==entry['bytes']
        if not key.endswith(('.py','.lean')):continue
        labels=[]
        if key.endswith('.lean'):
            lines=data.decode('utf-8-sig').splitlines()
            for symbol,i in entry.get('hints',[]):
                m=LEAN.search(lines[i-1])
                if not m or m[2]!=symbol: continue
                if NAME.fullmatch(symbol):labels.append([symbol,i,m[1]])
        else:
            for i,line in enumerate(data.decode('utf-8-sig').splitlines(),1):
                m=PYTHON.match(line)
                if m and NAME.fullmatch(m[2]):labels.append([m[2],i,'py_'+m[1]])
        if labels:
            entry['symbols']=labels
            counts[entry['layer']]=counts.get(entry['layer'],0)+len(labels)
    obj['symbol_counts']=counts
    obj['symbol_schema']='source-locations-v1'
    return gzip.compress(encode(obj),compresslevel=5,mtime=0),counts
