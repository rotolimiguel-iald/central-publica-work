from build import WORK, candidates, package, cfg, read, evidence, immutable, dump
native=package/'native'
pre=native/'PREFLIGHT.json'
receipt=read(pre)
assert receipt['endpoint']=='https://api.anthropic.com/v1/messages/count_tokens' and receipt['generation'] is False
requests={r['request_sha256'] for r in receipt['requests']}
assert len(requests)==4 and not list(native.rglob('*_intent.json'))
known=[read(p).get('request_sha256') for p in candidates.rglob('*_intent.json')]
assert not requests.intersection(known)
assert receipt['identity']['manifest_sha256']==evidence(package/'release.json')['sha256']
assert evidence(cfg['tools']['count']['path'])['sha256']==cfg['tools']['count']['sha256']
immutable(WORK/'COUNT_NECESSITY.json', dump({'preflight':evidence(pre),'prior_intents':len(known),'known_previous_hashes':len(set(known)),'matching_requests':[],'required_counts':4,'counter':evidence(cfg['tools']['count']['path'])}))
immutable(WORK/'COUNT_APPROVAL_PENDING.json', dump({'status':'EXTERNAL_COUNT_REJECTED_BEFORE_EXECUTION','endpoint':receipt['endpoint'],'requested':receipt['requests'],'request_sent':False,'existing_candidate_intents':0,'reason':'A revisão automática exigiu autorização específica de egress do prefixo do app, que inclui instrução-mãe e núcleo operacional, para Anthropic. Os pedidos completos incluem ferramentas e pergunta sintética.'}))
