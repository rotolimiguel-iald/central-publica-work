from pathlib import Path
import json,sys,subprocess,hashlib,re,os,time,datetime
base=Path('C:/IALD'); c=base/'Central de Patentes'; a=base/'projetos_pyhton/IALD'; p=base/'PROGRAMA_IALD'; m=base/'MEMORIA_IALD'; mp=base/'MAPA_DE_ROTAS'; old=c/'work/iald_v418_20261217'; prev=c/'work/iald_providers_20261219'; w=c/'work/iald_luna_flash_20261219'; u='F9.APP_LUNA_FLASH_20261219'; who='codex-app-piloto-01a094df'
def read(f):return Path(f).read_text('utf-8-sig')
def j(f):return json.loads(read(f))
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def run(f,*args,data=None,limit=900):
 r=subprocess.run([sys.executable,*(['-I'] if str(f)==str(w/'install.py') else []),'-B','-X','utf8',str(f),*map(str,args)],input=json.dumps(data) if data else None,capture_output=True,encoding='utf8')
 if r.returncode:raise RuntimeError((r.returncode,r.stdout[-limit:],r.stderr[-limit:]))
 return r.stdout
def mm(op,mod='session_memory.py',ref=w/'SESSION_REFERENCE.json',**kwargs):return json.loads(run(m/mod,data=dict(operation=op,reference=str(ref),**kwargs)))['result']
def grep(f,pattern,maxn=25,leng=180):
 lines=[(i,v[:leng]) for i,v in enumerate(read(f).splitlines(),1) if re.search(pattern,v,re.I)]
 for i,v in lines[:maxn] if maxn>0 else lines[maxn:]:print(i,v)

import uuid
def put(f,x):
 b=(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False,indent=2)).encode('utf-8')
 if f.exists():assert f.read_bytes()==b;return
 t=f.with_name(f.name+'.tmp_'+uuid.uuid4().hex);t.write_bytes(b);assert t.read_bytes()==b;t.rename(f);assert f.read_bytes()==b
act={'id':who,'kind':'agent'}
def ev(f):return dict(path=str(f),sha256=sha(f))
def pr():return mm('project','mission_cli.py',max_chars=30000)
def mchange(op,key,**kw):
 r=pr()
 return mm(op,'mission_cli.py',actor=act,expected_revision=r['receipt']['revision'],projection_sha256=r['projection_sha256'],event_id='luna-1219-'+key,**kw)
stack=c/'Chatgpt/IALD_ORQUESTRACAO_20260923'
s=stack/'iald_orchestrator'
ref=w/'SESSION_REFERENCE.json'
def check():
 r=pr();return mm('check','mission_cli.py',task_id='models',actor=act,lease_id=j(w/'CLAIM.json')['task']['lease']['id'],expected_revision=r['receipt']['revision'],projection_sha256=r['projection_sha256'])
def transition(tag,info,source,phase,action):
 receipt=mm('transition',expected_revision=pr()['receipt']['revision'],event_id='luna1219-'+tag,actor=act,changes=dict(records=[dict(id='luna1219-'+tag,kind='fact',statute='REAL',text=info,sources=[dict(kind='artifact',ref=str(source),sha256=sha(source))])],flow=dict(phase=phase,next_action=action)))
 put(w/('ACOM_'+tag+'.json'),receipt);print('ACOM',receipt['revision'])
engine=c/'work/iald_jev_kernel_ram_20261215/release/wallet_install.py'
maintenance=a/'canonical_releases/v410_608b7108977e/continuous_update/maintenance.py'
stage=w/'stage'

def lines(f,start,stop):
 print('\n'.join(f'{i} {l}' for i,l in enumerate(read(f).splitlines(),1) if start<=i<=stop))

import difflib,inspect
assert check()['ready']
dest=w/sys.argv[1]
assert not dest.exists()
dest.mkdir()
api=j(w/'API.json')
assert all(item['status']=='PASS' for k in ['mimo','openai'] for item in api[k])
assert j(w/'VISION.json')['status']=='PASS'
changes=[];diff=[]
def start(key,group=None):
 global text,name,orig,source
 name=key+'.py'
 source=a/name
 orig=source.read_bytes() if source.exists() else None
 if (prev/'stage'/name).exists():assert orig==(prev/'stage'/name).read_bytes()
 text=read(w/group/'stage'/name if group else source)
def change(s,t):
 global text
 if text.count(s)!=1:raise ValueError((name,text.count(s),s[:70]))
 text=text.replace(s,t)
