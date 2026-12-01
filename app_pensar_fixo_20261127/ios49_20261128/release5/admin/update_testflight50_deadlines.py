"""Prepare from the observed release receipt; apply only a reviewed plan hash on Windows."""
import argparse
import ctypes
import datetime as dt
import hashlib
import json
import msvcrt
import os
import re
import tempfile
from ctypes import wintypes
from pathlib import Path

D = Path(__file__).resolve().parent
TARGET = Path(r'C:\IALD\projetos_pyhton\IALD\iald_deadlines.json')
DISTRIBUTION = D.parent / 'DISTRIBUTION.json'
PLAN = D / 'ADMIN_PLAN.json'
RESULT = D / 'TESTFLIGHT50_INTERNAL_DEADLINES.json'
BUILD = '5.0 (50)'
GROUPS = {
    'IALD Equipe': ('testflight_internal', 'internal'),
    'IALD Piloto': ('testflight_external', 'external'),
}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def strict_json(raw):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            require(key not in value, 'Duplicate JSON member')
            value[key] = item
        return value
    def invalid(_):
        raise ValueError('Invalid JSON number')
    return json.loads(raw, object_pairs_hook=unique, parse_constant=invalid)

def timestamp(value):
    require(isinstance(value, str) and re.fullmatch(
        r'\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}(?::\d{2}(?:\.\d{1,6})?)?(?:Z|[+-]\d{2}:\d{2})', value),
        'Expected an ISO timestamp with a measured offset')
    return dt.datetime.fromisoformat(value)

