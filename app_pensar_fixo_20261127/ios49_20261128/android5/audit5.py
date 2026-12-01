"""Verify both release signatures, both package manifests and packaged resources."""
from build5 import *

def artifact(kind):
    path='apk/release/app-release.apk' if kind=='apk' else 'bundle/release/app-release.aab'
    return file(project/'app/build/outputs'/path)

def file_info(path):
    return {'path':str(path),'sha256':pin(path),'bytes':path.stat().st_size}

def inventory(archive,prefix):
    return {n:digest(archive.read(n)) for n in archive.namelist() if n.startswith(prefix) and not n.endswith('/')}

def compare(old_file,new_file,is_apk):
    with zipfile.ZipFile(old_file) as old_zip, zipfile.ZipFile(new_file) as z:
        paths=z.namelist()
        check(len(paths)==len(set(paths)) and z.testzip() is None,'Archive integrity failure')
        check(not any(re.search(r'(?i)(keystore\.properties|(?:^|/)\.env(?:\.|$)|\.(jks|keystore|p12|p8|pem|key)$)',n) for n in paths),'Private path in package')
        prefix='' if is_apk else 'base/'
        asset_prefix=prefix+'assets/'
        check(assets(z,asset_prefix)==read(S/'INPUTS.json')['preserved_assets'],'Client resources differ')
        binaries=inventory(z,prefix+'res/')
        check(binaries==inventory(old_zip,prefix+'res/'),'Native resource files differ')
        table='resources.arsc' if is_apk else 'base/resources.pb'
        check(z.read(table)==old_zip.read(table),'Android resource table differs')
        native=inventory(z,prefix+'lib/')
        check(native==inventory(old_zip,prefix+'lib/'),'Native libraries differ')
        return {'client_assets':len(assets(z,asset_prefix)),'native_resource_files':len(binaries),'native_libraries':len(native),'resource_table_unchanged':True,'all_assets_including_dex_profiles_identical':inventory(z,asset_prefix)==inventory(old_zip,asset_prefix)}

def main():
    apk,aab=artifact('apk'),artifact('aab')
    check(read(S/'build-short/gradle.receipt.json')['exit_code']==0,'Gradle not completed')
    result={'apk':compare(prior,apk,True),'aab':compare(baseline_aab,aab,False)}
    common=Path(cfg['gradle_user_home'])/'caches/modules-2/files-2.1'
    proto,=(common/'com.android.tools.build/aapt2-proto').glob('8.13.0-*/*/aapt2-proto-*.jar')
    protobuf,=(common/'com.google.protobuf/protobuf-java/3.25.5').glob('*/*.jar')
    java=tools['java']
    reader=[java,'-Djava.io.tmpdir='+str(S/'tmp'),'-Duser.home='+str(S/'home'),'-cp',os.pathsep.join(map(str,[proto,protobuf])),str(S/'BundleIdentity.java')]
    commands={
        'apk_version':[tools['aapt'],'dump','badging',str(apk)],
        'apk_sign':[java,'-jar',tools['apksigner_jar'],'verify','--verbose','--print-certs',str(apk)],
        'prior_sign':[java,'-jar',tools['apksigner_jar'],'verify','--print-certs',str(prior)],
        'aab_sign':[tools['jarsigner'],'-J-Duser.language=en','-J-Duser.country=US','-verify','-verbose',str(aab)],
        'aab_cert':[tools['keytool'],'-J-Duser.language=en','-J-Duser.country=US','-printcert','-jarfile',str(aab)],
        'aab_prior_identity':reader+[str(baseline_aab)],
        'aab_identity':reader+[str(aab)]}
    # A new audit directory records each audit independently from the build.
    audit=S/('audit-'+uuid.uuid4().hex[:8])
    audit.mkdir()
    logs={}
    for name,cmd in commands.items():
        r=collect(cmd,cwd=S,env=environment(),label=name,attempt=audit)
        check(r['exit_code']==0 and r['filtered_lines']==0,'Audit failed: '+name)
        logs[name]=Path(r['log']['path']).read_text(encoding='utf8')
    check(re.search(r"(?m)^package: name='br\.ia\.IALD' versionCode='45' versionName='5\.0'",logs['apk_version']),'APK package identity mismatch')
    check(logs['aab_prior_identity'].strip()=='br.ia.IALD 4.1 44' and logs['aab_identity'].strip()=='br.ia.IALD 5.0 45','Bundle manifest identity mismatch')
    proof=logs['aab_sign'].lower()
    check('jar verified.' in proof and 'unsigned entries' not in proof and 'jar is unsigned' not in proof and re.search(r'^\s*s[mki? ]*\s+\d+\s+',proof,re.M),'AAB signature not verified')
    def signer(log):
        s,=re.findall(r'certificate SHA-256 digest:\s*([0-9a-fA-F]{64})',log)
        return s.lower()
    aab_cert,=re.findall(r'SHA256:\s*([0-9a-fA-F:]+)',logs['aab_cert'])
    cert=signer(logs['apk_sign'])
    check(cert==signer(logs['prior_sign'])==aab_cert.replace(':','').lower(),'Unexpected signing certificate')
    report(S/'AUDIT.json',{'status':'PASS','package':'br.ia.IALD','versionName':'5.0','versionCode':45,'apk':file_info(apk),'aab':file_info(aab),'signer_sha256':cert,'signer_matches_previous':True,'manifests_verified':['apk','aab'],'resources':result,'build_receipt':file_info(S/'build-short/gradle.receipt.json'),'logs':str(audit)})
    print('AUDIT_OK',result)

if __name__=='__main__':
    main()