def save():
 compile(text,name,'exec')
 raw=orig or b''
 data=text.replace('\n','\r\n').encode() if raw.count(b'\r\n')>0 and raw.count(b'\r\n')==raw.count(b'\n') else text.encode()
 if raw.startswith(b'\xef\xbb\xbf'):data=b'\xef\xbb\xbf'+data
 put(dest/name,data.decode())
 before=sha(source) if orig is not None else None
 assert orig is None or source.read_bytes()==orig
 changes.append(dict(key=name,before=before,after=sha(dest/name),source=str(dest/name)))
 diff.extend(difflib.unified_diff(read(source).splitlines(True) if orig is not None else [],text.splitlines(True),fromfile='original/'+name,tofile='stage/'+name))
start('iald_motores','rates')
# App chooses Luna only for the reviewed Responses endpoint, preserving explicit other overrides.
change('    return modelo_efetivo(base, cfg, hoje)','    return modelo_efetivo(base, cfg, hoje)')
save()
start('iald_orcamento','rates');save()
start('iald_memoria_canonica')
change("    multipliers = {'gpt-4.1-nano':", """    # Luna 6: local admission bound, NOT an official multiplier. A 1024²
    # synthetic input measured 1285 total tokens. Keep the largest existing
    # conservative allowance (30k patches x 2.46). Settle with real usage.
    multipliers = {'gpt-6-luna': 2.46, 'gpt-4.1-nano':""")
save()
start('iald_app_spend','flash');save()
start('iald_app_providers','flash')
change("                            if model['motor']=='claude':","""                            if model['motor']=='openai' and model.get('id')=='gpt-6-luna' and rates:
                                from iald_motores import luna6_cost
                                try:cost=luna6_cost(pin,cached,out,rates,usage.get('prompt_tokens_details',{}))
                                except (TypeError,ValueError):cost=None
                            if model['motor']=='claude':""")
save()
start('iald_openai_responses','adapter')
change('    check(response["model"] == MODEL or response["model"].startswith(MODEL + "-"), "model")','    check(response["model"] == MODEL, "model")')
change('            kind = event["type"]', '''            kind = event["type"]
            metadata = event.get("response")
            if metadata is not None and ("model" in metadata or "usage" in metadata or
                                         kind in ("response.created", "response.completed")):
                check(metadata.get("model") == MODEL, "model")
            if kind == "response.completed":
                check(metadata and metadata.get("model") == MODEL, "model")''')
change('                max_output_tokens=limit)','                max_output_tokens=limit, parallel_tool_calls=False)')
# The adapter supports explicit parallel calls only from a trusted programmatic test.
# The live chat builder has no parallel field and always defaults to False.
change('                prompt_tokens_details={"cached_tokens": cached},', '''                prompt_tokens_details={k:v for k,v in u["input_tokens_details"].items()
                                       if k in ("cached_tokens","cache_write_tokens","cache_write_tokens_details")},''')
change('            status = source.status_code\n            source.close()', '''            status = source.status_code
            code = f"luna_http_{status}"
            # Only let the original narrow, unprocessed refusal list through.
            # Recovery.inspect still requires durable receipt and a first send.
            if status in (401, 403, 404, 429):
                try:
                    from iald_auto_recovery import refusal_code
                    code = refusal_code(source) or code
                except Exception:
                    pass
            source.close()''')
change('{"code": f"luna_http_{status}",','{"code": code,')
save()
start('iald_task_policy')
change('# Current OpenAI Chat Completions connector runs in thinking mode.\n# Luna rejects tools on this path. Keep text eligible, never weaken reasoning.',read(w/'policy.txt'))
change('    if not isinstance(messages,list) or len(messages)!=1:',"""    if (isinstance(messages,list) and len(messages)==2 and isinstance(messages[0],dict)
            and messages[0].get('role')=='system' and isinstance(messages[0].get('content'),str)):
        # app/iald.js always prepends the UI system message. Only inspect it for search intent.
        from iald_motores import extrair_do_cliente
        if extrair_do_cliente(messages)[1]:return False
        messages=messages[1:]
    if not isinstance(messages,list) or len(messages)!=1:""")
change("            and collaboration.get('strategy')=='direct'", """            and collaboration.get('strategy')=='direct' and collaboration.get('confidence',0)>=0.7""")
change('def tool_managers(candidates):\n    return [key for key in candidates if key in TOOL_MANAGERS]',"""def tool_managers(candidates, identities=None):
    return [key for key in candidates if key in TOOL_MANAGERS or
            (key=='openai' and responses_enabled(identities))]""")
change('manager=key in TOOL_MANAGERS and not worker','manager=bool(tool_managers([key],models)) and not worker')
change("'source_tools':key not in ('kimi','openai') and not worker","'source_tools':(key not in ('kimi','openai') or manager) and not worker")
change("        if key=='openai':\n            item.update(retrieval=", """        if key=='openai' and manager:
            item.update(transport='responses_sse',thinking_modes=['low','medium','high','xhigh','max'],
                        retrieval='fixed_prefix_and_scoped_tools',provider_limits={'context_tokens':1050000,'max_output_tokens':128000},
                        long_rates_above_272000=[0.2,0.02,0.75],cache_write_30m_short_long=[0.125,0.25])
        elif key=='openai':
            item.update(retrieval=""")
