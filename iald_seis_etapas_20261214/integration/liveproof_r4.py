import hashlib,os,json,time
from pathlib import Path
def check_root(root,receipt,plan):
    folder=root/'.iald_runtime/pilot'
    bykey={row['key']:row['after'] for row in plan['rows']}
    needed=['iald_web_server.py','iald_pilot.py','.iald_runtime/pilot/owner.json','iald_auto_router.py',
            'iald_pilot_wire.py','iald_task_verification.py','iald_science_snapshot.py']
    proc=receipt['new_web_pid']
    import psutil
    born=psutil.Process(proc).create_time()
    files=list(folder.glob('startup_'+str(proc)+'_*.json'))
    candidates=[f for f in files if f.stat().st_mtime>=born-1]
    if len(candidates)!=1:raise RuntimeError('No unique startup receipt for new web process')
    raw=candidates[0].read_bytes()
    state=json.loads(raw)
    if (state['pid']!=proc or state['schema']!='iald-pilot-live-1' or
            state['routes']!={'/api/iald/pilot':'GET','/api/iald/pilot/pins':'POST'} or
            state['pins']!={k:bykey[k] for k in needed}):
        raise RuntimeError('New web activation not proved')
    receipt['registration']={'path':str(candidates[0]),'sha256':hashlib.sha256(raw).hexdigest(),'pid':proc}
def verify_live(receipt,plan):
    check_root(Path('C:/IALD/projetos_pyhton/IALD'),receipt,plan)
    return True
