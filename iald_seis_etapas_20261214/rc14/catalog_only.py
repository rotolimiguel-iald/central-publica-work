"""Publish one verified data-only delta. Never import a PR or run its content."""
from pathlib import Path
import os, hashlib, gzip, json, sys, re
G = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(G/'integration'))
import pilot_install_r13 as installer
from pilot_install_r13 import pin,read,require,tx,A
R=G/'rc14'
BASE=G/'r13'
PREFIX=Path('.iald_runtime/pilot')
OWNER=(PREFIX/'owner.json').as_posix()
PROOF=G/'review/REVIEW_PR14.json'
HEAD='000359cb78d6d590b329c063170aec81a37c8def'
def compare():
    old=read(BASE/'PLAN.json')
    prior=read(BASE/'INSTALLED.json')
    require(prior['status']=='PASS' and pin(BASE/'PLAN.json')==prior['plan_sha256'],'Prior receipt')
    plan=read(R/'PLAN.json')
    require(plan['previous']==prior['plan_sha256']=='8c7309400171b33c5db6f96f1698bdc37bda43d829cbfdeddde80dcc6fab40b1' and pin(R/'PLAN.json')=='4509ef5857032411fc7a6b9c7f2a688f6c482ff00afdda866ba7a86ac6569b73','Wrong base')
    require({**old,'rows':None,'previous':None}=={**plan,'rows':None,'previous':None},'Scope changed')
    def packet(folder):
        path=folder/'stage'/PREFIX
        cfg=read(path/'owner.json')
        info=cfg.pop('catalog')
        name=info['file']
        require(re.fullmatch(r'pins_[0-9a-f]{16}\.json\.gz',name),'Non-canonical filename')
        raw=(path/name).read_bytes()
        require(hashlib.sha256(raw).hexdigest()==info['sha256'] and len(raw)==info['bytes'],'Pin')
        data=json.loads(gzip.decompress(raw))
        require(data['manifest']==info['manifest']==plan['identity']['manifest_sha256'] and
                data['identity']['source_sha256']==info['program']==plan['identity']['source_sha256'] and
                data['counts']==info['counts'] and data['pr']==info['pr'],'Metadata mismatch')
        return cfg,info,data
    a,b,c=packet(BASE)
    d,e,f=packet(R)
    require(d==a and e['pr']['head']==HEAD and e['file']=='pins_'+HEAD[:16]+'.json.gz','Account or head mismatch')
    require(e['pr']==read(G/'github'/HEAD/'head.json') and e['pr']['base']==b['pr']['base'],'Head mismatch')
    skip={'pr','counts','symbol_counts','pins'}
    require({k:v for k,v in c.items() if k not in skip}=={k:v for k,v in f.items() if k not in skip},'Data identity')
    require(len(c['pins'])==3154 and all(f['pins'].get(k)==v for k,v in c['pins'].items()),'Changed prior source')
    require(f['counts']==dict(c['counts'],PR_CANDIDATE=180),'Layer counts')
    new=sorted(f['pins'].keys()-c['pins'].keys())
    require(len(new)==6 and {Path(k).name for k in new}=={'ALenteDeFresnel.lean', 'AMaquinaComPosto.lean', 'AOcupacaoEmRuntime.lean', 'OCorteDaJanela.lean', 'OTetoDoCorte.lean', 'PROPOSTA_DE_REDACAO_estado_da_cota.md'},'Unexpected candidates')
    checked={'pr/'+x['path']:x for x in read(G/'github'/HEAD/'verified.json')}
    for key in new:
        v=f['pins'][key]
        require(v['layer']=='PR_CANDIDATE' and v['sha256']==checked[key]['sha256'] and v['blob']==checked[key]['git_blob'],'Candidate pin')
    require(pin(A/PREFIX/b['file'])==b['sha256'],'Prior catalog not retained')
    return plan, old, prior, (PREFIX/e['file']).as_posix()

