"""Publish the audited APK additively, preserving the previous download inventory."""
from datetime import datetime, timezone
from build5 import *
from verify_channel import inspect

def protected(name):
    return [inspect(origin,name) for origin in ('http://127.0.0.1:8082','https://demo.iald.ia.br')]

def main():
    audit=read(file(S/'AUDIT.json'))
    check(audit['status']=='PASS' and audit['manifests_verified']==['apk','aab'] and audit['signer_matches_previous'] and (audit['versionName'],audit['versionCode'])==('5.0',45),'Wrong audited release')
    apk=file(audit['apk']['path'])
    check(apk.is_relative_to(S) and audit['apk']['sha256']==pin(apk) and audit['aab']['sha256']==pin(file(audit['aab']['path'])),'Audited packages changed')
    out=prior.with_name('IALD-5.0-45.apk')
    check(out.resolve()==out and out.parent==REPO.parent/'downloads','Wrong APK destination')
    history={p.name:pin(file(p)) for p in out.parent.glob('*.apk') if p!=out}
    check(history.get(prior.name)==base['apk']['sha256'],'Previous APK drift')
    guards=protected(prior.name)
    receipt=S/'PUBLICATION_INTENT.json'
    report(receipt,{'new':str(out),'sha256':pin(apk),'preserved':history,'previous_channel':guards})
    if not out.exists():
        stage=S/'IALD-5.0-45.publish'
        put(stage,apk.read_bytes())
        check(pin(stage)==audit['apk']['sha256'],'Publication copy mismatch')
        stage.rename(out)  # Same volume, Windows refuses an existing destination.
    check(pin(file(out))==audit['apk']['sha256'],'Published bytes mismatch')
    check(all(pin(file(out.parent/name))==h for name,h in history.items()),'Previously published APK changed')
    current=protected(out.name)
    report(S/'DELIVERY.json',{'status':'ANDROID_5_0_45_PUBLISHED','recorded_utc':datetime.now(timezone.utc).isoformat(),'package':audit['package'],'versionName':audit['versionName'],'versionCode':audit['versionCode'],'apk':{'path':str(out),'sha256':pin(out),'bytes':out.stat().st_size,'link':'https://demo.iald.ia.br/downloads/'+out.name},'aab':audit['aab'],'signer_matches_44':True,'resources':audit['resources'],'previous_apks_verified':len(history),'anonymous_channel':current,'authenticated_get':'not_observed','device':'not_observed','audit':{'path':str(S/'AUDIT.json'),'sha256':pin(S/'AUDIT.json')},'build':audit['build_receipt'],'first_gradle_failure':{'path':str(S/'build-run/gradle.receipt.json'),'sha256':pin(S/'build-run/gradle.receipt.json')}})
    print('PUBLISHED',out.name,out.stat().st_size,'prior:',len(history),'GET:',[x['status'] for x in current])

if __name__=='__main__':
    main()
