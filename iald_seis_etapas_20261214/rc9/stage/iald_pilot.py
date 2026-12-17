"""Account-pinned pilot. No per-account content or telemetry leaves this module."""
import hashlib, hmac, json, logging, re, time, threading
from pathlib import Path
from types import SimpleNamespace
from functools import lru_cache
from flask import session, request, jsonify
import iald_pilot_catalog as catalog

ROOT=Path(__file__).resolve().parent
FEATURES=('client','memory','wire','tools','jev','infra')
_LOG=logging.getLogger(__name__)
_lookup=None
_circuit=threading.Lock()

def _root():
    return ROOT/'.iald_runtime/pilot'

def _snapshot():
    link=json.loads((ROOT/'iald_nucleo_fixo.json').read_bytes())['science_snapshot']
    path=(ROOT/'canonical_releases'/('v417_'+link['sha256'][:16])/'release.json').resolve(strict=True)
    if path!=Path(link['path']).resolve(strict=True):raise ValueError('snapshot path')
    raw=path.read_bytes()
    if catalog.digest(raw)!=link['sha256']:raise ValueError('snapshot pin')
    return SimpleNamespace(manifest_sha256=link['sha256'],identity=json.loads(raw)['identity'])

def policy(user):
    if user!='luiz' or _lookup is None:return {}
    try:
        cfg=json.loads((_root()/'owner.json').read_bytes())
        if cfg['schema']!='iald-owner-pilot-1' or cfg.get('enabled') is not True:return {}
        features=cfg['features']
        if type(features) is not dict or set(features)!=set(FEATURES) or any(type(v) is not bool for v in features.values()):return {}
        account=_lookup(user)
        if not account or not hmac.compare_digest(account,cfg['subject']):return {}
        return cfg
    except FileNotFoundError:return {}
    except Exception:
        _LOG.warning('IALD pilot configuration unavailable')
        return {}

def allowed(user,feature):
    return feature in FEATURES and policy(user).get('features',{}).get(feature) is True

def current(feature):
    from flask import has_request_context
    return has_request_context() and allowed(session.get('username'),feature)

def is_pinned(query):
    if not isinstance(query,str):return False
    q=catalog.plain(query)
    if catalog.PATTERN.search(q) or any(catalog.plain(name) in q for name,_ in catalog.TOPICS):return True
    try:return catalog.has_named_ref(query,ROOT,_snapshot)
    except Exception:
        _LOG.warning('Named source registry unavailable')
        return bool(catalog._EXPLICIT.search(query) or any(context or (distinct and (word.count("_")>=2 or catalog._FAMILY.search(word))) for word,_,context,_,distinct in catalog._signals(query)))

def pins(user,snapshot,query):
    cfg=policy(user)
    if not cfg.get('features',{}).get('jev') or not is_pinned(query):return None
    try:return catalog.prepare(ROOT,cfg['catalog'],snapshot,query,resources=cfg['features']['infra'])
    except Exception:
        _LOG.warning('Pilot source check refused')
        return {'simulation_refused':'SOURCE_UNVERIFIED','scope':'Do not claim a verified simulation or PR.'}

def attach(body,note,control,*,long_context):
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

def decision(pool,projected,winner,task,models):
    # Shadow intervention: compare the authorized projection of JEV to production.
    # A consistency certificate is not a claim of superiority.
    try:
        return {'mode':'shadow','category':task,'suggested':projected,'used':winner,
                'model':models.get(winner),'different':projected!=winner,
                'reason':'capability_then_existing_policy','projection':catalog.cnf.assignment(pool,projected),
                'delivery':catalog.cnf.assignment(pool,winner)}
    except Exception:
        _LOG.warning('Pilot comparison unavailable')
        return {'mode':'comparison_unavailable'}

def _metrics(event):
    # Append a small set of operational enums and durations, no prompt, text or attachment.
    try:
        import sqlite3
        with _circuit:
            db=sqlite3.connect(_root()/'telemetry.sqlite',timeout=0.15)
            try:
                db.execute('CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY, ts INTEGER, task TEXT, model TEXT, proposed TEXT, routed TEXT, elapsed INTEGER, first INTEGER, result TEXT, switch INTEGER, cost REAL)')
                db.execute('INSERT INTO events(ts,task,model,proposed,routed,elapsed,first,result,switch,cost) VALUES(?,?,?,?,?,?,?,?,?,?)',event)
                db.execute('DELETE FROM events WHERE id <= last_insert_rowid()-2000')
                db.commit()
            finally:db.close()
    except Exception:_LOG.warning('Pilot measurement unavailable')

