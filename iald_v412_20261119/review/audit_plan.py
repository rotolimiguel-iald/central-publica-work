import hashlib,json,pathlib,sys
P=pathlib.Path
w=P(__file__).resolve().parents[1]
def read(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
c=P(read(w/'CANDIDATE_REFERENCE.json')['directory'])
plan=read(c/'install_plan.json')
pkg=c/'package'
app=P('C:/IALD/projetos_pyhton/IALD').resolve()
pointer=app/'iald_nucleo_fixo.json'
dest_root=app/'canonical_releases'/plan['target_name']
destinations=set()
assert not plan['runtime_updates']
for row in plan['files']:
    dest=P(row['destination']).resolve()
    src=P(row['source']).resolve()
    assert src.is_relative_to(c) and dest not in destinations and (dest.is_relative_to(dest_root) or dest==pointer)
    assert src.stat().st_size==row['bytes'] and sha(src)==row['sha256']
    assert not any(x.lower() in ('.env','iald_stack_v7.py','iald_psion_state.json') for x in dest.parts)
    if dest==pointer:assert src==c/'next_catalog.json' and sha(pointer)==row['baseline']
    else:assert not dest.exists()
    destinations.add(dest)
assert (c/'historical_catalog.json').read_bytes()==pointer.read_bytes()
baseline=read(w/'PRESERVATION_BASELINE.json')
assert all(sha(P(row['path']))==row['sha256'] for row in baseline)
sub=read(w/'PACKAGE_SUBMISSION.json')['task']
assert all(sha(P(row['path']))==row['sha256'] for row in sub['evidence'])
n=pkg/'native';rep=w/'review/COUNT_REPLAY_R1'
assert read(rep/'PREFLIGHT.json')==read(n/'PREFLIGHT.json')
counts=[]
for item in read(rep/'PREFLIGHT.json')['requests']:
    folder=n/item['package']; model=read(folder/'manifest.json')
    assert (folder/'prefix.md').read_bytes()==(rep/item['package']/'prefix.md').read_bytes()==(pkg/'prefix.md').read_bytes()
    intent=folder/(item['phase']+'_intent.json');r=read(folder/(item['phase']+'_result.json'))
    assert item==read(intent) and sha(intent)==r['intent_sha256'] and sha(folder/'prefix.md')==item['prefix_sha256']
    field='permanent_tokens' if item['phase']=='permanent' else 'request_input_tokens'
    assert model['model']==item['model'] and model['budget'][field]==r['input_tokens'] and model['budget']['ready']
    counts.append(dict(model=item['model'],phase=item['phase'],tokens=r['input_tokens'],request_sha256=item['request_sha256']))
out=dict(status='VERIFIED_PLAN_COUNT_AND_BASELINE',files=len(destinations),baseline=len(baseline),rollback_catalog_exact=True,submitted_pins_verified=len(sub['evidence']),counts=counts,pins={name:sha(c/name) for name in ['package/release.json','next_catalog.json','install_plan.json']})
with P(sys.argv[1]).open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(out)
