"""Private P10 operator trial with managed rollback on controller exit."""
from pathlib import Path
import sys,hashlib
delivery=Path(__file__).resolve().parent
origin=Path('C:/IALD/Artigo/Treinamento_IALD_Nativa/teste_app_2212')
if hashlib.sha256((origin/'runtime.py').read_bytes()).hexdigest()!='338f59d6c3b39f842c3e214490946f618eb9945b5ce84dd27fd3c4321f1ece94':raise RuntimeError('Runtime changed')
sys.path.insert(0,str(origin))
from runtime import here,root,store,sha,read,check,now,port,listeners,handoff
import sys,os,subprocess,time,json,socket,psutil,urllib.request
from pathlib import Path
sys.path.insert(0,str(root/'integral/retomada_gpu_1912_r2'))
from aguardar_fila import checked_window, sup, await_idle
c=sup.c
def get(path):
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(f'http://127.0.0.1:{port}'+path,timeout=5) as f:
        return json.load(f)
def identity(alias):
    check(get('/props')['model_alias']==alias and [m['id'] for m in get('/v1/models')['data']]==[alias],'Model identity')
    lora=get('/lora-adapters')
    check(len(lora)==1 and lora[0]['scale']==1 and lora[0]['id']==0,'Adapter identity')
def idle():
    slots=get('/slots')
    return len(slots)==1 and slots[0].get('is_processing') is False
