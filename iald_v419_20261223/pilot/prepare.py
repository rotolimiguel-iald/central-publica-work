"""Prepare a public delta, without importing application modules or reading account files."""
import sys
import argparse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_pins import (HERE, W, WORK, PKG, BASE, TOOLS, APP, OLD, RC, STAGE, PILOT, OWNER, REQUEST,
                        read, sha, pin, pretty, save, package, previous, require)

import install as installer
R2 = W/'r2'
RAM = WORK/'iald_jev_kernel_ram_20261215/release'
WALLET = WORK/'iald_carteira_jev_20261215/release'
ENGINE = RAM/'wallet_install.py'
MODULES = ('iald_pilot.py','iald_pilot_catalog.py')


def replace(data, old, new):
    require(data.count(old.encode())==1, 'edit anchor: '+old)
    return data.replace(old.encode(),new.encode())


def sources(identity):
    pilot, catalog = ((APP/f).read_bytes() for f in MODULES)
    pilot = replace(pilot,"('v418_'+link","('v419_'+link")
    pilot = replace(pilot,"snapshot.identity['release']=='v418'","snapshot.identity['release']=='v419'")
    prior = read(RC/'PLAN.json')['identity']
    catalog = replace(catalog,'MANIFEST='+repr(prior['manifest_sha256']),
                      'MANIFEST='+repr(identity['manifest_sha256']))
    catalog = replace(catalog,"data['release']!='v418_'","data['release']!='v419_'")
    catalog = replace(catalog,"data['identity']['release']!='v418'","data['identity']['release']!='v419'")
    catalog = replace(catalog,
        'Na v418 o leitor fornecido e o caso 2-SAT têm resultados próprios. [OPEN] Construir um leitor polinomial uniforme na máquina de fita só com a fórmula geral.',
        'Na v419 consulte a seção canônica e as hipóteses da fonte selada. Preserve as ressalvas e cada indicação [OPEN] da fonte.')
    for key, raw in zip(MODULES,(pilot,catalog)):
        compile(raw,key,'exec')
        save(HERE/'baseline'/key,(APP/key).read_bytes())
        save(STAGE/key,raw)


def build():
    manifest=pin(PKG/'release.json')
    rel=read(PKG/'release.json')
    prev, current, provenance = installer.history()
    old_science=prev['science_sha256']
    require(old_science==pin(APP/'iald_nucleo_fixo.json'), 'catalog baseline')
    verified, _, checked_digest=package()
    require(verified==rel and checked_digest==manifest, 'candidate changed')
    identity = dict(rel['identity'],manifest_sha256=manifest)
    index = read(HERE/'INDEX.json')
    catalog = read(HERE/'CATALOG.json')
    base, old, _ = previous()
    delivery = read(W/'builder/INTEGRAL_DELIVERY.json')
    require(identity==index['identity']==delivery['identity'] and index['previous_catalog']==old
            and catalog['manifest']==manifest and catalog['program']==identity['source_sha256']
            and index['public_catalog_sha256']==pin(HERE/'CATALOG.json')
            and index['builder_sha256']==pin(HERE/'build_pins.py'), 'index')
    require(delivery['r2_roles']==read(BASE/'R2_ROLES.json') and Path(delivery['directory'])==BASE,
            'offline delivery')
    for folder in (WALLET,RAM):
        doc, receipt = read(folder/'PLAN.json'),read(folder/'INSTALLED.json')
        require(receipt['plan_sha256']==pin(folder/'PLAN.json') and receipt['matched'] is True
                and receipt['receipt']['status']=='PASS' and doc['installer']==pin(folder/'wallet_install.py')
                and doc['science_pin']==prev['previous_science_sha256'], 'lineage')
    require(current.pop(OWNER)==index['previous_owner_sha256'], 'owner metadata')
    preserved={}
    for key,expected in current.items():
        require(pin(APP/key)==expected,'drift '+key)
        if key not in MODULES and key not in installer.R2_KEYS:
            preserved[key]=expected
    sources(identity)
    rows = []
    def add(key,path,before):
        rows.append(dict(key=key,source=str(path),before=before,after=pin(path),size=path.stat().st_size))
    new = PILOT+catalog['file']
    require(not (APP/new).exists() and pin(STAGE/new)==catalog['sha256'], 'catalog conflict')
    add(new,STAGE/new,None)
    for key in MODULES:
        require(pin(HERE/'baseline'/key)==base[key]['after'], 'source changed')
        add(key,STAGE/key,base[key]['after'])
    r2 = read(R2/'PLAN.json')
    require(read(R2/'DELIVERY.json')['plan_sha256']==pin(R2/'PLAN.json') and
            r2['identity']==identity and r2['roles']==read(BASE/'R2_ROLES.json') and
            Path(r2['manifest'])==PKG/'release.json' and Path(r2['candidate'])==BASE, 'R2 identity')
    require(len(r2['files'])==2 and {Path(f['path']).name for f in r2['files']}==
            {'iald_r2_pins.json','iald_motores.py'}, 'R2 targets')
    for f in r2['files']:
        key=Path(f['path']).name
        path=R2/'files'/key
        require(Path(f['source'])==path and Path(f['path'])==APP/key and
                pin(APP/key)==f['before'] and pin(path)==f['after'], 'R2 CAS')
        add(key,path,f['before'])
    require(read(R2/'files/iald_r2_pins.json')==read(BASE/'r2/iald_r2_pins.json')==
            dict(read(APP/'iald_r2_pins.json'),science_identity=identity,science_units=r2['roles']), 'R2 pins')
    require(replace((APP/'iald_motores.py').read_bytes(),"R2_RELEASE = 'v418'","R2_RELEASE = 'v419'")==
            (R2/'files/iald_motores.py').read_bytes(), 'R2 notice')
    tools = read(TOOLS/'config.json')['tools']
    for role,item in tools.items():
        path = Path(item['path'])
        require((path==Path('C:/IALD/MEMORIA_IALD/mission_cli.py') if role=='mission' else path.parent==TOOLS)
                and pin(path)==item['sha256'],'continuous tools')
    inputs = [BASE/'candidate.json',BASE/'SESSION_REFERENCE.json',BASE/'R2_ROLES.json',
              BASE/'r2/BASELINE.json',BASE/'r2/iald_r2_pins.json', PKG/'release.json',
              W/'builder/INTEGRAL_STAGING.json',W/'ORIGINAL.txt', W/'SESSION_REFERENCE.json', W/'BASELINE.json', W/'PRESERVATION_BASELINE.json',
              W/'PUBLICACAO_CONFERIDA.json', W/'builder/INTEGRAL_DELIVERY.json', REQUEST,
              Path(read(W/'BASELINE.json')['handoff']['path']), RC/'PLAN.json', RC/'INSTALLED.json',
              WALLET/'PLAN.json', WALLET/'INSTALLED.json', RAM/'PLAN.json', RAM/'INSTALLED.json',
              TOOLS/'config.json', TOOLS/'continuous_update_plan.py', TOOLS/'continuous_update_transaction.py',
              HERE/'CATALOG.json', HERE/'INDEX.json', HERE/'prepare.py', HERE/'build_pins.py',
              R2/'PLAN.json', R2/'DELIVERY.json', *(Path(item['path']) for item in tools.values())]
    inputs += [R2/'prepare.py',R2/'install.py',HERE/'tests/test_offline.py',
               PKG/'kernel_verification.json',PKG/'kernel/kernel_manifest.json',
               *(HERE/'baseline'/k for k in MODULES)]
    hashes={str(path):pin(path) for path in inputs}
    require(all(hashes.get(k,v)==v for k,v in provenance.items()), 'inputs changed')
    plan = dict(schema='iald.pilot-staging.v419.1',unit=installer.UNIT,identity=identity,
                status='OFFLINE_ONLY',target_name=index['release'],previous_science_sha256=old_science,
                rows=rows,owner_patch=dict(key=OWNER,before=index['previous_owner_sha256'],old=old,new=catalog),
                installer_sha256=pin(HERE/'install.py'),r2_plan_sha256=pin(R2/'PLAN.json'),
                engine_sha256=pin(ENGINE),preserved=preserved,inputs={**hashes,**provenance})
    installer.validate_local(plan)
    installer.baseline(plan)
    save(installer.LOCAL,pretty(plan))
    print('OFFLINE_ONLY',pin(installer.LOCAL),len(rows),len(preserved))