def observed_groups(raw):
    receipt = strict_json(raw)
    require(isinstance(receipt, dict) and receipt.get('build') == BUILD, 'Wrong release')
    observed = receipt['observed_utc']
    instant = timestamp(observed)
    require(instant.utcoffset() == dt.timedelta(0) and instant <= dt.datetime.now(dt.UTC),
            'Expected a completed UTC observation')
    groups = receipt.get('groups')
    require(isinstance(groups, list) and len(groups) == len(GROUPS), 'Both groups required')
    result = {}
    for group in groups:
        require(isinstance(group, dict), 'Invalid group')
        name = group.get('name')
        require(name in GROUPS and name not in result, 'Wrong or duplicate group')
        require(group.get('type') == GROUPS[name][1] and group.get('build', BUILD) == BUILD
                and group.get('status') == 'Em testes', 'Group is not testing this build')
        require(type(group.get('testers')) is int and group['testers'] >= 0, 'Measured tester count required')
        label = group['expiry_label']
        require(label is None or isinstance(label, str) and label.strip(), 'Invalid expiry label')
        expiry = group['exact_expiry']
        fields = dict(expires_at=None, expiry_label=label, expiry_read_error=None)
        if expiry is None:
            fields.update(expiry_read_status='EXACT_EXPIRY_UNKNOWN_UI_NOT_EXPOSED',
                          expiry_read_error='A observação do grupo não informou data exata.')
        elif isinstance(expiry, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', expiry):
            day = dt.date.fromisoformat(expiry)
            fields.update(reported_expiry_date=day.isoformat(), expiry_read_status='EXACT_DATE_OBSERVED')
            # The admin reader requires a confirmed UTC calendar for date-only alerts.
            if group.get('date_timezone') == 'UTC':
                require(day >= instant.date(), 'Expiration date precedes testing observation')
                fields.update(expires_on=expiry, date_timezone='UTC')
            else:
                fields['expiry_read_error'] = 'Data observada sem fuso UTC confirmado para o alerta.'
        else:
            expiry_time = timestamp(expiry)
            require(expiry_time > instant, 'Expiration precedes testing observation')
            fields.update(expires_at=expiry_time.isoformat(), expiry_read_status='EXACT_EXPIRY_OBSERVED')
        result[name] = dict(fields, status=group['status'], testers=group['testers'])
    return observed, result

def member_span(text,start,wanted):
    decoder=json.JSONDecoder();i=start+1
    while True:
        while text[i].isspace() or text[i]==',':i+=1
        if text[i]=='}':raise KeyError(wanted)
        key,end=decoder.raw_decode(text,i);i=end
        while text[i].isspace():i+=1
        require(text[i]==':','Invalid JSON member');i+=1
        while text[i].isspace():i+=1
        value,end=decoder.raw_decode(text,i)
        if key==wanted:return i,end,value
        i=end


def render(raw, receipt_raw):
    observed, groups = observed_groups(receipt_raw)
    before = strict_json(raw)
    text = raw.decode('utf-8')
    def spans(document):
        root = len(document) - len(document.lstrip())
        start, _, items = member_span(document, root, 'items')
        require(isinstance(items, dict), 'Expected administrative items')
        return {key: member_span(document, start, key) for key, _ in GROUPS.values()}
    def masked(document):
        for a, b, _ in sorted(spans(document).values(), reverse=True):
            document = document[:a] + '<TESTFLIGHT_VALUE>' + document[b:]
        return document.encode('utf-8')
    locations = spans(text)
    replacements = []
    for name, (key, _) in GROUPS.items():
        a, b, old = locations[key]
        require(isinstance(old, dict), 'Expected group metadata')
        build = old.get('build', '')
        version = re.fullmatch(r'\d+(?:\.\d+)+ \((\d+)\)', build)
        require(version and int(version[1]) < 50 and old.get('label') == f'IALD {build} — {name}',
                'Unexpected group baseline or superseding build')
        require(timestamp(old['observed_utc']) <= timestamp(observed), 'Observation predates baseline')
        require(old.get('expires_never') is not True, 'Conflicting permanent-expiry record')
        value = old.copy()
        for field in ('expires_on', 'date_timezone', 'reported_expiry_date'):
            value.pop(field, None)
        value.update(groups[name], build=BUILD, label=f'IALD {BUILD} — {name}', observed_utc=observed,
                     source='Observação do grupo no App Store Connect.',
                     source_reference=dict(path=str(DISTRIBUTION), sha256=digest(receipt_raw), bytes=len(receipt_raw)))
        before['items'][key] = value
        replacements.append((a, b, json.dumps(value, ensure_ascii=False, indent=2)))
    after = text
    for a, b, replacement in sorted(replacements, reverse=True):
        after = after[:a] + replacement + after[b:]
    require(strict_json(after) == before and masked(text) == masked(after),
            'Bytes outside the two authorized TestFlight entries changed')
    return after.encode('utf-8')

def material():
    receipt = DISTRIBUTION.read_bytes()
    observed_groups(receipt)  # Verify the source before opening the administrative file.
    raw = TARGET.read_bytes()
    after = render(raw, receipt)
    plan = dict(build=BUILD, target=str(TARGET), distribution=str(DISTRIBUTION),
                distribution_sha256=digest(receipt), baseline_sha256=digest(raw), after_sha256=digest(after),
                script_sha256=digest(Path(__file__).read_bytes()), keys=[key for key, _ in GROUPS.values()])
    return raw, after, receipt, plan

def prepare():
    _, _, _, plan = material()
    if PLAN.exists():
        require(strict_json(PLAN.read_bytes()) == plan, 'Existing plan differs. Review before proceeding.')
    else:
        new(PLAN, plan)
    return digest(PLAN.read_bytes())

def apply(approved_sha):
    require(not RESULT.exists(), 'Application receipt exists. Reconcile before repeating.')
    frozen = PLAN.read_bytes()
    require(digest(frozen) == approved_sha, 'Reviewed plan hash required')
    raw, after, receipt, plan = material()
    require(plan == strict_json(frozen), 'Source, baseline or writer changed after review')
    backup = TARGET.with_name(TARGET.name + '.bak_' + dt.datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
    with backup.open('xb') as fh:
        fh.write(raw)
        fh.flush()
        os.fsync(fh.fileno())
    def validate_inputs():
        require(backup.read_bytes() == raw and PLAN.read_bytes() == frozen and DISTRIBUTION.read_bytes() == receipt
                and digest(Path(__file__).read_bytes()) == plan['script_sha256'], 'Reviewed inputs changed')
    validate_inputs()
    with tempfile.NamedTemporaryFile(dir=TARGET.parent, prefix=TARGET.name+'.tmp_', delete=False) as tmp:
        staged = Path(tmp.name)
    try:
        staged.write_bytes(after)
        result = dict(plan, status='PASS', plan_sha256=approved_sha, backup=str(backup),
                      only_two_testflight_objects_changed=True, other_bytes_preserved=True)
        commit_pair(staged, raw, after, result, validate_inputs)
    finally:
        staged.unlink(missing_ok=True)
    return str(RESULT)

def new(path,value):
    require(not path.exists(),'Existing receipt/plan; reconcile without overwrite')
    raw=json.dumps(value,ensure_ascii=False,indent=2).encode('utf8')
    temp=path.with_name(path.name+'.tmp_'+str(os.getpid()))
    with temp.open('xb') as out:out.write(raw);out.flush();os.fsync(out.fileno())
    require(temp.read_bytes()==raw and not path.exists(),'Staging receipt CAS failed')
    os.rename(temp,path)
    require(path.read_bytes()==raw,'Staging receipt verification failed')

def commit_pair(temp_path, raw, after, result, validate_inputs):
    """Protect the target comparison and commit the new target and receipt together."""
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    ktm=ctypes.WinDLL('ktmw32',use_last_error=True)
    handle=wintypes.HANDLE; dword=wintypes.DWORD; ptr=ctypes.c_void_p
    def bind(dll,name,returns,*args):
        fn=getattr(dll,name);fn.restype=returns;fn.argtypes=args;return fn
    start=bind(ktm,'CreateTransaction',handle,ptr,ptr,dword,dword,dword,dword,wintypes.LPWSTR)
    open_file=bind(kernel,'CreateFileTransactedW',handle,wintypes.LPCWSTR,dword,dword,ptr,dword,dword,handle,handle,ptr,ptr)
    commit=bind(ktm,'CommitTransaction',wintypes.BOOL,handle)
    rollback=bind(ktm,'RollbackTransaction',wintypes.BOOL,handle)
    close=bind(kernel,'CloseHandle',wintypes.BOOL,handle)
    def valid(h):
        if h==handle(-1).value:raise ctypes.WinError(ctypes.get_last_error())
        return h
    tx=valid(start(None,None,0,0,0,30000,None))
    def stream(path,creation):
        # GENERIC_READ|GENERIC_WRITE, FILE_SHARE_READ; no competing write or rename.
        h=valid(open_file(str(path),0xC0000000,1,None,creation,0x80,None,tx,None,None))
        try:fd=msvcrt.open_osfhandle(h,os.O_BINARY|os.O_RDWR)
        except BaseException:close(h);raise
        return os.fdopen(fd,'r+b',buffering=0)
    committed=False
    try:
        with stream(TARGET,3) as target:  # OPEN_EXISTING
            require(target.read()==raw,'Transactional CAS: administrative baseline changed')
            data=Path(temp_path).read_bytes();require(data==after,'Temporary bytes changed')
            target.seek(0);require(target.write(data)==len(data),'Incomplete transaction write')
            target.truncate();os.fsync(target.fileno())
            target.seek(0);require(target.read()==after,'Transaction target mismatch')
        # The NTFS write conflict remains until commit, including after handle close.
        receipt=json.dumps(result,ensure_ascii=False,indent=2).encode('utf8')
        with stream(RESULT,1) as out:  # CREATE_NEW
            require(out.write(receipt)==len(receipt),'Incomplete receipt')
            os.fsync(out.fileno());out.seek(0);require(out.read()==receipt,'Transaction receipt mismatch')
        validate_inputs()
        if not commit(tx):raise ctypes.WinError(ctypes.get_last_error())
        committed=True
    finally:
        if not committed:rollback(tx)
        close(tx)
    require(RESULT.read_bytes()==receipt and TARGET.read_bytes()==after,'Post-commit verification failed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group(required=True)
    options.add_argument('--prepare', action='store_true')
    options.add_argument('--apply', metavar='REVIEWED_PLAN_SHA256')
    args = parser.parse_args()
    print(prepare() if args.prepare else apply(args.apply))

if __name__ == '__main__':
    main()
