"""Exercise the existing policy and pin reader in one persistent process, offline."""
from pathlib import Path
import sys, json, hashlib, tempfile, shutil, os
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'stage'))
import iald_pilot as app
real=Path('C:/IALD/projetos_pyhton/IALD')
app.ROOT=real
snap=app._snapshot()
app._snapshot=lambda:snap
scope=Path('.iald_runtime/pilot')
identity=hashlib.sha256(b'mock').hexdigest()
app._lookup=lambda user:identity
report=[]
probe='Explique o_chao_e_zero_sse_tem_nome'
with tempfile.TemporaryDirectory(dir=base/'tests') as tmp:
    app.ROOT=Path(tmp)
    root=app.ROOT/scope
    root.mkdir(parents=True)
    active=root/'owner.json'
    versions=[]
    for name in ('rc10','rc11'):
        src=base.parent/name/'stage'/scope
        cfg=json.loads((src/'owner.json').read_bytes())
        cfg['subject']=identity
        data=src/cfg['catalog']['file']
        shutil.copyfile(data,root/data.name)
        versions.append(cfg)
    for i in [0,1,0,1]:
        new=root/'next.json'
        with new.open('xb') as f:f.write(json.dumps(versions[i]).encode())
        os.replace(new,active)
        assert app.allowed('luiz','jev') and not app.allowed('other','jev')
        assert app.pins('other',snap,probe) is None
        note=app.pins('luiz',snap,probe)
        assert bool(note)==bool(i)
        if i:
            assert note['sources'][0]['line']==106 and note['sources'][0]['layer']=='PR_CANDIDATE'
        msg=app.pins('luiz',snap,'CNF 3: [[1,-2],[3]]')
        assert msg['sim']['models']==3 and msg['pr_candidate']==versions[i]['catalog']['pr']['head']
        report.append(dict(version=i,contains_theorem=bool(note),models=msg['sim']['models']))
    path=root/versions[1]['catalog']['file']
    damaged=root/'damaged'
    with damaged.open('xb') as f:f.write(path.read_bytes()[:-1])
    os.replace(damaged,path)
    blocked=app.pins('luiz',snap,'Lean: OChaoDoEspectro.lean')
    assert blocked['simulation_refused']=='SOURCE_UNVERIFIED' and 'sources' not in blocked and 'sim' not in blocked
    assert not app.is_pinned('Como renomear uma branch no GitHub?')
print(json.dumps(dict(steps=report,stale_refused=True,status='PASS',environment='local fixture without account access')))
