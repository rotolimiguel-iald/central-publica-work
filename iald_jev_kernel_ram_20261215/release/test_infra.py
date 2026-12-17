"""Offline contract tests. SELECT-only synthetic rows, no application, no process controls."""
import hashlib, json, runpy, sys
from pathlib import Path
from contextlib import closing
import sqlite3
here=Path(__file__).resolve().parent
m=runpy.run_path(str(here/'wallet_install.py'))
passed=[]
def ok(label,valid):
    if not valid: raise AssertionError(label)
    passed.append(label)
def refuse(label,fn,code):
    try: fn()
    except RuntimeError as exc:
        ok(label,str(exc)==code)
    else: raise AssertionError(label)
class Data:
    # CTEs exist for the duration of a single SELECT. No DDL or DML.
    def __init__(self,db):
        self.db=db
        self.status=dict(tasks='completed',calls='settled',jobs='completed')
        self.balance=8
        self.bindings={}
    def execute(self,sql,args=()):
        assert sql.startswith('SELECT ')
        if 'sqlite_schema' in sql:return self.db.execute("SELECT 'table'")
        if 'count(*) FROM wallet_meta' in sql:return self.db.execute('SELECT 1')
        if 'EXISTS' in sql:
            table=sql.split('FROM ')[1].split()[0]
            return self.db.execute('WITH '+table+'(status) AS (VALUES (?)) '+sql,(self.status[table],))
        fields,table=sql[7:].split(' FROM ')
        cols=fields.split(',')
        table=table.split()[0]
        row=[self.balance if k=='balance' else self.bindings.get(k,1) for k in cols]
        return self.db.execute('WITH '+table+'(rowid,'+fields+') AS (VALUES (1,'+','.join('?' for _ in cols)+')) '+sql,row)
with closing(sqlite3.connect(':memory:')) as sql:
    sql.execute('PRAGMA query_only=ON')
    data=Data(sql)
    def snap():
        h=hashlib.sha256()
        m['wallet'](h,data)
        m['reservations'](h,data)
        return h.hexdigest()
    before=snap()
    ok('stable digest',before==snap())
    data.balance+=1
    refuse('balance change',lambda:m['unchanged'](before,snap()),'FINANCIAL_CHANGE')
    for table,state,code in [('tasks','active','TASK_PENDING'),('calls','pending','CALL_PENDING'),('calls','unknown','CALL_PENDING')]:
        orig=data.status[table]; data.status[table]=state
        refuse(state,snap,code)
        data.status[table]=orig
    data.balance-=1
    ok('digest restored',snap()==before)
    for key in ('quota_key','group_name'):
        data.bindings[key]='alternate'
        refuse(key+' drift',lambda:m['unchanged'](before,snap()),'FINANCIAL_CHANGE')
        data.bindings.clear()
    ok('matched summary',m['comparison'](before,snap())['matched'])
    ok('mismatched summary',not m['comparison'](before,'f'*64)['matched'])
    refuse('empty digest',lambda:m['unchanged']('',''),'INVALID_DIGEST')
    def reserve():
        m['reservations'](hashlib.sha256(),data)
    for status in ['reserved','unknown','SETTLED','',None]:
        data.status['calls']=status
        refuse('reservation '+repr(status),reserve,'RESERVATION_PENDING')
    for status in ['settled','estimated_upper_bound','estimated_partial']:
        data.status['calls']=status
        reserve()
        passed.append('accepted reservation '+status)
    for status in ['queued','running','unknown','expired','',None]:
        data.status['jobs']=status
        refuse('job '+repr(status),lambda:m['idle_jobs'](data),'CHAT_BUSY')
    for status in ['completed','failed','cancelled','interrupted']:
        data.status['jobs']=status
        m['idle_jobs'](data)
        passed.append('accepted job '+status)
    data.status['calls']='settled'
    for status in ['unknown','',None]:
        data.status['tasks']=status
        refuse('task '+repr(status),snap,'TASK_PENDING')
original_path=sys.path[:]
ps=m['load_psutil']()
ok('isolated psutil pinned',sys.flags.isolated and sys.path==original_path and hasattr(ps,'Process'))
class Intent:
    name='recovery_synthetic.intent.json'
    def iterdir(self):return iter([self])
    def match(self,pattern):return True
    def with_name(self,name):return self
    def is_file(self):return False
safe=m['intents'].__globals__['safe']
try:
    m['intents'].__globals__['safe']=lambda path:path
    refuse('unfinished recovery',lambda:m['intents'](Intent()),'RECOVERY_PENDING')
finally:
    m['intents'].__globals__['safe']=safe
