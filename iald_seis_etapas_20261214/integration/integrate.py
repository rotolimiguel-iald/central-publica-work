from pathlib import Path
import hashlib,ast
base=Path(__file__).resolve().parent
def sub(t,old,new,expected=1):
    if t.count(old)!=expected:raise ValueError('anchor',old,t.count(old))
    return t.replace(old,new)
def update_router(t):
    t=sub(t,'media_budget_options=None,science_snapshot=None):','media_budget_options=None,science_snapshot=None,pilot_user=None):')
    t=sub(t,"    transport_headers={'Content-Type':'application/json', **admission['transport_headers']}",'''    import iald_pilot
    pilot_active=not worker and not validation_probe and iald_pilot.allowed(pilot_user,'jev')
    note=iald_pilot.pins(pilot_user,science_snapshot,prompt) if pilot_active and not multimodal else None
    included=iald_pilot.attach(body,note,jev_control)
    transport_headers={'Content-Type':'application/json', **admission['transport_headers']}''')
    t=sub(t,"    save();start=time.monotonic()",'''    if note:
        record['pilot_pins']=note
        record['pilot_projection']=included
    save();start=time.monotonic()''')
    t=sub(t,"        chosen=preferred\n",'''        if pilot_active:
            record['pilot_decision']=iald_pilot.decision(preferred_pool,chosen,preferred,task,identities)
        chosen=preferred
''')
    t=sub(t,"    return text\n\n\ndef bind_scope(",'''    if receipt.get('pilot_pins'):
        from iald_pilot_catalog import instructions
        text += instructions(receipt['pilot_pins'])
    return text


def bind_scope(''')
    return t
def update_web(t,wire):
    t=sub(t,'import iald_native_activity  #',"""import iald_pilot

def _pilot_identity(user):
    record=load_users_estrito().get(user)
    if not operator_bench.is_operator(record,user) or not record.get('created'):
        return None
    material='iald-account:'+user+':'+str(record['created'])
    return hashlib.sha256(material.encode('utf-8')).hexdigest()

iald_pilot.register(app,lookup=_pilot_identity,guard=_identificacao_json_post)
import iald_native_activity  #""")
    t=sub(t,'    recovery = _recovery or app_recovery.Recovery(req_json, MOTORES_CFG)',"""    import time as _pilot_time
    _pilot_start = _pilot_time.monotonic()
    recovery = _recovery or app_recovery.Recovery(req_json, MOTORES_CFG)""")
    t=sub(t,'app_router.choose(routing_prompt,candidates,operator_context=operator_context,',"""app_router.choose(routing_prompt,candidates,operator_context=operator_context,
            pilot_user=user if iald_pilot.allowed(user,'jev') else None,""")
    t=sub(t,'        routing_instruction=app_router.route_instruction(receipt)',"""        if receipt.get('pilot_pins') and not iald_pilot.allowed(user,'jev'):
            raise PermissionError('Pilot authorization changed')
        routing_instruction=app_router.route_instruction(receipt)""")
    t=sub(t,"        if _recovery is None and isinstance(response,Response) and response.mimetype=='text/event-stream':","""        if receipt.get('pilot_decision'):
            response=iald_pilot.observe(response,user,receipt,_pilot_start)
        if _recovery is None and isinstance(response,Response) and response.mimetype=='text/event-stream':""")
    t=sub(t,'pre_retrieve(client)',"pre_retrieve(client,pilot=iald_pilot.allowed(user,'memory'))",2)
    t=sub(t,'pre_retrieve(mensagens)',"pre_retrieve(mensagens,pilot=iald_pilot.allowed(user,'memory'))")
    t=sub(t,'pre_retrieve(payload.get("messages") or [], max_bytes=20000)',"""pre_retrieve(payload.get("messages") or [], max_bytes=20000,pilot=iald_pilot.current('memory'))""")
    t=sub(t,'import iald_wallet_routes\n',wire.split('# Anchor 2')[0].strip()+'\n\nimport iald_wallet_routes\n')
    t=sub(t,"'app/iald_transport.mjs',","'app/iald_transport.mjs', 'app/iald_pilot_wire.mjs',",2)
    token='        CHAT_JOBS().purge(username)'
    parts=t.split(token)
    assert len(parts)==3
    t=parts[0]
    for i,row in enumerate(['conta','USERS[username]']):
        t+="        if username == 'luiz':\n            material = 'iald-account:' + username + ':' + str("+row+".get('created', 'legacy'))\n            PILOT_WIRE.blocks.purge(hashlib.sha256(material.encode('utf-8')).hexdigest())\n"+token+parts[i+1]
    return t
def update_client(t,wire):
    t=sub(t,'      byteTransport = negotiated;\n    }\n  }','      byteTransport = negotiated;\n    }\n    return session;\n  }')
    t=sub(t,'\n    await verifyAccount(scope, signal);','\n    const wireSession = await verifyAccount(scope, signal);')
    start=t.index('    const prepared = byteTransport')
    stop=t.index('\n',t.index(': { body: fullJSON };',start))
    return t[:start]+wire[wire.index('    let prepared;'):].rstrip()+t[stop:]