def main():
    name=sys.argv[1]
    check(name in ['max01','max02','max03'],'trial name')
    work=delivery/name
    check(sha(delivery/'MAXIMO.txt')=='b16e909ec21fbc17a2bd1eed10c8927f12274caa8eebee25c250842af4ae2666','Context instruction')
    check(sha(here/'gpu01/RUN.json')=='e950b42ff759dfa20ae4b8ba177ad0876ecf0117baa6151cdfbf9517c51cd692' and (here/'gpu01/RESTORED.json').is_file(),'Predecessor')
    check(sha(here/'gpu.py')=='f2d0ff08c66d54523d107d928d3c5d06186f7ad1026bf5fd45f3bb0da5ef8172','Controller pin')
    check(sha(Path(__file__))==read(delivery/'GPU_REVIEW.json')['controller_sha256'] and read(delivery/'GPU_REVIEW.json')['status']=='PASS','Review')
    check(Path.cwd()==root and work.resolve()==work and not work.exists() and not listeners(port),'Already in use')
    order=here/'ORDEM_GPU.txt'
    check(order.read_text('utf8').strip()=='por favor, pode desativar a nativa anterior e colocar esse modelo em funcionamento, mesmo para testes eu tambem quero testar','Order')
    run=read(here/'cpu01/RUN.json')
    check(read(here/'cpu01/STOP.json')['run']==sha(here/'cpu01/RUN.json'),'CPU test still running')
    dist=root/'servidor_v417/distribuicao'
    base=read(handoff/'CONFERENCIA.json')
    export=root/'integral/preservacao_v6/campanha_gpu'
    audit=root/'integral/auditoria_turnos_v6/recibos/prefixo_000083044_10.json'
    receipt=read(export/'entrega.json')
    info=read(export/'exportado/manifesto.json')
    check(read(audit)['last']['checkpoint']==info['source_checkpoint']==receipt['checkpoint'] and
          read(audit)['last']['step']==receipt['steps']==83044 and len(read(audit)['closed_phases'])==10 and
          sha(export/'entrega.json')==run['course'] and receipt['manifest']==sha(export/'exportado/manifesto.json'),'Campaign')
    spec=read(here/'conversao/VERIFICACAO.json')
    gguf=here/'conversao/adapter.gguf'
    check(sha(gguf)==run['adapter']==spec['gguf_sha256'] and spec['total_factors']==80 and
          run['tensors']==info['tensors_sha256']==sha(export/'exportado/lora.safetensors'),'Adapter')
    check(sha(handoff/'conferir.py')==read(handoff/'ENTREGA.json')['files']['conferir.py'],'Handoff')
    sys.path.insert(0,str(handoff))
    import conferir
    check(conferir.science()==base['science'] and run['science']==base['science']['identity'],'Snapshot')
    inventory=read(root/'comparacao_v418/PESOS.json')['pins']
    binfile=dist/'BINARIOS.json'
    check(sha(binfile)==inventory[str(binfile)],'Manifest')
    files=read(binfile)['files']
    exe=dist/'binarios/llama-server.exe'
    libs={f for p in [exe.parent,dist/'cudart'] for f in p.glob('*.dll')}
    check(libs=={dist/x for x in files if x.lower().endswith('.dll')},'Libraries')
    for f in libs|{exe}:
        check(f.resolve()==f and sha(f)==files[f.relative_to(dist).as_posix()],'Binary '+f.name)
    alias='iald-nativa-qwen4-v417-p10-'+info['tensors_sha256'][:16]
    check(run['alias']==alias,'Alias')
    argv=[str(exe),*base['weights']['arguments'][:4],'--host','127.0.0.1','--port',str(port),'--alias',alias,
          '--offline','--lora',str(gguf),'-c','1048576','-np','1','--fit','off','-ngl','41','--n-cpu-moe',dict(max01='20',max02='28',max03='36')[name],
          '-fa','on','-ctk','q8_0','-ctv','q8_0','--threads','14','--threads-batch','18','--jinja',
          '--reasoning-format','deepseek','--no-context-shift','--no-webui','--metrics','--slots',
          '--cache-ram','0','--no-cache-idle-slots','--no-warmup','--verbosity','2']
    w=checked_window()
    work.mkdir()
    with c.reserved(w.win32event,c.GUARD),c.reserved(w.win32event,c.SLOT):
        server,parent,pins=w.identify()
        check(pins==read(w.PINS)['identity'],'Native identity')
        store(work/'INTENT.json',dict(utc=now(),order=sha(order),max_order=sha(delivery/'MAXIMO.txt'),controller_pin=sha(Path(__file__)),audit=sha(audit),identity=sha(w.PINS),controller=os.getpid(),
            created=psutil.Process().create_time(),previous=server.pid,parent=parent.pid,argv=argv,app='operator_only'))
        check(conferir.weights()==base['weights'],'Weights')
        check(w.file_sha(w.MODEL)==read(w.PINS)['model_sha256'],'Prior model')
        await_idle(w,server,parent,timeout=120)
        check(not listeners(port) and sha(gguf)==run['adapter'],'Concurrent change')
        system=Path(os.environ['SystemRoot'])
        env={k:v for k,v in os.environ.items() if k.upper() in ('SYSTEMROOT','WINDIR','TEMP','TMP','USERPROFILE','LOCALAPPDATA','PROGRAMDATA','COMSPEC','NUMBER_OF_PROCESSORS','PROCESSOR_ARCHITECTURE')}
        env.update(PATH=os.pathsep.join(map(str,[exe.parent,dist/'cudart',system/'System32',system])),HF_HUB_OFFLINE='1',OMP_NUM_THREADS='1')
        with w.process_handle(parent) as guard,w.process_handle(server,terminate=True) as child:
            w.idle();time.sleep(1);w.idle()
            try:
                with w.state_guard(guard):
                    w.idle()
                    with w.state_guard(child):
                        check(w.port_status()==(server.pid,0),'Busy native')
                        w.win32api.TerminateProcess(child,0)
                    check(w.win32event.WaitForSingleObject(child,15000)==w.win32event.WAIT_OBJECT_0 and w.port_status()[0] is None,'Native not paused')
                    store(work/'PAUSED.json',dict(time=now(),server=server.pid))
                    with w.pilot_job() as job,(work/'engine.log').open('xb') as log:
                        proc=subprocess.Popen(argv,env=env,cwd=exe.parent,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW)
                        try:
                            w.win32job.AssignProcessToJobObject(job,int(proc._handle))
                            p=psutil.Process(proc.pid)
                            check(p.cmdline()==argv and Path(p.exe())==exe,'Trial owner')
                            store(work/'RUN.json',dict(time=now(),pid=p.pid,created=p.create_time(),alias=alias,adapter=sha(gguf),
                                science=run['science'],exe=sha(exe),port=port,intent=sha(work/'INTENT.json')))
                            for _ in range(240):
                                check(proc.poll() is None and parent.is_running(),'Server failed '+str(proc.returncode))
                                try:
                                    if get('/health')['status']=='ok':break
                                except (OSError,ValueError): pass
                                time.sleep(1)
                            else:raise RuntimeError('Loading timeout')
                            identity(alias)
                            check(listeners(port)==[('127.0.0.1',proc.pid)] and idle(),'Listener')
                            props=get('/props')
                            check(props['default_generation_settings']['n_ctx']==1048576 and props['modalities']['vision'],'Context')
                            gpu=system/'System32/nvidia-smi.exe'
                            check(str(proc.pid) in subprocess.check_output([str(gpu),'--query-compute-apps=pid','--format=csv,noheader'],text=True,timeout=15).split(),'GPU unavailable')
                            store(work/'READY.json',dict(time=now(),run=sha(work/'RUN.json'),alias=alias,gpu=True,context=1048576,adapter=sha(gguf)))
                            while True:
                                check(proc.poll() is None and parent.is_running(),'Service ended')
                                stop=work/'STOP.request'
                                if stop.is_file() and stop.read_text('ascii').strip()==sha(work/'RUN.json') and idle():
                                    identity(alias)
                                    break
                                time.sleep(3)
                        finally:
                            if proc.poll() is None:proc.terminate()
                            proc.wait(timeout=30)
            finally:
                w.verify_restored(parent,pins)
                store(work/'RESTORED.json',dict(time=now(),previous=server.pid,replacement=w.port_status()[0]))
if __name__=='__main__':main()