def baseline(old):
    # The browser stylesheet is independently versioned and was updated after startup.
    # Preserve the original startup record and verify the live overlay separately.
    mark=G/'beta/INSTALLED.json'
    require(pin(mark)=='4388020db19ffd06460360168eef784b3f384236fd9c4c4bfd46adf9b90e94d7' and pin(G/'beta/iald.css')=='d2a3181415fc952406f8ed8f97ff93cd3d7fb39d7f2740791289e8b34d1067fd','M6 changed')
    active={row['key']:row['after'] for row in old['rows']}
    active['app/iald.css']=pin(G/'beta/iald.css')
    require(active=={row['file']:row['sha256'] for row in tx.pinned_json(G/'ENTREGA_52.json','d3b7580d92473f66b959f1aedb43db15777a293c2c732e17455c4d31d3fd3799')['active']},'Unexpected prior baseline')
    for row in old['rows']:
        key=row['key']
        require(pin(BASE/'stage'/key)==row['after'] and pin(A/key)==active[key],'Prior data drift')
    for row in read(R/'PLAN.json')['rows']:
        key=row['key']
        require(key==OWNER or key not in active or row['after']==active[key], 'Unrelated content changed')

def deploy(review_sha):
    from maintenance import _listeners
    review=tx.pinned_json(PROOF,review_sha)
    require(review['verdict']=='PASS' and review['blocking']==[] and
            review['installer_sha256']==pin(Path(__file__)) and review['plan_sha256']==pin(R/'PLAN.json'),'Review')
    plan,old,prior,key=compare()
    require(pin(R/'PLAN.json')==review['plan_sha256'] and plan==tx.pinned_json(R/'PLAN.json',review['plan_sha256']),'Plan drift')
    baseline(old)
    rows=installer.validate(plan,R)
    delta={str(f.relative_to(A).as_posix()):(f,s,i,j)for f,s,i,j in rows if i!=j}
    require(set(delta)=={OWNER,key} and delta[key][2] is None,'Not the two approved targets')
    require(delta[OWNER][2]==pin(BASE/'stage'/OWNER),'Owner compare')
    proof={'new_web_pid':prior['new_web_pid']}
    installer._registration(proof,old,installer._load_live_verifier(old))
    require(proof['registration']==prior['registration'],'Startup receipt')
    adapter=installer.Adapter(tx.UPDATE/'config.json')
    def idle():
        require({item.pid for item in _listeners()}=={prior['new_web_pid']} and adapter.quiet(),'Not idle or different web child')
        require(pin(PROOF)==review_sha and pin(R/'PLAN.json')==review['plan_sha256'],'Approval changed')
        require(pin(A/OWNER) in (delta[OWNER][2],delta[OWNER][3]),'Owner updated externally')
        require((A/PREFIX).resolve(strict=True)==A/PREFIX,'Directory replaced')
    idle()
    tag=tx.stamp()
    target=[delta[OWNER]]
    backup=tx.backups_for(target,tag)
    marker=R/'INSTALL_INTENT.json'
    with marker.open('xb') as fp:
        fp.write(json.dumps(dict(tag=tag,review=review_sha,plan=pin(R/'PLAN.json'),backup=str(backup[A/OWNER]))).encode())
        fp.flush();os.fsync(fp.fileno())
    dest,src,_,expected=delta[key]
    temp=dest.with_name(dest.name+'.tmp_'+tag)
    tx.copy_new(src,temp,expected)
    idle()
    require(os.name=='nt' and not dest.exists() and pin(temp)==expected,'Unexpected catalog')
    temp.rename(dest)
    require(pin(dest)==expected,'Catalog copy failed')
    baseline(old)
    def ready():
        idle()
        require(pin(dest)==expected and pin(A/OWNER)==target[0][2],'Catalog or owner drift')
    tx.copy_new(A/OWNER,backup[A/OWNER],target[0][2])
    ready()
    try:
        tx.swap(target[0][1],A/OWNER,target[0][2],target[0][3],tag,ready)
        installer.validate(plan,R,True)
        compare()
        require({item.pid for item in _listeners()}=={prior['new_web_pid']} and pin(backup[A/OWNER])==target[0][2],'Live identity or backup')
        tx.record(R/'INSTALLED.json',dict(status='PASS',mode='DATA_POINTER_ONLY',web_pid=prior['new_web_pid'],
            startup_receipt=prior['registration'],startup_plan=prior['plan_sha256'],plan_sha256=pin(R/'PLAN.json'),
            backup=str(backup[A/OWNER]),old_catalog_retained=True,changed=[key,OWNER],scope='No restart. No authenticated chat observed.'))
    except BaseException:
        if pin(A/OWNER)==target[0][3]:
            tx.restore(target,backup,lambda:require((A/PREFIX).resolve(strict=True)==A/PREFIX,'Rollback directory'))
        raise
