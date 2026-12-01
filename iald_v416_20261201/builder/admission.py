"""Exercise local admission policies on a synthetic text turn, with no external API."""
import json
import runpy
import sys
from pathlib import Path
from build import APP, WORK, MISSION, cfg, catalog, output, read, pin, digest, dump, immutable

def local_only(event,args):
    if event in ("socket.connect","socket.getaddrinfo"):
        address=args[1][0] if event=="socket.connect" else args[0]
        if address!="127.0.0.1":
            raise RuntimeError("External network disabled during offline admission")
    if event=="open" and isinstance(args[0],(str,bytes)):
        name=Path(args[0]).name.casefold()
        if name==".env" or name.startswith(".env.") or name in ("iald_stack_v7.py","iald_psion_state.json"):
            raise RuntimeError("Confidential source excluded")

def openai_fixture(snap, question, tools):
    import iald_motores as motors
    import iald_memoria_canonica as canon
    # Repeat the documented numeric fixture, without loading production secrets.
    previous=MISSION.parent/"iald_v415_20261126/builder/OPENAI_ADMISSION.json"
    baseline=read(previous)
    plans={r["plan"]:r for r in baseline["requests"]}
    settings={"IALD_OPENAI_MODELO":plans["assinante"]["model"],"IALD_OPENAI_MODELO_OPERADOR":plans["operador"]["model"],
              "IALD_OPENAI_JANELA":str(baseline["configured_window"]),"IALD_OPENAI_MAX_SAIDA":str(plans["assinante"]["output"])}
    for plan,row in plans.items():
        settings["IALD_PLANO_"+plan.upper()+"_MAX_SAIDA"]=str(row["output"])
    config=motors.carregar_config(lambda k: settings.get(k,""))
    retrieval=snap.pre_retrieve(question)["prompt"]
    names=[t["function"]["name"] for t in tools]
    out={}
    for plan,row in plans.items():
        window=motors.janela_do_plano(config,plan)
        if plan==motors.GRATUITO:
            prefix_tokens=max(motors.estimar_tokens(snap.prefix),canon.payload_tokens({"messages":[{"role":"developer","content":snap.prefix}]}))
            window=min(config.janela,prefix_tokens+motors.JANELA_GRATUITO)
        reserve=row["output"]
        try:
            msgs,meta=motors.montar_mensagens(question,snap.prefix,row["model"],names,window,reserve,retrieval)
        except ValueError as exc:
            out[plan]={"admitted":False,"reason":str(exc),"window":window,"reserve":reserve}
            continue
        wire=motors.montar_payload(config,row["model"],msgs,modo="think" if config.planos[plan]["pensar"] else "fast",max_tokens=reserve,ferramentas=tools)
        count=canon.payload_tokens(wire)
        assert msgs[-1]==question[0] and retrieval in msgs[0]["content"] and msgs[0]["content"].startswith(snap.prefix) and meta["descartadas"]==0
        out[plan]={"admitted":count+reserve<=window,"input":count,"window":window,"reserve":reserve,"model":row["model"],"payload_sha256":digest(dump(wire))}
    return {"settings_fixture":pin(previous),"plans":out}

