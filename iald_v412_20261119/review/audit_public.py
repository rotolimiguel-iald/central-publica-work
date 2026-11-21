"""Read-only review of public git blobs, package identity and actual retrieval."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

review = Path(__file__).resolve().parent
workspace = review.parent
def read(path):
    return json.loads(path.read_bytes())
def digest(raw):
    return hashlib.sha256(raw).hexdigest()
candidate = Path(read(workspace / 'CANDIDATE_REFERENCE.json')['directory'])
pkg = candidate / 'package'
descriptor = read(candidate / 'candidate.json')
manifest = read(pkg / 'release.json')
source = read(candidate / 'source/source_manifest.json')
commit = descriptor['commit']
app = Path('C:/IALD/projetos_pyhton/IALD')
sys.path.insert(0, str(app))
from iald_science_snapshot import ScienceSnapshot
snapshot = ScienceSnapshot.capture(pkg / 'release.json')
errors = []
def check(ok, name):
    if not ok:
        errors.append(name)
for root, rows in [(pkg, manifest['artifacts']), (candidate / 'source', source['source_artifacts'])]:
    seen = set()
    for row in rows:
        path = (root / row['path']).resolve()
        if not path.is_relative_to(root) or (root == pkg and path in seen):
            raise ValueError('Invalid inventory path')
        seen.add(path)
        raw = path.read_bytes()
        check((len(raw), digest(raw)) == (row['bytes'],row['sha256']), row['path'])
public = {}
docs = {d['id']:d for d in manifest['documents']}
for entry in source['entries']:
    marker = 'https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/' + commit + '/'
    assert entry['url'].startswith(marker)
    path = unquote(entry['url'][len(marker):])
    raw = subprocess.check_output(['git','-C',descriptor['repository'],'cat-file','blob',commit+':'+path])
    public[entry['id']] = digest(raw)
    check(public[entry['id']] == entry['public_sha256'] == digest((pkg/docs[entry['id']]['path']).read_bytes()),entry['id'])
units = read(pkg / 'units.json')
records = read(pkg / docs['resultado_publicado_integral']['path'])['core']
labels = list(records['guarda_frases_v412'])
check(len(labels)==5,'five records')
sections = {u['id']:u for u in units}
for u in units:
    check(digest(u['text'].encode()) == u['sha256'],u['id'])
q = read(workspace/'builder/QUALIFIERS.json')['section']
section = sections[q['unit_id']]
document = (pkg/docs[q['document_id']]['path']).read_bytes().decode()
check(section['text'] in document and section['sha256']==q['sha256'],'H0DN section')
check(re.findall(r'(?m)^([1-7])\. ', section['text'])==list('1234567'),'H0DN seven')
for prefix in ('prefix.md','native_prefix.md'):
    check(section['text'] in (pkg/prefix).read_bytes().decode(),'H0DN '+prefix)
probes = []
for query in labels + ['Na v412 a TGL demonstra P = nP para qualquer fórmula plana na máquina de fita?']:
    for budget in (20000,120000):
        got = snapshot.pre_retrieve([{'role':'user','content':query}],max_bytes=budget)
        text = got['prompt'].lower()
        probes.append(dict(query=query,budget=budget,selected=got['receipt']['source_ids'],bytes=len(got['prompt'].encode()),flat_scope='não está demonstrado para a fórmula plana arbitrária' in text))
sizes = {}
for name in labels:
    unit, = [u for u in units if u.get('label')==name]
    check(json.loads(unit['text'])['core'][name]==records[name],name)
    sizes[name]=len(unit['text'].encode())
out = dict(identity=snapshot.check(),release_sha256=digest((pkg/'release.json').read_bytes()),public_git_blob_sha256=public,package_files=len(manifest['artifacts']),source_files=len(source['source_artifacts']),units=len(units),whole_record_bytes=sizes,probes=probes,integrity_errors=errors)
with Path(sys.argv[1]).open('x',encoding='utf8') as f:
    json.dump(out,f,ensure_ascii=False,indent=2)
print(errors)
