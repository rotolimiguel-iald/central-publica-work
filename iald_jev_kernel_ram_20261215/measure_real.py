from pathlib import Path
import json,hashlib,sqlite3,datetime,sys
a=Path('C:/IALD/projetos_pyhton/IALD')
base=Path('C:/IALD/Central de Patentes/work')
prior=base/'iald_carteira_jev_20261215'
g=Path(__file__).resolve().parent
def rd(f):return json.loads(f.read_bytes())
import sqlite3
rt=a/'.iald_runtime'
def sql(name,statement,*args):
 with sqlite3.connect((rt/name).as_uri()+'?mode=ro',uri=True) as db:
  db.execute("PRAGMA query_only=ON")
  return db.execute(statement,args).fetchall()
pilot='pilot/telemetry.sqlite';jobs='chat_jobs/jobs.sqlite3';wall='monthly_wallet/wallet.sqlite3'
owner=hashlib.sha256(b'iald-chat-job:luiz').hexdigest()
t0=Path(rd(prior/'release/INSTALLED.json')['receipt']['registration']['path']).stat().st_mtime
def iso(t):
 return datetime.datetime.fromtimestamp(t,datetime.timezone.utc).isoformat()

def locate(prompt,since):
    req=hashlib.sha256(prompt.encode('utf8')).hexdigest()
    refs=[]
    for f in (rt/'app_routing').glob('*.json'):
        if f.stat().st_mtime < since: continue
        r=rd(f)
        if r.get('request_sha256')==req and r.get('role')=='manager':refs.append((f,r))
    if len(refs)!=1:raise ValueError('Matching manager receipts: '+str(len(refs)))
    f,r=refs[0]
    dt=lambda iso:datetime.datetime.fromisoformat(iso).timestamp()
    job_clock=dt(r['utc'])
    hits=[]
    for row in sql(jobs,'SELECT id,status,created,updated,acknowledged FROM jobs WHERE owner=? AND created>=? AND created<=? AND updated>=?',owner,since,job_clock,job_clock):
        job,status,start,end,ack=row
        cs=sql(wall,'select provider,model,status,created_at,settled_at from calls where task_id=? order by seq',job)
        inside=[c for c in cs if c[0]=='jev' and abs(dt(c[3])-job_clock)<2]
        if len(inside)==1: hits.append((row,cs))
    if len(hits)!=1: raise ValueError('Matching jobs: '+str(len(hits)))
    (job,status,start,end,ack),cs=hits[0]
    mark=r.get('pilot_decision') or {}
    tel=sql(pilot,'select ts,task,model,elapsed,first,result from events where ts between ? and ? and task=? and model=?',int(start)-1,int(end)+1,mark.get('category'),mark.get('model'))
    wt=sql(wall,'select status from tasks where task_id=?',job)
    return dict(scope='Real app, time-correlated pilot events only if unique. No automatic resubmission.',
        request_sha256=req,job_ref=hashlib.sha256(job.encode()).hexdigest(),status=status,ack=bool(ack),
        created_utc=iso(start),elapsed_seconds=round(end-start,4),before_routing_seconds=round(job_clock-start,4),
        route_file_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),elapsed_router_seconds=r.get('elapsed_s'),
        selected=r.get('selected'),proposed=mark.get('suggested'),model=mark.get('model'),
        release=(r.get('science_identity') or {}).get('release'),pilot=mark.get('mode'),
        wallet_task=wt,call_settlement=cs,telemetry=tel if len(tel)==1 else None,
        estimated_first_since_job_s=round((end-start)-(tel[0][3]-tel[0][4])/1000,3) if len(tel)==1 and tel[0][4] is not None else None)
if __name__=='__main__':
    if sys.argv[1]=='control':
        test=rd(base/'iald_seis_etapas_20261214/live/JEV_4_ORBITA.json')['run']
        result=locate(test['prompt'],datetime.datetime.fromisoformat(test['created_utc']).timestamp()-1)
        assert all(result[k]==test[k] for k in ['job_ref','route_file_sha256','selected','status'])
        print('MATCH',result['elapsed_seconds'],result['before_routing_seconds'],result['elapsed_router_seconds'])
    elif sys.argv[1]=='live':
        since=Path(rd(g/'release/INSTALLED.json')['receipt']['registration']['path']).stat().st_mtime
        print(json.dumps(locate((g/'PROBE.txt').read_text(encoding='utf8'),since)))
