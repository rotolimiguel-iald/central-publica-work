"""Prepare a public delta, without importing application modules or reading account files."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_pins import (HERE, W, WORK, PKG, BASE, TOOLS, APP, OLD, RC, STAGE, PILOT, OWNER, REQUEST,
                        read, sha, pin, pretty, save, package, previous, require)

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
    pilot = replace(pilot, "('v417_'+link", "('v418_'+link")
    pilot = replace(pilot, "if catalog.digest(raw)!=link['sha256']:",
                    "if link['sha256']!=catalog.MANIFEST or catalog.digest(raw)!=link['sha256']:")
    pilot = replace(pilot,"if pilot is True and snapshot.identity['release']=='v417':",
                    "if pilot is True and snapshot.identity['release']=='v418' and snapshot.manifest_sha256==catalog.MANIFEST:")
    catalog = replace(catalog, 'TOPICS=(', "MANIFEST="+repr(identity['manifest_sha256'])+"\nTOPICS=(")
    for description in ('resíduo em zero e partição','a contagem de falsos','a regra de Boole',
                        'derivada e polinômio','o alcance da cota'):
        catalog = replace(catalog,"'Candidato sobre "+description+".'",
                          "'Tema da fonte indicada pela camada — "+description+".'")
    catalog = replace(catalog, " ('PiDescidaPinada',",
                      " ('AFronteiraNaLinguaClassica','Decisão com leitor fornecido e limite da construção do leitor.'),\n ('PiDescidaPinada',")
    catalog = replace(catalog, 'Na v417 a cota polinomial uniforme do leitor na máquina de fita com apenas a fórmula permanece aberta.',
                      'Na v418 o leitor fornecido e o caso 2-SAT têm resultados próprios. [OPEN] Construir um leitor polinomial uniforme na máquina de fita só com a fórmula geral.')
    catalog = replace(catalog,'PR é candidato, terceiros são importados.', 'PR arquivado é candidato, terceiros são importados.')
    catalog = replace(catalog,"if digest(raw)!=config['sha256']:",
                      "if (len(raw)!=config['bytes'] or digest(raw)!=config['sha256'] or\n        name!='pins_'+config['sha256'][:16]+'.json.gz'):")
    catalog = replace(catalog,"if (snapshot.manifest_sha256!=data['manifest'] or",
"""if (snapshot.manifest_sha256!=data['manifest'] or data['manifest']!=MANIFEST or
        data['release']!='v418_'+MANIFEST[:16] or data['identity']['release']!='v418' or
        dict(snapshot.identity) not in (data['identity'],dict(data['identity'],manifest_sha256=MANIFEST)) or
        any(config[k]!=data[k] for k in ('manifest','pr','counts')) or
        config['program']!=data['identity']['source_sha256'] or""")
    catalog = replace(catalog,"item['unit'],item['sha256']", "item['unit'],item['sha256'],item['layer']")
    catalog = replace(catalog,"data['pins'][r[-1]]['sha256']) not in used",
                      "data['pins'][r[-1]]['sha256'],data['pins'][r[-1]]['layer']) not in used")
    for key, raw in zip(MODULES,(pilot,catalog)):
        compile(raw,key,'exec')
        save(HERE/'baseline'/key,(APP/key).read_bytes())
        save(STAGE/key,raw)


def build():
    manifest=pin(PKG/'release.json')
    rel=read(PKG/'release.json')
    old_science=pin(BASE/'historical_catalog.json')
    require(old_science==read(W/'BASELINE.json')['catalogo']['sha256'] and
            pin(APP/'iald_nucleo_fixo.json') in (old_science,pin(BASE/'next_catalog.json')), 'catalog baseline')
    identity = dict(rel['identity'],manifest_sha256=manifest)
    index = read(HERE/'INDEX.json')
    catalog = read(HERE/'CATALOG.json')
    base, old, _ = previous()
    delivery = read(W/'builder/INTEGRAL_DELIVERY.json')
    require(identity==index['identity']==delivery['identity'] and index['previous_catalog']==old
            and catalog['manifest']==manifest and catalog['program']==identity['source_sha256']
            and index['public_catalog_sha256']==pin(HERE/'CATALOG.json')
            and index['builder_sha256']==pin(HERE/'build_pins.py'), 'index')
    preserved = {}
    for folder in (WALLET,RAM):
        doc, receipt = read(folder/'PLAN.json'),read(folder/'INSTALLED.json')
        require(receipt['plan_sha256']==pin(folder/'PLAN.json') and receipt['matched'] is True
                and receipt['receipt']['status']=='PASS' and doc['installer']==pin(folder/'wallet_install.py')
                and doc['science_pin']==old_science, 'lineage')
        for row in doc['rows']:
            key = row['key']
            if key in base:
                require(base[key]['after']==row['before'], 'lineage gap')
            base[key] = row
    require(base.pop(OWNER)['after']==index['previous_owner_sha256'], 'owner metadata')
    for key, row in base.items():
        require(not key.startswith('.') or key==PILOT+old['file'], 'unexpected data')
        require(pin(APP/key)==row['after'], 'drift '+key)
        if key not in MODULES:
            preserved[key] = row['after']
    for row in read(W/'PRESERVATION_BASELINE.json'):
        key = Path(row['path']).relative_to(APP).as_posix()
        require(key.startswith(('iald_','app/')) and key.endswith(('.py','.js','.css','.html'))
                and '..' not in key and key not in MODULES, 'preservation')
        require(pin(APP/key)==row['sha256']==preserved.get(key,row['sha256']), 'baseline')
        preserved[key]=row['sha256']
    for key in ['iald_r2_chat.py','iald_r2_admin.py']:
        preserved[key]=pin(APP/key)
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
    require(replace((APP/'iald_motores.py').read_bytes(),"R2_RELEASE = 'v417'","R2_RELEASE = 'v418'")==
            (R2/'files/iald_motores.py').read_bytes(), 'R2 notice')
    tools = read(TOOLS/'config.json')['tools']
    for role,item in tools.items():
        path = Path(item['path'])
        require((path==Path('C:/IALD/MEMORIA_IALD/mission_cli.py') if role=='mission' else path.parent==TOOLS)
                and pin(path)==item['sha256'],'continuous tools')
    inputs = [BASE/'install_plan.json',BASE/'next_catalog.json',BASE/'historical_catalog.json',
              PKG/'release.json',W/'CANDIDATE_REFERENCE.json', W/'ORIGINAL.txt', W/'SESSION_REFERENCE.json', W/'BASELINE.json', W/'PRESERVATION_BASELINE.json',
              W/'PUBLICACAO_CONFERIDA.json', W/'builder/INTEGRAL_DELIVERY.json', REQUEST,
              Path(read(W/'BASELINE.json')['handoff']['path']), RC/'PLAN.json', RC/'INSTALLED.json',
              WALLET/'PLAN.json', WALLET/'INSTALLED.json', RAM/'PLAN.json', RAM/'INSTALLED.json',
              TOOLS/'config.json', TOOLS/'continuous_update_plan.py', TOOLS/'continuous_update_transaction.py',
              HERE/'CATALOG.json', HERE/'INDEX.json', HERE/'prepare.py', HERE/'build_pins.py',
              R2/'PLAN.json', R2/'DELIVERY.json', *(Path(item['path']) for item in tools.values())]
    plan = dict(schema='iald.pilot-delta.v418.1',unit='F9.APP_V418_20261217',identity=identity,
                target_name=index['release'],previous_science_sha256=old_science,
                science_sha256=pin(BASE/'next_catalog.json'),science_plan_sha256=pin(BASE/'install_plan.json'),
                rows=rows,owner_patch=dict(key=OWNER,before=index['previous_owner_sha256'],old=old,new=catalog),
                installer_sha256=pin(HERE/'install.py'),r2_plan_sha256=pin(R2/'PLAN.json'),
                engine_sha256=pin(ENGINE),preserved=preserved,inputs={str(path):pin(path) for path in inputs})
    save(HERE/'PLAN.json',pretty(plan))
    print('PLAN',pin(HERE/'PLAN.json'),len(rows),len(preserved))


if __name__=='__main__':
    build()