def bind_existing_candidate():
    """Future integration only. Read externally prepared artifacts. Never run counts or an install."""
    local=read(installer.LOCAL)
    installer.validate_local(local)
    installer.baseline(local)
    results=HERE/'tests/RESULTS.json'
    report=read(results)
    require(report['status']=='PASS' and report['preparation_sha256']==pin(installer.LOCAL)
            and report['test_sha256']==pin(HERE/'tests/test_offline.py'),'offline verification')
    ref=W/'CANDIDATE_REFERENCE.json'
    needed=[ref,BASE/'install_plan.json',BASE/'next_catalog.json',BASE/'historical_catalog.json',
            BASE/'expected_active.json',BASE/'REVIEW_REQUEST_V419.json']
    require(all(f.is_file() for f in needed),'final scientific artifacts required')
    require(Path(read(ref)['directory'])==BASE and read(ref)['commit']==local['identity']['commit']
            and read(ref)['manifest']['sha256']==local['identity']['manifest_sha256']
            and pin(BASE/'historical_catalog.json')==local['previous_science_sha256'],'final candidate')
    request=read(BASE/'REVIEW_REQUEST_V419.json')
    require(request['identity']==local['identity'] and Path(request['candidate'])==BASE,'final request')
    pins={str(Path(v['path'])):v['sha256'] for v in request['final_pins']}
    require(all(Path(k).resolve(strict=True).is_relative_to(BASE) and pin(Path(k))==v for k,v in pins.items())
            and all(pins[str(f)]==pin(f) for f in needed[1:-1]),'final references')
    for name in ('haiku55','sonnet'):
        native=PKG/'native'/name
        require(all(pins[str(native/k)]==pin(native/k) for k in ('prefix.md','manifest.json')), 'native binding')
    inputs={**local['inputs'],**pins,**{str(f):pin(f) for f in [*needed,results,installer.LOCAL]}}
    final=dict(local,schema='iald.pilot-delta.v419.1',status='REVIEW_PENDING',
               preparation_sha256=pin(installer.LOCAL),inputs=inputs,
               science_sha256=pin(BASE/'next_catalog.json'),science_plan_sha256=pin(BASE/'install_plan.json'))
    installer.validate(final)
    installer.baseline(final)
    save(installer.PLAN,pretty(final))
    print('REVIEW_PENDING',pin(installer.PLAN))


if __name__=='__main__':
    require(sys.flags.isolated and sys.dont_write_bytecode and __debug__, 'isolated Python')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bind-existing-candidate',action='store_true')
    if parser.parse_args().bind_existing_candidate:
        bind_existing_candidate()
    else:
        build()
