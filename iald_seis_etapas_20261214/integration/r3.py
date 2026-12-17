"""Review corrections over the byte-pinned RC2, never over mutable production."""
from pathlib import Path
import hashlib, sys, ast, json
import integrate
from integrate import sub
D=Path(__file__).resolve().parent
G=D.parent
def digest(x):return hashlib.sha256(x).hexdigest()

def pilot(t):
    t=sub(t,"catalog.PATTERN.search(catalog.plain(query))","is_pinned(query)")
    t=sub(t,"def pins(user,snapshot,query):","""def is_pinned(query):
    if not isinstance(query,str):return False
    q=catalog.plain(query)
    return bool(catalog.PATTERN.search(q) or any(catalog.plain(name) in q for name,_ in catalog.TOPICS))

def pins(user,snapshot,query):""")
    i=t.index('def attach(');j=t.index('def decision(',i)
    t=t[:i]+"""def attach(body,note,control,*,long_context):
    if not note:return 'not_applicable'
    # Never drop a typed request or the selected evidence to fit the wire.
    # Escalation to long mode uses the same supported header as the legacy fitter.
    body['state']['typed_pins']=note
    try:control.check_payload(body,long_context=long_context)
    except control.ControlError:
        if long_context:raise
        control.check_payload(body,long_context=True)
        return 'long'
    return 'long' if long_context else 'short'

def simulation_guard(receipt,scope=None):
    decision=receipt.get('control') or {}
    if (not receipt.get('pilot_pins') or decision.get('operator_available') is not False
        or decision.get('work_path')=='operator_bench'
        or any(str(f.get('function',{}).get('name','')).startswith('bench_') for f in getattr(scope,'tools',()))):
        raise PermissionError('Operator dispatch is disabled for a typed simulation')

"""+t[j:]
    t=sub(t,"        return reply(dict(enabled=bool(flags),features=flags),200 if user else 401)","""        state=dict(enabled=bool(flags),features=flags)
        if flags:state['account']=cfg['subject']
        return reply(state,200 if user else 401)""")
    t=sub(t,"        first=None;done=False;failed=False;unclear=False;tail=b'';interrupted=True","        first=None;done=False;failed=False;unclear=False;tail=b'';interrupted=True;notice=False;withdrawn=False")
    t=sub(t,"                        if any(k in evt for k in ('error','erro','iald_error','aviso','moderacao')):failed=True","""                        if any(k in evt for k in ('error','erro','iald_error')):failed=True
                        for key in ('iald_aviso','aviso','moderacao'):
                            if key in evt:
                                notice=True
                                if isinstance(evt[key],dict) and evt[key].get('retirar_resposta') is True:
                                    withdrawn=True
                        if evt.get('retirar_resposta') is True:withdrawn=True""")
    t=sub(t,"result=('refused' if failed else 'interrupted'","result=('withdrawn' if withdrawn else 'refused' if failed else 'notice' if notice else 'interrupted'")
    t+="""

def startup(app):
    # Prove registration in the same process that the supervisor starts.
    # Never log a request, connection token, session or account.
    import os, sys
    try:
        rules={r.rule: r for r in app.url_map.iter_rules() if r.rule.startswith('/api/iald/')}
        routes={}
        for path,method,name in [('/api/iald/pilot','GET','iald_pilot_status'),('/api/iald/pilot/pins','POST','iald_pilot_pins')]:
            rule=rules[path]
            if (method not in rule.methods or rule.endpoint!=name or
                app.view_functions[name].__module__!=__name__):raise ValueError('missing route')
            routes[path]=method
        if 'iald_pilot_wire' not in app.extensions:raise ValueError('wire')
        files=[Path(__file__),ROOT/'iald_web_server.py',_root()/'owner.json']
        for key in ('iald_auto_router','iald_pilot_wire','iald_task_verification','iald_science_snapshot'):
            path=Path(sys.modules[key].__file__).resolve()
            if path!=ROOT/(key+'.py'):raise ValueError('module')
            files.append(path)
        result=dict(pid=os.getpid(),schema='iald-pilot-live-1',routes=routes,
            pins={f.relative_to(ROOT).as_posix():catalog.digest(f.read_bytes()) for f in files})
        raw=json.dumps(result,sort_keys=True).encode()
        file=_root()/('startup_'+str(os.getpid())+'_'+str(time.time_ns())+'.json')
        tmp=file.with_suffix('.tmp')
        with tmp.open('xb') as h:h.write(raw)
        if raw==tmp.read_bytes():tmp.rename(file)
    except Exception:_LOG.warning('Pilot startup receipt unavailable')
"""
    return t
