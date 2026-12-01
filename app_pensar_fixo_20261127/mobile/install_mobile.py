import os, ctypes
from ctypes import wintypes
from prepare_mobile import *

def replace_saved(target, replacement, prior):
    require(os.name=='nt' and replacement.is_file() and not prior.exists(),'Replacement precondition')
    fn=ctypes.WinDLL('kernel32',use_last_error=True).ReplaceFileW
    fn.argtypes=[wintypes.LPCWSTR]*3+[wintypes.DWORD,wintypes.LPVOID,wintypes.LPVOID]
    fn.restype=wintypes.BOOL
    if not fn(str(target),str(replacement),str(prior),0,None,None):
        raise ctypes.WinError(ctypes.get_last_error())

def apply_rows(rows, attempt):
    attempt.mkdir(parents=True,exist_ok=False)
    applied=[]
    report(attempt/'INTENT.json',{'files':[{k:r[k] for k in ('name','old','new')} for r in rows]})
    try:
        for i,r in enumerate(rows):
            target=Path(r['target'])
            require(sha(target.read_bytes())==r['old'] and sha(Path(r['backup']).read_bytes())==r['old'],'CAS conflict before replacement: '+r['name'])
            replacement=attempt/(str(i)+'.new')
            saved=attempt/(str(i)+'.previous')
            new=Path(r['source']).read_bytes()
            require(sha(new)==r['new'],'Source drift')
            put(replacement,new)
            replace_saved(target,replacement,saved)
            applied.append((r,target,saved))
            require(sha(saved.read_bytes())==r['old'] and sha(target.read_bytes())==r['new'],'Concurrent edit at replacement')
        require(all(sha(t.read_bytes())==r['new'] for r,t,_ in applied),'Concurrent edit after replacement')
    except BaseException:
        held=[]
        for i,(r,target,saved) in enumerate(reversed(applied)):
            try:
                require(sha(target.read_bytes())==r['new'],'Concurrent edit retained')
                restored=saved.read_bytes()
                rollback=attempt/(str(i)+'.restore')
                put(rollback,restored)
                replace_saved(target,rollback,attempt/(str(i)+'.replaced'))
                require(target.read_bytes()==restored,'Rollback verification')
            except Exception:
                held.append(r['name'])
        report(attempt/'INTERRUPTED.json',{'applied_before_failure':len(applied),'requires_reconciliation':held,'backup_directory':str(attempt)})
        raise
    report(attempt/'INSTALLED.json',{'files':[{ 'target':str(t),'raw_sha256':sha(t.read_bytes()),'prior_backup':str(s),'prior_sha256':sha(s.read_bytes())} for r,t,s in applied]})

