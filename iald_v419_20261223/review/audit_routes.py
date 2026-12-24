"""Synthetic admission and continuity checks. No web import, client or provider."""
import ast
import json
import re
from copy import deepcopy
from unittest.mock import patch
from audit_public import APP, check, digest, evidence, read

def expect_refusal(exctype, operation, name):
    try:
        operation()
    except exctype:
        return name
    raise ValueError("Faltou recusa esperada em "+name)

def verify(snap, fixture, recovered, previous):
    import iald_app_providers as pv
    import iald_motores as motors
    import iald_native_memory as nat
    import iald_openai_responses as oa
    import iald_jev_control as control
    import iald_kernel, iald_core_indexado, iald_fontes_publicas
    web = (APP/"iald_web_server.py").read_text(encoding="utf-8-sig")
    tree=ast.parse(web)
    fields={s.targets[0].id:s.value for s in tree.body if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name)}
    funcs={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
    def body(name):
        n=funcs[name]
        return "\n".join(web.splitlines()[n.lineno-1:n.end_lineno])
    def val(key):
        return ast.literal_eval(fields[key])
    fixed=body('_prepare_native_payload')
    external=body('_chat_externo')
    check(all(t in fixed for t in ['science_snapshot.native_prefix','max_bytes=20000','_set_native_chat_thinking(result)',
        'native_memory.check_text_window','native_memory.configured_window','science_snapshot.check() != identity']), 'Rota web nativa')
    check(all(t in external for t in ['science_snapshot.prefix','iald_motores.montar_mensagens','iald_motores.montar_payload',
        'iald_motores.LUNA6','iald_openai_responses.ResponsesAdapter','iald_motores.has_depth_context']), 'Rota web OpenAI')
    prefix=snap.prefix
    negatives=[]
    bad=dict(snap.jev_control,release='invalid')
    negatives.append(expect_refusal(control.ControlError,lambda:control.validate_contract(bad),'JEV invalid release'))
    defs=iald_kernel.tool_definitions()+iald_core_indexado.tool_definitions()+iald_fontes_publicas.tool_definitions()
    defs=list({t["function"]["name"]:t for t in defs if t["function"]["name"] in pv.TOOL_NAMES}.values())
    history=fixture + [{"role":"assistant","content":"Referência sintética 419."},{"role":"user","content":"Aprofunde a resposta."}]
    names=[x['function']['name'] for x in defs]
    check('search_tgl' in names and 'fetch_tgl' in names, 'Ferramentas de leitura')
    check(oa.MODEL==motors.LUNA6, 'Modelo do adaptador Responses')
    cfg=motors.Config(janela=motors.LUNA6_WINDOW,esforco_pensar="high")
    msgs,_=motors.montar_mensagens(history,prefix,oa.MODEL,names,cfg.janela,cfg.max_saida_pensar,recovered)
    check(msgs[0]['content'].startswith(prefix) and recovered in msgs[0]["content"] and
          motors.has_depth_context(history,msgs) and not motors.has_depth_context(history,msgs[-1:]),"Continuidade ChatGPT")
    request=motors.montar_payload(cfg,oa.MODEL,msgs,"think")
    request['tools']=defs
    wire,schemas=oa.build(request,[oa.message(m) for m in msgs])
    check(wire["store"] is False and wire["truncation"]=="disabled" and wire["input"][0]["content"]==msgs[0]["content"]
          and wire["reasoning"]["effort"]=="high" and set(schemas)==set(names),"Envelope Responses")
    negatives.append(expect_refusal(oa.AdapterError,lambda:oa.build(dict(request,store=True),wire["input"]),'Responses store'))
    negatives.append(expect_refusal(ValueError,lambda:motors.montar_mensagens(history,prefix,oa.MODEL,names,4096,4096,recovered),'OpenAI window'))
    # Never ask for a tokenizer download. Check bytes and the app's estimator only.
    openai={"model":oa.MODEL,"fixture_window":cfg.janela,"output_reserve":wire["max_output_tokens"],
        "wire_bytes":len(json.dumps(wire,ensure_ascii=False).encode()),"tools":names,"continuity":True,"store":wire["store"],
        "truncation":wire["truncation"],"prefix_sha256":digest(prefix.encode()),"tokens_measured":False}
    data=fields['MODELS']
    model_id='iald_nativa_v2_35b'
    model,=[v for k,v in zip(data.keys,data.values) if isinstance(k,ast.Constant) and k.value==model_id]
    cmd,=[v for k,v in zip(model.keys,model.values) if ast.literal_eval(k)=='cmd']
    items=[i.value if isinstance(i,ast.Constant) else None for i in cmd.elts]
    window=nat.configured_window({'cmd':items})
    retrieved=snap.pre_retrieve(fixture,max_bytes=20000)['prompt']
    text=snap.native_prefix+retrieved
    messages=nat.attach_context(history,text)
    check(messages[0]=={"role":"system","content":text} and messages[1:]==history, "Qwen contexto")
    payload={"messages":messages,"tools":defs,"max_tokens":val('NATIVA_MAX_SAIDA')}
    check('enable_thinking=True' in body('_set_native_chat_thinking') and 'reasoning_format' in body('_set_native_chat_thinking'), "Template nativo")
    payload.update(chat_template_kwargs={"enable_thinking":True},reasoning_format='deepseek')
    def fake(base,route,obj=None):
        if route=='/props':return {'default_generation_settings':{'n_ctx':window}}
        if route=='/apply-template':
            check(obj['messages']==messages and obj['chat_template_kwargs']['enable_thinking'] and obj['tools']==defs,"Entrada nativa")
            return {'prompt':'fixture'}
        check(route=='/tokenize' and obj['content']=='fixture',"Sem rede")
        return {'tokens':[1]*16}
    with patch.object(nat,'_local_json',side_effect=fake):
        counted=nat.check_text_window(payload,window)
        negatives.append(expect_refusal(nat.NativeContextError,lambda:nat.check_text_window(payload,payload['max_tokens']+256+15),"Qwen over budget"))
    with patch.object(nat,'_local_json',side_effect=OSError('synthetic')):
        negatives.append(expect_refusal(nat.NativeCounterUnavailable,lambda:nat.check_text_window(payload,window),'Qwen missing counter'))
    qwen={"config":model_id,"configured_window":window,"native_bytes":len(text.encode()),"output_reserve":payload["max_tokens"],
          "counter":"Simulado somente para verificar aceitação no limite e recusa. Janela servida e tokens reais não medidos.",
          "template_mock":counted["effective_window"]==window,"prefix_sha256":digest(snap.native_prefix.encode())}
    # Static compatibility boundary only. No calls to a trial or changes to its state.
    if "identity['manifest_sha256'] != _P10_RELEASE" in fixed:
        qwen["web_trial_guard"]={"line":next(i for i,line in enumerate(web.splitlines(),1) if "identity['manifest_sha256'] != _P10_RELEASE" in line),
              "matches_previous":val("_P10_RELEASE")==previous['manifest_sha256'],
              "matches_candidate":val("_P10_RELEASE")==snap.check()['manifest_sha256']}
    profiles={}
    for provider in list(pv.MODELS)+['mimo-flash']:
        flash=provider=='mimo-flash'
        mode='mimo' if flash else provider
        spec=pv.model_spec(mode,pv.MIMO_FLASH if flash else None)
        ms=pv.wire_messages(fixture,prefix,spec['label']+'\n'+recovered,provider=mode)
        tools=[] if flash else defs
        if flash:
            pv.validate_flash_text(ms,tools)
            negatives.append(expect_refusal(ValueError,lambda:pv.validate_flash_text(ms,defs),'MiMo Flash tools'))
        admission={"messages":ms,"tools":tools}
        reserve=spec['output'] if mode=='kimi' else pv.output_budget(admission,spec['output'])
        used=pv.check_window(admission,reserve)
        profiles[provider]={"bound":used,"reserve":reserve,"remaining_after_margin":pv.WINDOW-4096-reserve-used,"model":spec['model']}
    negatives.append(expect_refusal(ValueError,lambda:pv.output_budget({'messages':[{'role':'user','content':'z'*pv.WINDOW}]},16384),'shared over budget'))
    return {"synthetic_shared_with_readers":profiles,"chatgpt":openai,"qwen":qwen,"expected_refusals":negatives,
        "scope":"Casos sintéticos dos componentes locais, sem sessão real, credenciais, inferência, medição do servidor ou implantação."}