def router(t):
    t=sub(t,"    if operator_context is not None:\n        if worker", """    import iald_pilot
    pilot_active=not worker and not validation_probe and iald_pilot.allowed(pilot_user,'jev')
    pilot_pin=pilot_active and iald_pilot.is_pinned(prompt)
    if pilot_pin:operator_context=None
    if operator_context is not None:
        if worker""")
    i=t.index('    import iald_pilot\n    pilot_active',t.index('    admission=_fit_routing_payload(body)'))
    j=t.index('    transport_headers=',i)
    t=t[:i]+"""    note=iald_pilot.pins(pilot_user,science_snapshot,prompt) if pilot_pin else None
    if pilot_pin and (not note or note.get('simulation_refused')=='SOURCE_UNVERIFIED'):
        raise PermissionError('Missing typed source')
    try:
        included=iald_pilot.attach(body,note,jev_control,long_context=admission['context_mode']=='long')
        if note:admission=jev_control.check_payload(body,long_context=included=='long')
    except jev_control.ControlError as exc:
        raise RoutingContextOverflow('Required typed projection does not fit') from exc
"""+t[j:]
    t=sub(t,"record['pilot_projection']=included","record['pilot_projection']={'mode':included,'jev':'full_note','executor_policy':'full_note','coverage':'typed_subset_of_pinned_catalog'}")
    return t

def web(t):
    t=sub(t,"    _install_task_download_log_filter()\n","    _install_task_download_log_filter()\n    iald_pilot.startup(app)\n")
    t=sub(t,"def _new_app_task_scope(user, *, executor=None, science_snapshot=None):",
        "def _new_app_task_scope(user, *, executor=None, science_snapshot=None, simulation=False):")
    t=sub(t,"if operator_bench.is_operator(authorize('task'),user):","if operator_bench.is_operator(authorize('task'),user) and not simulation:")
    t=sub(t,'def _private_preview_body(client,user,registro,runtime,science_snapshot=None):','def _private_preview_body(client,user,registro,runtime,science_snapshot=None,*,simulation=False):')
    t=sub(t,'if operator_bench.is_operator(registro,user):definitions','if not simulation and operator_bench.is_operator(registro,user):definitions')
    t=sub(t,"        media_budget_options=None","""        pilot_user=user if iald_pilot.allowed(user,'jev') else None
        simulation=bool(pilot_user and iald_pilot.is_pinned(routing_prompt))
        if _recovery is None:recovery.pilot_simulation=simulation
        elif simulation!=getattr(recovery,'pilot_simulation',False):raise PermissionError('Pilot scope changed')
        if simulation:operator_context=None
        media_budget_options=None""")
    t=sub(t,'preview=_private_preview_body(client,user,registro,private_media,science_snapshot)','preview=_private_preview_body(client,user,registro,private_media,science_snapshot,simulation=simulation)')
    t=sub(t,"            pilot_user=user if iald_pilot.allowed(user,'jev') else None,","            pilot_user=pilot_user,")
    t=sub(t,'        recovery.check_science(receipt)',"""        recovery.check_science(receipt)
        if simulation:iald_pilot.simulation_guard(receipt,recovery.scope)""")
    t=sub(t,'task_scope=_new_app_task_scope(user,executor=chosen,science_snapshot=science_snapshot)','task_scope=_new_app_task_scope(user,executor=chosen,science_snapshot=science_snapshot,simulation=simulation)')
    t=sub(t,'            recovery.bind_scope(task_scope,receipt,app_router)',"""            if simulation:iald_pilot.simulation_guard(receipt,task_scope)
            recovery.bind_scope(task_scope,receipt,app_router)
            if simulation:iald_pilot.simulation_guard(receipt,task_scope)""")
    return t

def build(dest,client):
    rows=[]
    for row in json.loads((G/'rc2/PLAN.json').read_bytes())['rows']:
        k=row['key'];source=G/'rc2/stage'/k
        raw=source.read_bytes()
        assert digest(raw)==row['after']
        mods={'iald_pilot.py':pilot,'iald_auto_router.py':router,'iald_web_server.py':web}
        if k in mods:
            t=mods[k](source.read_text('utf8'))
            ast.parse(t)
            raw=(t.replace('\n','\r\n') if b'\r\n' in raw else t).encode()
        if k=='app/iald.js' and client:raw=(G/'client/r3/iald.js').read_bytes()
        target=dest/'stage'/k;target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():assert target.read_bytes()==raw,k
        else:
            tmp=target.with_name(target.name+'.partial')
            with tmp.open('xb') as h:h.write(raw)
            assert raw and tmp.read_bytes()==raw
            tmp.rename(target)
        rows.append(dict(row,after=digest(raw),size=len(raw)))
    return rows