change("        item['configured_rates_per_million']=configured_rates.get(key)", """        if key=='openai' and responses_enabled(models):configured_rates[key]=(0.1,0.01,0.5)
        item['configured_rates_per_million']=configured_rates.get(key)""")
change("def executor_criteria(candidates, base, task):","def executor_criteria(candidates, base, task, identities=None, *, worker=False):")
change("        if key in ('kimi','openai'):", """        if key=='openai' and responses_enabled(identities) and not worker:
            result[key]='GPT-6 Luna Responses with reasoning, fixed TGL memory and host-authorized function calls. Use only granted scopes.'
        elif key in ('kimi','openai'):""")
change("def eligible_managers(candidates,task):\n    return tool_managers(candidates)", "def eligible_managers(candidates,task,identities=None):\n    return tool_managers(candidates,identities)")
change("'openai':'text reasoning and synthesis from provided sources'", "'openai':'Responses Luna 6 with scoped tools or legacy text only according to model'")
save()
start('iald_execution_guide')
change("def routing_guide(task,candidates,*,worker=False,operator_available=False):","def routing_guide(task,candidates,*,worker=False,operator_available=False,responses=False):")
change("    if operator_available and not worker:guide['operator_bench']=BENCH_GUIDE","""    if responses and 'openai' in candidates and not worker:
        guide['models']['openai']=dict(CARDS['openai'],roles=['tool manager','source synthesis','review'],
            use='GPT-6 Luna via Responses. Reason with the entire fixed public prefix and authorized local tools. No hosted tools.')
    if operator_available and not worker:guide['operator_bench']=BENCH_GUIDE""")
save()
start('iald_auto_router')
change('science_snapshot=None,pilot_user=None):','science_snapshot=None,pilot_user=None,flash_text=False):')
change('    if pilot_pin:\n        candidates=[key for key in candidates if key!=\'openai\']','    if pilot_pin and not task_policy.responses_enabled(identities):\n        candidates=[key for key in candidates if key!=\'openai\']')
assert text.count('task_policy.tool_managers(candidates)')==3
text=text.replace('task_policy.tool_managers(candidates)','task_policy.tool_managers(candidates,identities)')
change('task_policy.eligible_managers(candidates,task)','task_policy.eligible_managers(candidates,task,identities)')
change('Kimi and OpenAI have no interactive tools on the current transports;', 'Kimi is text only. For OpenAI consult the exact transport capability;')
change('task_policy.executor_criteria(candidates,DESCRIPTIONS,task)','task_policy.executor_criteria(candidates,DESCRIPTIONS,task,identities,worker=worker)')
change("    questions=jev_control.questions(operator_available=", """    flash_available=(pilot_active and flash_text is True and not multimodal and not pilot_pin
                     and intent is None and task=='conversation' and 'mimo' in candidates
                     and task_policy.flash_candidate([dict(role='user',content=prompt)]))
    if flash_available:
        catalog['mimo']['optional_direct_text_variant']=dict(model=task_policy.FLASH,
            rates=[0.14,0.0028,0.28],scope='Simple direct replies only with loaded sources. Full prefix, thinking, no tools. Any retrieval or complex work keeps Pro.')
    questions=jev_control.questions(operator_available=""")
change("guide=execution_guide.routing_guide(task,candidates,worker=worker,operator_available=operator_context is not None)", "guide=execution_guide.routing_guide(task,candidates,worker=worker,operator_available=operator_context is not None,responses=task_policy.responses_enabled(identities))")
change('        chosen=preferred\n',"""        chosen=preferred
        record['selected_model']=identities.get(chosen)
        if (flash_available and chosen=='mimo' and details['confidence']>=0.7
                and task_policy.flash_decision(task,decision,collaboration,continuity)):
            # Preserve the offered primary catalog, projection and actual model separately.
            record.update(selected_model=task_policy.FLASH,variant_basis='owner_simple_direct_loaded_v1')
            if 'pilot_decision' in record:record['pilot_decision']['model']=task_policy.FLASH
""")
save()
start('iald_web_server')
change('for _aviso_motor in MOTORES_CFG.avisos:', '''# Upgrade only the verified server defaults. A client cannot pick a transport.
def _enable_luna_responses(cfg):
    if cfg.url_base != 'https://api.openai.com/v1':
        return
    if cfg.modelo == 'gpt-5.6-luna':
        cfg.modelo = iald_motores.LUNA6
    if cfg.modelo_operador == 'gpt-5.6-luna':
        cfg.modelo_operador = iald_motores.LUNA6

_enable_luna_responses(MOTORES_CFG)
for _aviso_motor in MOTORES_CFG.avisos:''')
change('"gpt-5.6-luna": 1050000,','"gpt-5.6-luna": 1050000, iald_motores.LUNA6: iald_motores.LUNA6_WINDOW,')
change('        if _precisa_ferramentas(routing_prompt) or recovery.scope is not None:',"""        needs_tools=(_precisa_ferramentas(routing_prompt) or recovery.scope is not None
                     or iald_motores.extrair_do_cliente(client)[1])
        if needs_tools and not task_policy.responses_enabled(candidate_models):""")
