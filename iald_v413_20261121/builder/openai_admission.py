"""Offline app admission with only non-secret numeric/model settings requested."""
import ast
import os
from pathlib import Path
import re
import sys

from build import WORK, APP, package, read, immutable, dump, evidence

sys.path.insert(0, str(APP))
import iald_kernel
import iald_motores as motors
import iald_memoria_canonica as canon
from iald_science_snapshot import ScienceSnapshot


def safe_settings():
    # Load the installed configuration accessor in isolation. Importing the entire
    # web process would acquire operational resources belonging to the live app.
    source = APP / "iald_web_server.py"
    tree = ast.parse(source.read_bytes())
    function, = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_segredo"]
    env = {"os": os, "__file__": str(source)}
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(source), "exec"), env)
    keys = {"IALD_OPENAI_JANELA", "IALD_OPENAI_MAX_SAIDA", "IALD_OPENAI_MAX_SAIDA_PENSAR",
            "IALD_OPENAI_MODELO", "IALD_OPENAI_MODELO_OPERADOR"}
    keys.update("IALD_PLANO_" + plan.upper() + "_MAX_SAIDA" for plan in motors.PLANOS)
    def setting(name):
        if name not in keys:
            return ""
        value = env["_segredo"](name)
        pattern = r"[a-z0-9][a-z0-9.:-]{1,64}" if "MODELO" in name else r"[0-9]{1,9}"
        if value and not re.fullmatch(pattern, value):
            raise ValueError("Unsupported non-secret configuration value")
        return value
    assert setting("IALD_OPENAI_JANELA"), "No explicit OpenAI window observed"
    return motors.carregar_config(setting)


def main():
    cfg = safe_settings()
    c = package.parent
    prompt = [{"role":"user","content":"Qual a versão científica carregada?"}]
    def measure(manifest):
        snap = ScienceSnapshot.capture(manifest)
        return snap, measure_plans(cfg, snap, prompt)
    snap, rows = measure(c / "package/release.json")
    old_manifest = read(APP / 'iald_nucleo_fixo.json')['science_snapshot']['path']
    old, previous_rows = measure(old_manifest)
    report = {"release":dict(snap.identity),"configured_window":cfg.janela,"requests":rows,
              "previous_release":dict(old.identity),"previous_requests":previous_rows,
              "tools":"kernel","generation_calls":0,"source":evidence(APP / "iald_web_server.py"),
              "scope":"Offline configuration loader and installed request builder/tokenizer. Synthetic text turn and kernel tools. No server session, credential or provider request."}
    immutable(WORK / "OPENAI_ADMISSION.json",dump(report))
    print(rows,previous_rows)


def measure_plans(cfg, snap, prompt):
    retrieval = snap.pre_retrieve(prompt)["prompt"]
    tools = iald_kernel.tool_definitions()
    names = [tool["function"]["name"] for tool in tools]
    rows = []
    for plan in motors.PLANOS:
        model = motors.modelo_para({"plano":plan, "admin":plan == motors.OPERADOR}, cfg)
        window = motors.janela_do_plano(cfg, plan)
        if plan == motors.GRATUITO:
            prefix_tokens = max(motors.estimar_tokens(snap.prefix),
                                canon.payload_tokens({"messages":[{"role":"developer","content":snap.prefix}]}))
            window = min(cfg.janela, prefix_tokens + motors.JANELA_GRATUITO)
        plan_output = cfg.planos[plan]["max_saida"]
        mode = "think" if cfg.planos[plan]["pensar"] else "fast"
        output = min(cfg.max_saida_pensar, int(plan_output * max(cfg.max_saida_pensar / cfg.max_saida, 1))) if mode == "think" else min(cfg.max_saida, plan_output)
        try:
            messages, meta = motors.montar_mensagens(prompt, snap.prefix, model, names, window, output, retrieval)
        except ValueError as exc:
            rows.append({"plan":plan,"model":model,"mode":mode,"window":window,"output":output,"admitted":False,"error":str(exc)})
            continue
        wire = motors.montar_payload(cfg, model, messages, modo=mode, max_tokens=output, ferramentas=tools)
        tokens = canon.payload_tokens(wire)
        rows.append({"plan":plan,"model":model,"window":window,"output":output,"input":tokens,
                     "complete":messages[-1] == prompt[0] and messages[0]["content"].startswith(snap.prefix)
                                and retrieval in messages[0]["content"] and meta["descartadas"] == 0,
                     "admitted":tokens + output <= window})
    return rows


if __name__ == "__main__":
    main()
