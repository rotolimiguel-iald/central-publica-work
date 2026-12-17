from pathlib import Path
import ast,sys,hashlib,json,subprocess
base=Path(__file__).resolve().parent
g=base.parent
sys.path.insert(0,str(base))
import integrate
from integrate import sub
a=Path('C:/IALD/projetos_pyhton/IALD')
def digest(x):return hashlib.sha256(x).hexdigest()
def build(dest,include_client=True):
    rows=[]
    def put(k,src,after=None,original=None):
        src=Path(src)
        cur=a/k
        if cur.exists():
            if original is None or Path(original).read_bytes()!=cur.read_bytes():raise ValueError('old source '+k)
        elif original is not None:raise ValueError('missing '+k)
        before=cur.read_bytes() if cur.exists() else None
        raw=src.read_bytes()
        if after is not None:
            raw=after.replace('\n','\r\n').encode() if b'\r\n' in (before or b'') else after.encode()
        if k.endswith('.py'):ast.parse(raw.decode('utf-8-sig'))
        target=dest/'stage'/k;target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():assert target.read_bytes()==raw,k
        else:
            tmp=target.with_name(target.name+'.partial')
            with tmp.open('xb') as h:h.write(raw)
            assert raw and tmp.read_bytes()==raw
            tmp.rename(target)
        rows.append(dict(key=k,before=digest(before) if before is not None else None,after=digest(raw),size=len(raw)))
    def patch_web(t):
        t=t.replace('science_snapshot.pre_retrieve(', 'iald_pilot.retrieve(science_snapshot,')
        t=sub(t,'import iald_pilot\n','import iald_pilot\nimport iald_task_verification as _pilot_checks\n')
        t=sub(t,'        data=artifact_view.describe(task_artifacts.ArtifactStore(SERVE_DIR),user,artifact_id)',"""        store=task_artifacts.ArtifactStore(SERVE_DIR)
        data=artifact_view.describe(store,user,artifact_id)
        receipt=_pilot_checks.verify_artifact(store,user,artifact_id)
        if receipt is not None:data['verification']=receipt""")
        t=sub(t,'    return jsonify({"url": URL_PUBLICA + caminho, "caminho": caminho,','    payload={"url": URL_PUBLICA + caminho, "caminho": caminho,')
        t=sub(t,'"rotulo": verificacao["rotulo"]})','''"rotulo": verificacao["rotulo"]}
    receipt=_pilot_checks.verify_export(usuario,formato,arquivo)
    if receipt is not None:payload["verification"]=receipt
    return jsonify(payload)''')
        t=sub(t,'def _science_tool(snapshot, fallback, name, args, **kwargs):',"""def _pilot_record(scope,user,name,args,value):
    if scope is not None:
        observation=_pilot_checks.observe_research(scope,user,name,args,value)
        if observation and observation.get('reason') in ('research_journal_limit','research_journal_unavailable'):
            app.logger.warning('Pilot research verification unavailable')
    return value

def _science_tool(snapshot, fallback, name, args, **kwargs):""")
        call='_science_tool(science_snapshot,_executar_ferramenta_claude,name,args,user=user,operator_authorized=False)'
        t=sub(t,'            '+call+'),','            _pilot_record(task_scope,user,name,args,'+call+')),')
        t=sub(t,'                    return original_executor(name,args,**kwargs)','                    return _pilot_record(task_scope,user,name,args,original_executor(name,args,**kwargs))')
        return t
    for path in (base/'stage').rglob('*'):
        if not path.is_file() or '.bak_' in path.name or '__pycache__' in path.parts:continue
        k=path.relative_to(base/'stage').as_posix()
        if k=='iald_web_server.py':
            # Always use the final wire registration supplied by its author.
            orig=base/('base_'+k)
            t=integrate.update_web(orig.read_text('utf8'),(g/'wire/integration/web_server.py.fragment').read_text('utf8'))
            put(k,path,patch_web(t),orig)
        elif k=='iald_auto_router.py':
            t=sub(path.read_text('utf8'),'    included=iald_pilot.attach(body,note,jev_control)',"""    included=iald_pilot.attach(body,note,jev_control)
    if included in ('core','full'):
        admission=jev_control.check_payload(body)""")
            put(k,path,t,base/('base_'+k))
        elif k=='iald_pilot.py':
            t=path.read_text('utf8')
            t=sub(t,"    try:return catalog.prepare(ROOT,cfg['catalog'],snapshot,query)","    try:return catalog.prepare(ROOT,cfg['catalog'],snapshot,query,resources=cfg['features']['infra'])")
            t=sub(t,"                try:result=catalog.cnf.run(body['n'],body['clauses'])","""                try:
                    if cfg['features']['infra']:
                        from iald_pilot_resources import admit
                        if not admit(body['n']):raise ValueError()
                    result=catalog.cnf.run(body['n'],body['clauses'])""")
            t+="""

_shadow_counts={'evaluated':0,'changed':0}

def retrieve(snapshot,messages,max_bytes=120000,*,pilot=False):
    if pilot is True and snapshot.identity['release']=='v417':
        packet=snapshot.pre_retrieve_shadow(messages,max_bytes=max_bytes,pilot=True)
        shadow=packet.pop('shadow',None)
        if shadow:
            with _circuit:
                _shadow_counts['evaluated']+=1
                _shadow_counts['changed']+=int(bool(shadow['changed']))
        return packet
    return snapshot.pre_retrieve(messages,max_bytes=max_bytes)
"""
            t=sub(t,"'flow':aggregate(),","'flow':aggregate(),'shadow':dict(_shadow_counts),")
            put(k,path,t)
        elif k=='iald_pilot_catalog.py':
            t=sub(path.read_text('utf8'),'def prepare(root,config,snapshot,query):','def prepare(root,config,snapshot,query,*,resources=False):')
            t=sub(t,'            if not LOCK.acquire(False):',"""            if resources:
                from iald_pilot_resources import admit
                if not admit(args[0]):raise cnf.BudgetExceeded('resources')
            if not LOCK.acquire(False):""")
            put(k,path,t)
        else:put(k,path)
    for part,names in {'tools':['iald_task_session.py','iald_task_checks.py','iald_task_verification.py'],
        'memory':['iald_science_snapshot.py'],'wire':['iald_chat_jobs.py','iald_pilot_wire.py','iald_wire_bases.py','app/iald_pilot_wire.mjs']}.items():
        for k in names:
            put(k,g/part/'stage'/k,None,g/part/'baseline'/k if (a/k).exists() else None)
    if include_client:
        for k in ['app/iald.js','app/iald.css']:
            path=g/'client/stage'/k
            t=path.read_text('utf8')
            if k.endswith('.js'):
                t=integrate.update_client(t,(g/'wire/integration/iald.js.fragment').read_text('utf8'))
            put(k,path,t if k.endswith('.js') else None,g/'client/baseline'/k)
    return rows