def observe(response,user,receipt,started):
    mark=receipt.get('pilot_decision',{})
    if mark.get('mode')!='shadow' or not allowed(user,'jev') or getattr(response,'mimetype',None)!='text/event-stream':return response
    original=response.response
    def clock():return int((time.monotonic()-started)*1000)
    def flow():
        first=None;done=False;failed=False;unclear=False;tail=b'';interrupted=True;notice=False;withdrawn=False
        try:
            for chunk in original:
                try:
                    tail+=chunk.encode() if isinstance(chunk,str) else chunk
                    lines=tail.split(b'\n');tail=lines.pop()
                    if len(tail)>262144:tail=b'';unclear=True
                    for line in lines:
                        if not line.startswith(b'data:'):continue
                        raw=line[5:].strip()
                        if raw==b'[DONE]':done=True;continue
                        evt=json.loads(raw)
                        if any(k in evt for k in ('error','erro','iald_error')):failed=True
                        for key in ('iald_aviso','aviso','moderacao'):
                            if key in evt:
                                notice=True
                                if isinstance(evt[key],dict) and evt[key].get('retirar_resposta') is True:
                                    withdrawn=True
                        if evt.get('retirar_resposta') is True:withdrawn=True
                        for choice in evt.get('choices') or []:
                            content=(choice.get('delta') or {}).get('content')
                            if isinstance(content,str) and content.strip() and first is None:
                                first=clock()
                            if choice.get('finish_reason') in ('length','content_filter','error'):failed=True
                except Exception:unclear=True
                yield chunk
            interrupted=False
        finally:
            closer=getattr(original,'close',None)
            if closer:closer()
            try:
                result=('withdrawn' if withdrawn else 'refused' if failed else 'notice' if notice else 'interrupted' if interrupted else 'unclassified' if unclear or tail.strip() else
                        'text_and_done' if done and first is not None else 'incomplete')
                safe=lambda s:s if isinstance(s,str) and re.fullmatch('[A-Za-z0-9._:/-]{1,96}',s) else 'other'
                _metrics((int(time.time()),safe(mark['category']),safe(mark['model']),safe(mark['suggested']),
                    safe(mark['used']),clock(),first,result,int(mark['different']),receipt.get('estimated_cost_usd')))
            except Exception:_LOG.warning('Pilot telemetry not captured')
    response.response=flow()
    return response

def aggregate():
    import sqlite3,math
    path=_root()/'telemetry.sqlite'
    if not path.is_file():return []
    db=sqlite3.connect(path.as_uri()+'?mode=ro',uri=True,timeout=0.2)
    try:rows=db.execute('select task,model,elapsed,first,result,switch,cost from events').fetchall()
    finally:db.close()
    out=[]
    def p95(vals):return sorted(vals)[math.ceil(len(vals)*.95)-1] if vals else None
    for k in sorted({(r[0],r[1]) for r in rows}):
        group=[r for r in rows if r[:2]==k];ok=[r for r in group if r[4]=='text_and_done']
        out.append(dict(task=k[0],model=k[1],seen=len(group),text_and_done=len(ok),
            different=sum(r[5] for r in group),first_p95_ms=p95([r[3] for r in ok]),end_p95_ms=p95([r[2] for r in ok]),
            jev_estimated_usd=sum(r[6] or 0 for r in group)))
    return out

def register(app,*,lookup,guard):
    global _lookup
    _lookup=lookup
    def reply(data,status=200):
        response=jsonify(data);response.status_code=status
        response.headers['Cache-Control']='no-store, private';response.headers['X-Content-Type-Options']='nosniff'
        return response

    @app.get('/api/iald/pilot')
    def iald_pilot_status():
        user=session.get('username')
        cfg=policy(user)
        flags=[k for k in FEATURES if cfg.get('features',{}).get(k)]
        state=dict(enabled=bool(flags),features=flags)
        if flags:state['account']=cfg['subject']
        return reply(state,200 if user else 401)

    @app.post('/api/iald/pilot/pins')
    def iald_pilot_pins():
        user=session.get('username')
        if not allowed(user,'jev'):return reply({'error':'Indisponível.'},404)
        body,error=guard({'op','key','query','offset','n','clauses'})
        if error is not None:return error
        try:
            cfg=policy(user)
            data=catalog.load(ROOT,cfg['catalog'],_snapshot())
            offset=body.get('offset',0);op=body['op']
            if type(offset) is not int or not 0<=offset<=100000000:raise ValueError()
            if op=='sources':
                import itertools
                q=body.get('query','')
                if type(q) is not str or len(q)>160:raise ValueError()
                result={'items':list(itertools.islice(catalog.matches(data,q),offset,offset+30))}
            elif op=='read':
                result=catalog.page(ROOT,data,body['key'],offset)
            elif op=='simulate':
                if not catalog.LOCK.acquire(False):return reply({'error':'O simulador está ocupado.'},409)
                try:
                    if cfg['features']['infra']:
                        from iald_pilot_resources import admit
                        if not admit(body['n']):raise ValueError()
                    result=catalog.cnf.run(body['n'],body['clauses'])
                finally:catalog.LOCK.release()
            elif op=='metrics':result={'flow':aggregate(),'shadow':dict(_shadow_counts),'scope':'STREAM_TRANSPORT_ONLY'}
            elif op=='resources' and cfg['features']['infra']:
                from iald_pilot_resources import status
                result=status()
            else:raise ValueError()
            if not allowed(user,'jev'):return reply({'error':'Indisponível.'},404)
            return reply({'release':data['release'],'manifest':data['manifest'],'catalog':cfg['catalog']['sha256'],'result':result})
        except (ValueError,TypeError,KeyError,OverflowError):return reply({'error':'Pedido ou vínculo inválido. Nenhum resultado foi certificado.'},422)
        except Exception:return reply({'error':'Verificação indisponível.'},503)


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
