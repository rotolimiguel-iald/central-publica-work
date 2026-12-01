"""Compose only the three R2 destinations from their current installed bytes."""
import hashlib
import json
import re
from pathlib import Path

D = Path(__file__).resolve().parent
A = Path('C:/IALD/projetos_pyhton/IALD')
NAMES = ('iald_r2_pins.json', 'iald_motores.py', 'iald_r2_chat.py')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    return sha(path.read_bytes())


def read(path):
    return json.loads(path.read_bytes())


def dump(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def write_new(path, raw):
    if path.exists():
        need(path.read_bytes() == raw, f'Existing artifact differs: {path.name}')
        return
    with path.open('xb') as stream:
        stream.write(raw)
    need(pin(path) == sha(raw), 'Incomplete staged file')


def replace(text, old, new):
    need(text.count(old) == 1, f'Unexpected source around {old[:55]}')
    return text.replace(old, new)


def main():
    ref_path = D.parent/'CANDIDATE_REFERENCE.json'
    raw_reference = ref_path.read_bytes()
    ref = json.loads(raw_reference)
    manifest = Path(ref['manifest']['path'])
    need(manifest == Path(ref['directory'])/'package/release.json', 'Candidate path mismatch')
    raw_manifest = manifest.read_bytes()
    cfg = json.loads(raw_manifest)
    identity = dict(cfg['identity'], manifest_sha256=sha(raw_manifest))
    need(identity['manifest_sha256'] == ref['manifest']['sha256'] and
         identity['commit'] == ref['commit'] and identity['release'] == 'v415', 'Wrong candidate')
    report = read(D.parent/'builder/QUALIFIERS.json')
    raw_units = (manifest.parent/cfg['units_file']).read_bytes()
    unit_artifact, = [row for row in cfg['artifacts'] if row['path'] == cfg['units_file']]
    need(sha(raw_units) == unit_artifact['sha256'], 'Unit catalog mismatch')
    units = json.loads(raw_units)
    anchor, = [u for u in units if u['document_id'] == 'um_forma_canonica_integral'
               and u['text'].startswith('## A cadeia canônica (do Um à massa)')]
    by_id = {u['id']: u for u in units}
    panel = by_id[report['current_panel']]
    qual = by_id[report['section']['unit_id']]
    need(qual['sha256'] == report['section']['sha256'] and report['section'] in panel['related_sources']
         and report['gate'] in panel['text'] and 'v415' in panel['text'], 'Unbound science roles')
    need(len(re.findall(r'(?m)^[1-7]\. ', qual['text'])) == 7 and
         len(re.findall(r'(?m)^- ', qual['text'].split('**O que o teste não decide')[1])) == 5,
         'Incomplete H0DN conditions')
    roles = {}
    for name, unit in [('anchor', anchor), ('panel', panel), ('qualifiers', qual)]:
        need(sha(unit['text'].encode()) == unit['sha256'], 'Unit content mismatch')
        roles[name] = {key:unit[key] for key in ('id','sha256')}
    raw = {name:(A/name).read_bytes() for name in NAMES}
    pins = json.loads(raw[NAMES[0]])
    del pins['science_manifest_sha256']
    pins.update(science_identity=identity, science_units=roles)
    motors = raw[NAMES[1]].decode()
    motors = replace(motors, "R2_NOTICE = 'Teste", "R2_RELEASE = 'v415'\nR2_CONSENT_VERSION = 2\nR2_NOTICE = f'Teste")
    motors = replace(motors, 'pinados da ciência v413.', 'pinados da ciência {R2_RELEASE}.')
    motors = replace(motors, '"consentimento_teste_r2_v413"', 'f"consentimento_teste_r2_{R2_RELEASE}"')
    motors = replace(motors, '== R2:\n        return 1', '== R2:\n        return R2_CONSENT_VERSION')
    motors = replace(motors, '    c = (registro or {}).get(CAMPO_CONSENTIMENTO[motor])',
        '''    c = (registro or {}).get(CAMPO_CONSENTIMENTO[motor])
    if motor == R2:
        return (isinstance(c, dict) and c.get("provedor") == R2
                and type(c.get("versao")) is int and c["versao"] == R2_CONSENT_VERSION)''')
    chat = raw[NAMES[2]].decode()
    chat = replace(chat, 'import iald_native_memory as native',
                   'import iald_native_memory as native\nfrom iald_motores import R2_RELEASE')
    chat = replace(chat, "DETAIL = 'PUB011", "DETAIL = f'PUB011")
    chat = replace(chat, 'ciência v413 por trechos', 'ciência {R2_RELEASE} por trechos')
    start = chat.index("ANCHOR = '")
    end = chat.index('\n\n', start)
    chat = chat[:start] + """SCIENCE = PINS['science_identity']
UNITS = PINS['science_units']
ANCHOR, PANEL, QUALIFIERS = (UNITS[role]['id'] for role in ('anchor', 'panel', 'qualifiers'))
UNIT_HASHES = {unit['id']: unit['sha256'] for unit in UNITS.values()}""" + chat[end:]
    chat = replace(chat, "if identity['release'] != 'v413' or identity['manifest_sha256'] != PINS['science_manifest_sha256']:",
                   "if identity != SCIENCE or identity['release'] != R2_RELEASE:")
    chat = replace(chat, "'O pacote ativo ainda não corresponde à v413 pinada para este teste.'",
                   "f'O pacote ativo diverge da ciência {R2_RELEASE} pinada para este teste.'")
    chat = replace(chat, "if not row['whole_unit'] or digest(row['text']) != row['sha256']:",
                   """if (row['id'] != unit_id or row['identity'] != identity or not row['whole_unit']
                or digest(row['text']) != row['sha256']
                or (unit_id in UNIT_HASHES and row['sha256'] != UNIT_HASHES[unit_id])):""")
    chat = replace(chat, "prompt = ('IALD Nativa R2", "prompt = (f'IALD Nativa R2")
    chat = replace(chat, 'Ciência v413 por recuperação parcial.', 'Ciência {R2_RELEASE} por recuperação parcial.')
    chat = replace(chat, 'o painel e as sete ressalvas juntos', 'o painel, as sete ressalvas e os cinco limites juntos')
    rows = []
    for name, after in zip(NAMES, [dump(pins), motors.encode(), chat.encode()], strict=True):
        dest, stage = A/name, D/'files'/name
        if name.endswith('.py'):
            compile(after, str(stage), 'exec')
        need(pin(dest) == sha(raw[name]), 'Source changed while staging')
        write_new(stage, after)
        rows.append(dict(path=str(dest), source=str(stage), before=sha(raw[name]), after=sha(after)))
    need(pin(ref_path) == sha(raw_reference), 'Parent reference changed')
    need(pin(manifest) == identity['manifest_sha256'], 'Manifest changed')
    write_new(D/'PLAN.json', dump(dict(files=rows, identity=identity, roles=roles,
        candidate_reference=dict(path=str(ref_path), sha256=sha(raw_reference)), manifest=str(manifest))))
    print('PLAN', pin(D/'PLAN.json'))


if __name__ == '__main__':
    main()
