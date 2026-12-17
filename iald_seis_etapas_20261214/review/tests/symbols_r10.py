"""RC10 offline delta checks. Run python -P -B -X utf8 review/tests/symbols_r10.py."""
from pathlib import Path
import ast,sys,json,re,gzip,hashlib
g=Path(__file__).resolve().parents[2] if __file__!='<stdin>' else Path(sys.argv[1])
s=g/'rc10/stage'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):return json.loads(path.read_bytes())
import base64,collections
from types import SimpleNamespace as NS
sys.path.insert(0,str(s))
import iald_pilot_catalog as cat
config_path=next((s.parent).glob("catalog_*.json"))
config=json.loads(config_path.read_bytes())
plan=json.loads((s.parent/'PLAN.json').read_bytes())
snap=NS(manifest_sha256=plan["identity"]["manifest_sha256"],identity=plan["identity"])
d=cat.load(s,config,snap)
def selected(q):
 return [(v['unit'],v.get('symbol'),v['layer']) for v in cat.named_sources(d,q)][:3]

from unittest.mock import patch
import iald_pilot as module
cfg={'schema':'iald-owner-pilot-1','features':{k:True for k in module.FEATURES},'subject':'synthetic-v1','enabled':True,'catalog':config}
def controlled_file(path):
    if path==s/'.iald_runtime/pilot/owner.json':return json.dumps(cfg).encode('utf-8')
    if path==s/'.iald_runtime/pilot'/config['file']:return raw_catalog
    raise AssertionError('Unexpected file')
raw_catalog=(s/'.iald_runtime/pilot'/config['file']).read_bytes()
def enabled(user,q):
    return module.allowed(user,'jev') and module.is_pinned(q)
owner='luiz'

oldfile=g/'rc9/PLAN.json'
reviewfile=g/'review/REVIEW_R9.json'
oldcheck=g/'review/tests/symbols_r9.py'
old=read(oldfile)
review=read(reviewfile)
installer=g/'integration/pilot_install_r7.py'
verifier=g/'integration/liveproof_r4.py'
assert __debug__ and sha(oldfile)==review['plan_sha256']
assert sha(oldcheck)==review['evidence']['references']['review/tests/symbols_r9.py']
assert sha(installer)==plan['installer']==review['installer_sha256']
assert sha(verifier)==plan['verifier']==review['verifier_sha256']
assert set(plan)==set(old) and {k for k in plan if plan[k]!=old[k]}=={'rows'}
prior={row['key']:row for row in old['rows']}
assert set(prior)=={r['key'] for r in plan['rows']} and len(prior)==len(plan['rows'])==18
changed=[]
for row in plan['rows']:
    k=row['key']
    assert row['before']==prior[k]['before']
    if row!=prior[k]:changed.append(k)
    if k.endswith('/owner.json'):
        assert row==prior[k]
        continue
    assert (s/k).resolve(strict=True)==s/k and sha(s/k)==row['after'] and (s/k).stat().st_size==row['size']
assert set(changed)=={'iald_pilot.py','iald_pilot_catalog.py'}
for k in changed:ast.parse((s/k).read_bytes())
assert sha(config_path)==review['evidence']['references']['rc9/'+config_path.name]
assert config['sha256']==review['evidence']['catalog_sha256']
assert d['pr']['head']==review['evidence']['head']
assert d['counts']==review['evidence']['counts'] and len(d['pins'])==3152
assert d['symbol_counts']==review['evidence']['labels']
extra,=[k for k in d['pins'] if k.endswith('/ONomeProprio.lean')]
assert d['pins'][extra]['layer']=='PR_CANDIDATE'
for k,v in d['pins'].items():
    if v['layer']!='PR_CANDIDATE':continue
    raw=base64.b64decode(v['base64'],validate=True)
    assert len(raw)==v['bytes'] and hashlib.sha256(raw).hexdigest()==v['sha256']
    if v.get('symbols'):
        lines=raw.decode('utf-8-sig').splitlines()
        for token,n,kind in v['symbols']:assert 1<=n<=len(lines) and token in lines[n-1]