# Use only synthetic input files. Never call deploy or open a runtime ledger.
import tempfile, types
from unittest.mock import patch
app=m['APP']
prior=m['reference']()
parent=json.loads(m['raw'](m['PARENT']/'PLAN.json'))
done=json.loads(m['raw'](m['PARENT']/'INSTALLED.json'))
rc14=json.loads(m['raw'](m['REFERENCE']))
rows={r['key']:r['after'] for r in prior['rows']}
ok('pinned parent composition',all(rows[r['key']]==r['after'] for r in parent['rows']))
ok('installed source hashes',all(m['pin'](app/k)==rows[k] for k in m['ALLOWED']|m['PARENT_KEYS']))
ok('preload allowance',m['STARTUP_TIMEOUT']>=200)
refuse('no financial match',lambda:m['merge_baseline'](rc14,parent,dict(done,matched=False)),'PARENT_ACCOUNTING')
refuse('wrong parent',lambda:m['merge_baseline'](rc14,parent,dict(done,plan_sha256='0'*64)),'PARENT_NOT_INSTALLED')
changed=json.loads(json.dumps(parent))
next(r for r in changed['rows'] if r['key']=='iald_science_snapshot.py')['before']='0'*64
refuse('broken chain',lambda:m['merge_baseline'](rc14,changed,done),'BASELINE_GAP')
entry=done['receipt']['registration']
file=Path(entry['path'])
need=m['need']
need(file.parent==app/'.iald_runtime/pilot' and file.match('startup_'+str(entry['pid'])+'_*.json'),'HISTORICAL_PATH')
historic=json.loads(m['checked'](file,entry['sha256']))
m['verify_registration'](historic,entry['pid'],prior['rows'])
passed.append('historical R4 registration')
# Compile only the file transaction helper. No process controls or service probes.
tx={'__file__':str(m['TX']),'__name__':'fixture_engine'}
exec(compile(m['checked'](m['TX'],m['PINS']['install.py']),str(m['TX']),'exec'),tx)
ok('engine path and pins',tx['A']==app and tx['UPDATE']==m['UPDATE'] and
   all(callable(tx[k]) for k in ('apply_frozen','restore','check_science')))
verify=m['_load_live_verifier'](prior)
with tempfile.TemporaryDirectory(dir=here,prefix='synthetic_') as temp:
    root=Path(temp)
    fake=root/'app_root'
    stage=root/'stage'
    fake.mkdir()
    stage.mkdir()
    allowed=m['ALLOWED']
    original=b'VERSION = 1\r\n'
    new=b'VERSION = 2\n'
    for name in allowed:
        (fake/name).write_bytes(original)
        (stage/name).write_bytes(new if name!='iald_retrieval.py' else original)
    base=dict(prior,rows=[dict(r,after=m['digest'](original)) if r['key'] in allowed else r for r in prior['rows']])
    gl=m['validate'].__globals__
    with patch.dict(gl,APP=fake,STAGE=stage,reference=lambda:base):
        plan=m['build']()
        items,_=m['validate'](plan)
        ok('omit unchanged optional module',len(items)==3 and 'iald_retrieval.py' not in [r['key'] for r in plan['rows']])
        refuse('edited plan',lambda:m['validate'](dict(plan,rows=[])),'CHANGED_DELTA')
        (stage/'iald_retrieval.py').write_bytes(new)
        ok('optional retrieval included',len(m['build']()['rows'])==4)
        (stage/'iald_retrieval.py').unlink()
        extra=stage/'iald_wallet_routes.py'
        extra.write_bytes(new)
        refuse('wallet excluded',m['build'],'UNAPPROVED_TARGET')
        extra.unlink()
        (fake/'iald_web_server.py').write_bytes(b'VERSION = 9')
        refuse('baseline drift',m['build'],'BASELINE_DRIFT')
        (fake/'iald_web_server.py').write_bytes(original)
        tag=tx['stamp']()
        copies=tx['backups_for'](items,tag)
        probes=[]
        def frozen():
            probes.append(True)
        tx['apply_frozen'](items,copies,tag,frozen)
        ok('byte backups',all(path.read_bytes()==original for path in copies.values()) and len(probes)>3)
        _,active=m['validate'](plan,True)
        ok('byte swaps',all(d.read_bytes()==new for d,_,_,_ in items))
        pid=12345
        folder=fake/'.iald_runtime/pilot'
        folder.mkdir(parents=True)
        path=folder/('startup_'+str(pid)+'_1.json')
        expected={r['key']:r['after'] for r in active['rows']}
        registration=dict(historic,pid=pid,pins={name:expected[name] for name in m['R4_KEYS']})
        path.write_text(json.dumps(registration),encoding='utf8')
        def local_proof(receipt,release):
            verify.__globals__['check_root'](fake,receipt,release)
            return True
        with patch.object(ps,'Process',lambda number:types.SimpleNamespace(create_time=lambda:path.stat().st_mtime)):
            receipt=dict(new_web_pid=pid)
            m['_registration'](receipt,active,local_proof)
            ok('R4 new child and merged pins',receipt['verified_by']==m['pin'](m['VERIFY']))
            refuse('reused registration',lambda:m['_registration'](receipt,active,local_proof),'Fresh proof required')
            registration['pins']['iald_science_snapshot.py']='0'*64
            path.write_text(json.dumps(registration),encoding='utf8')
            refuse('R4 stale pin',lambda:m['_registration'](dict(new_web_pid=pid),active,local_proof),'New web activation not proved')
        tx['restore'](items,copies,frozen)
        m['validate'](plan)
        ok('rollback bytes',all(d.read_bytes()==original for d,_,_,_ in items))
        # Interrupt after a first swap. Recovery cannot overwrite foreign modifications.
        tx['swap'](items[0][1],items[0][0],items[0][2],items[0][3],'partial',frozen)
        items[1][0].write_bytes(b'foreign')
        refuse('foreign edit',lambda:tx['restore'](items,copies,frozen),'Third-party change: recovery held')
        items[1][0].write_bytes(original)
        tx['restore'](items,copies,frozen)
        ok('partial swap recovery',all(d.read_bytes()==original for d,_,_,_ in items))
print(json.dumps(dict(result='PASS',checks=passed,sha256=m['pin'](here/'wallet_install.py'),
                      dependencies=m['PINS'],lineage=m['LINEAGE'],timeout=m['STARTUP_TIMEOUT'],
                      psutil=ps.__version__,isolated=bool(sys.flags.isolated),real_deployment=False,
                      live_startup=False,services=False,fixtures_only=True),indent=2))