def main():
    sys.addaudithook(local_only)
    from iald_science_snapshot import ScienceSnapshot
    from iald_native_memory import check_text_window,NativeContextError,NativeCounterUnavailable
    import iald_app_providers as shared
    import iald_kernel
    pkg=output()/"package"
    snap=ScienceSnapshot.capture(pkg/"release.json")
    identity=snap.check()
    assert read(WORK/"RECOVERY.json")["identity"]==identity
    question=[{"role":"user","content":"Qual a versão científica carregada?"}]
    tools=iald_kernel.tool_definitions()
    retrieved=snap.pre_retrieve(question,max_bytes=120000)["prompt"]
    providers={}
    for key,spec in shared.MODELS.items():
        wire=shared.wire_messages(question,snap.prefix+retrieved,provider=key)
        body={"model":spec["model"],"messages":wire}
        if key!="kimi":
            body["tools"]=tools
        reserve=shared.output_budget(body,spec["output"])
        body["max_tokens"]=reserve
        providers[key]={"input_utf8_bound":shared.check_window(body,reserve),"reserve":reserve,"window":shared.WINDOW,
                        "payload_sha256":digest(dump(body)),"model":spec["model"]}
    native=snap.pre_retrieve(question,max_bytes=20000)["prompt"]
    payload={"model":"local","messages":[{"role":"system","content":snap.native_prefix+native},*question],"tools":tools,"max_tokens":4096}
    try:
        measured={"status":"ADMITTED",**check_text_window(payload,32768)}
    except (NativeContextError, NativeCounterUnavailable) as exc:
        measured={"status":"REFUSED_OR_UNAVAILABLE","reason":str(exc)}
    measured.update(payload_sha256=digest(dump(payload)),retrieval_limit=20000)
    op=openai_fixture(snap,question,tools)
    r2_pins=APP/"iald_r2_pins.json"
    r2_identity=read(r2_pins)["science_identity"]
    r2={"pins":pin(r2_pins),"required_release":r2_identity["release"],"identity_matches":r2_identity==identity}
    # v410 tool in its offline mode only, with audit hooks forbidding external connections.
    n=pkg/"native"
    counter=cfg["tools"]["count"]
    assert pin(counter["path"])["sha256"]==counter["sha256"]
    if not (n/"PREFLIGHT.json").exists():
        sys.argv=[counter["path"],"--release",str(pkg/"release.json"),"--output",str(n)]
        runpy.run_path(counter["path"],run_name="__main__")
    pre=read(n/"PREFLIGHT.json")
    assert pre["identity"]==identity and pre["generation"] is False
    assert {(r["package"],r["phase"]) for r in pre["requests"]}=={(k,p) for k in ("haiku55","sonnet") for p in ("permanent","whole_request")}
    assert len({r["request_sha256"] for r in pre["requests"]})==4
    for r in pre["requests"]:
        assert (n/r["package"]/"prefix.md").read_bytes()==snap.prefix.encode() and digest(snap.prefix.encode())==r["prefix_sha256"]
    assert not list(n.rglob("*_intent.json")) and not list(n.rglob("*_result.json"))
    baseline=read(WORK/"BUILD.json")["baseline"]
    assert pin(catalog)==baseline
    data={"identity":identity,"shared":providers,"local_native":measured,"openai_offline":op,"R2":r2,
          "anthropic":{"status":"PREFLIGHT_ONLY","prepared_requests":4,"inputs":pin(n/"PREFLIGHT.json")},
          "scope":"Ensaio textual sintético. OpenAI usa parâmetros públicos do fixture v415. R2 depende de identidade própria. Admissão por conta e histórico em produção requer o pedido real."}
    immutable(WORK/"OFFLINE_ADMISSION.json",dump(data))
    receipts={name:pin(WORK/name) for name in ("PUBLIC_INPUTS.json","BUILD.json","QUALIFIERS.json","RECOVERY.json","OFFLINE_ADMISSION.json")}
    immutable(WORK/"BUILDER_DELIVERY.json",dump({"status":"CANDIDATO_OFFLINE","unit":"F9.APP_BANCADA_V416_20261201","candidate":str(pkg.parent),
              "identity":identity,"manifest":pin(pkg/"release.json"),"reference":pin(MISSION/"SESSION_REFERENCE.json"),
              "receipts":receipts,"builder_only":True,"remaining":["conferência independente","admissão externa de Claude pendente","decisão e ativação da coordenação"]}))
    print("OFFLINE_CANDIDATE",measured["status"],{k:v["admitted"] for k,v in op["plans"].items()},"R2",r2["identity_matches"])
if __name__=="__main__":
    main()