checks={}
queries=['Como renomear a branch `main` no GitHub?', 'Configure `run` no GitHub Actions', 'Explique `__init__` em Python no GitHub','Revisar o PR de Python: `config` e `state`']
with patch.object(Path,'read_bytes',controlled_file),patch.object(module,'_snapshot',lambda:snap),patch.object(module,'_lookup',lambda user:'synthetic-v1'):
    for q in queries:
        assert not (cat.PATTERN.search(cat.plain(q)) or any(cat.plain(n) in cat.plain(q) for n,_ in cat.TOPICS))
        note=module.pins(owner,snap,q)
        checks[q]=dict(trigger=enabled(owner,q),count=len(note['sources']) if note else 0,simulated=bool(note and 'sim' in note))
        assert not enabled('other',q) and module.pins('other',snap,q) is None
    assert not enabled(owner,'Como renomear a branch main no GitHub?')
    target='ONomeProprio.lean'
    assert enabled(owner,target) and not enabled('other',target)
    assert module.pins('other',snap,target) is None
    with patch.object(module,'_lookup',lambda user:'synthetic-v2'):assert module.pins(owner,snap,target) is None
    cfg['features']['jev']=False
    assert not enabled(owner,target) and module.pins(owner,snap,target) is None
    cfg['features']['jev']=True
    symbols=d['pins'][extra]['symbols']
    for token,n,kind in symbols:
        note=module.pins(owner,snap,token)
        hit=note['sources'][0]
        assert note['pr_status']=='UNRATIFIED' and 'sim' not in note
        assert hit['layer']=='PR_CANDIDATE' and hit['line']==n and hit['symbol']==token and hit['sha256']==d['pins'][extra]['sha256']
        assert not any(t in hit for t in ('base64','hints','raw','content','subject'))
    mixed=module.pins(owner,snap,'PR: `main`, ONomeProprio.lean')['sources']
    line=module.pins(owner,snap,'Localize ONomeProprio.lean e o teorema '+symbols[0][0])['sources'][0]
    late=module.pins(owner,snap,'GitHub: `run`, `machine`, `tick`, `cfg`, ONomeProprio.lean')['sources']
    assert len(mixed)<=5 and len(late)<=5
    simulation=module.pins(owner,snap,'ONomeProprio.lean\nCNF 3: [[1,-2],[3]]')
    assert simulation['sim']['models']==3
    with patch.object(cat,'load',side_effect=ValueError('fixture')),patch.object(module._LOG,'warning') as warning:
        fallback=enabled(owner,'Como usar o GitHub?')
        assert not fallback
checks['selection']=dict(mixed=[x['unit'] for x in mixed],late_present=any(x['unit']==target for x in late),file_first_line=line.get('line'),registry_failure_trigger=fallback)
assert not any(checks[q]['trigger'] for q in queries)
assert mixed[0]['unit']==late[0]['unit']==target and line['line']==36
extended=['Resuma as notas de viagem do arquivo roteiro.txt', 'Crie um README.md para meu projeto','Revise main.py no GitHub', 'Configure a variável `MEU_APP_PORT` no GitHub']
competing=['No Lean, compare `run` com ONomeProprio.lean','Localize o teorema o_nome_que_so_diz_nome_sai entre `main` e `run`', 'Lean: `run` `machine` `tick` `cfg` ONomeProprio.lean']
checks['routing']=[]
checks['ranking']=[]
with patch.object(Path,'read_bytes',controlled_file),patch.object(module,'_snapshot',lambda:snap),patch.object(module,'_lookup',lambda user:'synthetic-v1'):
    for q in extended:
        assert not enabled(owner,q) and module.pins(owner,snap,q) is None
        with patch.object(cat,'load',side_effect=ValueError('unavailable')),patch.object(module._LOG,'warning') as warning:
            trigger=enabled(owner,q)
            note=module.pins(owner,snap,q) or {}
            assert warning.called and not any(k in note for k in ('sources','sim','content','subject'))
            checks['routing'].append(dict(query=q,normal=False,failed_catalog=trigger,result=note.get('simulation_refused')))
    for q in competing:
        values=module.pins(owner,snap,q)['sources']
        assert len(values)<=5
        checks['ranking'].append(dict(query=q,total_hits=len(list(cat._hits(d,q))),target_present=any(v['unit']==target for v in values),units=[v['unit'] for v in values]))
    for token,n,kind in symbols:
        for q in ['Lean: '+token+' em '+target, 'Lean: '+target+' e '+token]:
            selected=module.pins(owner,snap,q)['sources']
            assert len(selected)<=5 and selected[0]['unit']==target and selected[0]['line']==n
    assert len(list(cat._signals(' '.join('ExampleToken'+str(i) for i in range(180)))))==128
    assert not list(cat._signals('ExampleToken'+'x'*160))
    assert all(len(row['hits'])<=8 for row in cat.matches(d,'_v409_sat'))
    assert any(any(h[0]=='_v409_sat' for h in row['hits']) for row in cat.matches(d,'_v409_sat'))
    assert module.pins(owner,snap,'ONomeProprio.lean\nCNF 21: []').get('simulation_refused') and not module.pins(owner,snap,'ONomeProprio.lean\nCNF 21: []').get('sim')
    with patch.object(module._LOG,'warning'):
        stale=NS(manifest_sha256='stale',identity=snap.identity)
        assert module.pins(owner,stale,target)['simulation_refused']=='SOURCE_UNVERIFIED'
    checks['positive_controls']=dict(lines_in_both_orders=6,signals_cap=128,source_cap=5,python_lookup=True,models=3,stale_denied=True,oversize_refused=True)