change('            pilot_user=pilot_user,',"""            pilot_user=pilot_user,
            flash_text=bool(pilot_user and not simulation and _recovery is None and not needs_tools
                            and private_media is None and not has_media and task_policy.flash_candidate(client)),""")
change("        if task_scope is None and chosen not in ('kimi','nativa','openai'):", """        flash=receipt.get('selected_model')==task_policy.FLASH
        if flash and (chosen!='mimo' or not pilot_user or not iald_pilot.allowed(user,'jev')
                      or simulation or task_scope is not None or _recovery is not None or needs_tools
                      or private_media is not None or has_media or not task_policy.flash_candidate(client)):
            raise PermissionError('Flash pilot scope changed')
        if chosen=='openai' and receipt.get('selected_model')!=iald_motores.modelo_para(current,MOTORES_CFG):
            raise PermissionError('OpenAI model changed after routing')
        if (task_scope is None and not flash and chosen not in ('kimi','nativa')
                and (chosen!='openai' or task_policy.responses_enabled(candidate_models))):""")
change("media_admission=receipt.get('media_budget'),science_snapshot=science_snapshot)", "media_admission=receipt.get('media_budget'),science_snapshot=science_snapshot,flash=flash)")
change("private_media=None, media_admission=None, science_snapshot=None):", "private_media=None, media_admission=None, science_snapshot=None, flash=False):")
change("    dispatch_check = dispatch_check or _dispatch_guard(user,motor,False)\n    try:dispatch_check()", """    if flash:
        if (motor!='mimo' or task_scope is not None or private_media is not None or media_admission is not None
                or not callable(dispatch_check) or not routing_instruction
                or not task_policy.flash_candidate(req_json.get('messages'))):
            raise PermissionError('Invalid Flash request')
        check_auto=dispatch_check
        def dispatch_check():
            check_auto()
            if not iald_pilot.allowed(user,'jev'):raise PermissionError('Pilot revoked')
    selected_id=app_providers.MIMO_FLASH if flash else None
    spec=app_providers.model_spec(motor,selected_id)
    dispatch_check = dispatch_check or _dispatch_guard(user,motor,False)
    try:dispatch_check()""")
change("note = 'Modelo de inferência: '+app_providers.MODELS[motor]['label']", "note = 'Modelo de inferência: '+spec['label']")
change("        if motor == 'kimi':\n            messages[0]['content'] +=", """        if flash:
            definitions=[]
            app_providers.validate_flash_text(messages,definitions)
            messages[0]['content'] += '\\nResponda diretamente com a memória carregada. Nenhuma ferramenta externa foi acionada.'
        if motor == 'kimi':
            messages[0]['content'] +=""")
change("task_tool_names=_task_scope_names(task_scope),private_media=private_media)", "task_tool_names=_task_scope_names(task_scope),private_media=private_media,model_id=selected_id)")
change('    modelo = iald_motores.modelo_para(registro, cfg)\n    if claude and not CLAUDE_ROUTES.options',"""    modelo = iald_motores.modelo_para(registro, cfg)
    responses = not claude and modelo==iald_motores.LUNA6
    if responses and cfg.url_base!='https://api.openai.com/v1':
        return _sse_aviso("O destino da API do modelo não corresponde ao autorizado.", "motor_indisponivel")
    if claude and not CLAUDE_ROUTES.options""")
change("        if not claude and re.fullmatch(r'gpt-(?:5", "        if not claude and not responses and re.fullmatch(r'gpt-(?:5")
change('        else:\n            url = cfg.url_base + "/chat/completions"',"""        elif responses:
            import iald_openai_responses
            url,cabecalhos=iald_openai_responses.URL,{}
            adapter=iald_openai_responses.ResponsesAdapter(cfg.chave)
            if usar_agente:
                enviar=adapter  # agent_loop applies activity custody once per turn.
            else:
                def enviar(payload,timeout=None):
                    return app_memory.http_call('model.responses',adapter,payload,timeout)
        else:
            url = cfg.url_base + "/chat/completions\"""")
save()
put(w/(dest.name+'.diff'),''.join(diff))
put(w/(dest.name+'.json'),changes)
print(len(changes),'files',len(diff),'diff lines')
