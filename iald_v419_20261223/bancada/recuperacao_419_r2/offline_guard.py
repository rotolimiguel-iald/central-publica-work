"""Test-only tripwire. Install before importing the candidate. No real network probes."""
import sys
if sys.flags.optimize or not (sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode):
    raise SystemExit('Require -I -B -X utf8')
events=[]
opens=[]
phase='bootstrap'
strict=False
def block(event):
    events.append((phase,event))
    raise RuntimeError('OFFLINE_GUARD:'+event)
def audit(event,args):
    if event.startswith(('socket.','_socket.','http.client.','urllib.','ftplib.','smtplib.','telnetlib.','winreg.ConnectRegistry')):
        block(event)
    if event in ('subprocess.Popen','_winapi.CreateProcess','os.system','os.startfile','os.exec','os.spawn','ctypes.dlopen') and strict:
        block(event)
    if event=='open' and isinstance(args[0],str):
        path=args[0].replace('/','\\').lower()
        if path.startswith('\\\\'):block('UNC_OPEN')
        if strict:
            if args[2] & WRITE_MASK:block('FILE_WRITE')
            if path.startswith(libroot):return
            if path.startswith(here):
                name=path[len(here):]
                if name=='lock.json' or name.startswith('fixture\\'):
                    opens.append(name)
                    return
                if name=='sincronizar_bancada.py':return
            block('EXTERNAL_FILE')
    if strict and event in ('os.remove','os.rename','os.mkdir','os.rmdir','os.link','os.symlink','os.truncate','os.chmod'):
        block(event)
    if event=='exec' and args[0].co_filename.lower().replace('/','\\').split('\\')[-1] in ('um.py','v419_um_py','v418_um_py'):
        block('PROGRAM_EXEC')
sys.addaudithook(audit)
import socket, _socket, os, json
from pathlib import Path
WRITE_MASK=os.O_WRONLY|os.O_RDWR|os.O_APPEND|os.O_TRUNC|os.O_CREAT
root=Path(__file__).resolve().parent
here=str(root).lower()+'\\'
libroot=str(Path(sys.base_prefix).resolve()).lower()+'\\'
def deny(label):
    def stopped(*a,**k):return block(label)
    return stopped
wrapped=[]
for module in (socket,_socket):
    for func in ('gethostname','getfqdn','gethostbyname','gethostbyname_ex','gethostbyaddr','getaddrinfo','getnameinfo','create_connection','create_server','socketpair'):
        if hasattr(module,func):
            label=module.__name__+'.'+func
            setattr(module,func,deny(label))
            wrapped.append(label)
def control():
    global phase
    phase='test_guard_only'
    assert not events
    # The two functions were already replaced. Simulated audit events do not create any socket.
    for label,probe in [('socket.gethostname',socket.gethostname),('socket.getfqdn',socket.getfqdn),
                        ('socket.getaddrinfo',socket.getaddrinfo),('socket.__new__',lambda:sys.audit('socket.__new__')),
                        ('socket.connect',lambda:sys.audit('socket.connect'))]:
        try:probe()
        except RuntimeError as e:assert str(e)=='OFFLINE_GUARD:'+label
        else:raise AssertionError(label)
    assert len(events)==5
    history=list(events)
    events.clear()
    phase='reader_import'
    return history
def cli():
    global strict,phase
    assert not events
    target=root/'sincronizar_bancada.py'
    sys.argv[0]=str(target)
    phase='reader_cli'
    strict=True
    status=None
    try:
        env=dict(__name__='__main__',__file__=str(target),__package__=None,__spec__=None)
        exec(compile(target.read_bytes(),str(target),'exec'),env)
    except SystemExit as exc:status=exc.code
    finally:strict=False
    index=json.loads((root/'LOCK.json').read_bytes())
    expected={'lock.json'}|{'fixture\\'+k.lower() for k in index}
    assert not events and status in (0,2)
    assert (set(opens)==expected and len(opens)==len(expected)) if status==0 else not opens
    print(json.dumps(dict(status=status,attempts=events,reads=len(opens),allowed_files_only=True)),file=sys.stderr)
    raise SystemExit(status)
if __name__=='__main__':cli()