assert not any(row['failed_catalog'] or row['result'] for row in checks['routing'])
assert all(row['target_present'] and row['units'][0]==target and row['total_hits']<=128 for row in checks['ranking'])
with patch.object(Path,'read_bytes',controlled_file),patch.object(module,'_snapshot',lambda:snap),patch.object(module,'_lookup',lambda user:'synthetic-v1'):
    assert module.pins(owner,snap,competing[1])['sources'][0]['line']==36
    with patch.object(cat,'load',side_effect=ValueError('unavailable')),patch.object(module._LOG,'warning'):
        for q in queries+extended+['Como usar o GitHub?', 'Crie meu_arquivo.json e informe o resultado.', 'Revise meu_codigo_teste.py no GitLab']:
            assert not enabled(owner,q) and not module.pins(owner,snap,q)
        for q in [target,'Localize o teorema '+symbols[0][0],'Lean, localize «vn»','p_igual_np_nas_classes_do_dicionario']:
            refusal=module.pins(owner,snap,q)
            assert refusal['simulation_refused']=='SOURCE_UNVERIFIED' and not {'sources','sim'} & refusal.keys()
    import itertools
    tokens=['`run`','`machine`','`tick`','`cfg`',target]
    count=0
    for sequence in itertools.permutations(tokens):
        q='Lean: '+', '.join(sequence)
        hits=list(cat._hits(d,q))
        sources=cat.named_sources(d,q)
        assert len(hits)<=128 and len(sources)<=5 and sources[0]['unit']==target
        assert len({x[3] for x in hits[:5]})==5
        count+=1
    assert count==120
    named=module.pins(owner,snap,'Lean: '+', '.join(x[0] for x in symbols))['sources']
    declared=[x['line'] for x in named if x['unit']==target and x.get('line')]
    layers={}
    for k,v in d['pins'].items():
        if v['layer']=='PR_CANDIDATE' and k.endswith('.lean'):
            hit=cat.named_sources(d,'Explique '+Path(k).name)
            assert any(m['sha256']==v['sha256'] and m['layer']==v['layer'] for m in hit)
            layers[k]=True
    checks['additional']=dict(negative_on_failure=11,scientific_refusals=4,permutations=count,pr_lean=len(layers),same_file_lines_returned=declared)
tests=s.parent/'tests'
refs=[oldfile,reviewfile,oldcheck,s/'iald_pilot.py',s/'iald_pilot_catalog.py',s.parent/'PLAN.json',installer,verifier,config_path]
for name in ['LOCATORS','DECLARATION','PINS','PROFILE','COMBINED']:refs.append(tests/(name+'.json'))
assert read(tests/'PINS.json')['catalog']==config['sha256'] and read(tests/'PINS.json')['files']==len(d['pins'])
assert read(tests/'PROFILE.json')['reference']['sha256']==sha(s.parent/'PLAN.json')
for mark in ('LOCATORS','DECLARATION','COMBINED'):assert read(tests/(mark+'.json'))['status']=='PASS'
assert read(tests/'PINS.json')['stale_rejected'] and read(tests/'PINS.json')['oracle']==407
assert read(tests/'LOCATORS.json')['labels']==d['symbol_counts']
assert read(tests/'DECLARATION.json')['location']['sha256']==d['pins'][extra]['sha256']
for name in ['COMBINED','DECLARATION']:
    item=read(tests/(name+'.json'))
    assert all(item[k] for k in ['identity_guard','memory_exact','long_preserved','overflow_refused','bench_denied'])
    assert item['JEV']['authorized_only'] and item['JEV']['source_unchanged']
assert read(tests/'DECLARATION.json')['location']['line']==36
print(json.dumps(dict(checks=checks,head=d['pr']['head'],changed=changed,counts=d['counts'],labels=d['symbol_counts'],extra_lines=[n for _,n,_ in symbols],
    references={p.relative_to(g).as_posix():sha(p) for p in refs},catalog_sha256=config['sha256'])))
