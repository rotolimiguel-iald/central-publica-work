# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] o ensaio do EXECUTOR bn_v415.sh num mundo falso (pasta NOVA fora de work; C:\t\vb27): a copia do .sh reapontada, o esboco R3.6, o gerador da bateria e o iald.py SAO DE MENTIRA (scripts pequenos);
# os demais scripts do B(n) (util, delta, autorizacao, b3_recibo, evento, recibos, gravar_pino_bateria, saude) sao as COPIAS REAIS. Nada real e' tocado: a Bancada, o Nos e o quadro sao os do mundo falso. A unica leitura do sistema e' a do portao C do passo 11
# (Win32_Process do PID do recibo de mentira: ausente -> o portao recusa, como tem de recusar).
"""uso: python -I -B -X utf8 ensaio_executor_bn_v415.py <pasta de ensaio NOVA> ; grava RESULTADO_ENSAIO_EXECUTOR_BN_v415_<carimbo>.json ao lado e apaga o mundo."""
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

# Legacy fixture only. Never run the historical entry point on its own.
if not getattr(sys, "_legacy_fixture", False):
    raise SystemExit("Use run_legacy.py with -I -B -X utf8")
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ensaio_hermetico_bn_v415 as H  # noqa: E402

REAL_BN = H.REAL_BN
SH = shutil.which("sh") or r"C:\Program Files\Git\usr\bin\sh.exe"
HIST = H.HIST

ESB_FALSO = r'''# esboco R3.7 de mentira (ensaio do executor; desde 26/11 o pino esboco_R3_7): escreve um recibo com a forma que o b3_recibo_v415.py confere e imprime a linha JSON do esboco
import datetime, hashlib, json, os, sys
a = sys.argv[1:]
g = lambda k: a[a.index(k) + 1] if k in a else None
modo, saida = g("--modo"), g("--saida")
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json.dump(a, open(os.path.join(V, "fakes", "esb_args_%s.json" % modo), "w"))
if os.environ.get("FAKE_ESB_FALHA"):
    print("{}"); sys.exit(1)
pins = json.load(open(os.path.join(V, "PINOS_BN_v415.json"), encoding="utf-8"))
pre = pins["recibo_pre_selo"]
bu = os.environ["FAKE_BU"]
dep = "B22-v415-20261125-R1"
t17 = {"id": "T17_LEAN_KERNEL", "resultado": "PASSA", "detalhe": "recibo do kernel (KERNEL_RECIBO_R3_7) de mentira; " + pins["residuo_fora_do_manifesto"]["frase"], "kernel_recibo": {"contrato": "KERNEL_RECIBO_R3_7"}}
r = {"modo": modo, "fase": "pos_selo", "versao_alvo": "v415", "bateria_resultado": {"veredito": "BATERIA_PASSA", "testes": [t17]}, "script_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest(),
     "manifesto_anterior": {"version": "v413", "deployment_id": "B21-v413-GPU3", "sha256": "c" * 64},
     "manifesto_novo": {"deployment_id": dep, "sha256": "e" * 64}, "recibo_pre_selo": {"sha256": pre["sha256"]}, "salto": None, "fim_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
     "bateria": {"pinos_da_versao": {"versao": "v415", "declarados": True, "conferidos_contra_o_nos_lido": True}}}
if modo == "ensaio":
    r["veredito"] = "REPINADA_B22__ENSAIO__NADA_GRAVADO_NA_BANCADA"
else:
    um = hashlib.sha256(open(g("--nos") + "\\um.py", "rb").read()).hexdigest()
    sl = hashlib.sha256(open(g("--nos") + "\\um_absoluto_selo.json", "rb").read()).hexdigest()
    man = {"deployment_id": dep, "canonical": {"version": "v415", "script": {"sha256": um}, "seal": {"sha256": sl}}}
    open(bu, "w", encoding="utf-8").write(json.dumps(man, indent=1))
    ms = hashlib.sha256(open(bu, "rb").read()).hexdigest()
    ev = [json.loads(l) for l in open(os.environ["FAKE_QUADRO"], encoding="utf-8").read().splitlines() if l.strip()]
    e = [x for x in ev if str(x["seq"]) == g("--evento")][0]
    assert e["hash"].startswith(g("--evento-hash")), "hash do evento"
    r.update(veredito="REPINADA_B22__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO", manifesto_novo={"deployment_id": dep, "sha256": ms},
             aplicacao={"pos_conferencia": {"ok": True, "canonical_version": "v415", "deployment_id": dep, "canonical_manifest_sha256": ms}}, evento_c1={"evento": e["seq"], "verificado": True, "hash": e["hash"]})
os.makedirs(saida, exist_ok=True)
p = os.path.join(saida, "RECIBO_SINCRONIZACAO_v415_%s.json" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
open(p, "w", encoding="utf-8").write(json.dumps(r, indent=1))
print(json.dumps({"veredito": r["veredito"], "recusa": None, "recibo": p, "recibo_sha256": hashlib.sha256(open(p, "rb").read()).hexdigest()}))
'''
GER_FALSO = r'''import json, sys
a = sys.argv[1:]
g = lambda k: a[a.index(k) + 1]
open(g("--saida"), "w").write(json.dumps({"versao": "VINCULO-ensaio", "testes": []}))
open(g("--pino-saida"), "w").write(json.dumps({"um_py": "ensaio"}))
print("bateria de mentira gerada")
'''


def reg(nome, ok, obs=None):
    return H.reg("executor", nome, ok, obs)


def sh(script, env_extra=None, de=None, ate=None):
    env = dict(os.environ)
    env["PATH"] = r"C:\Program Files\Git\usr\bin;" + env.get("PATH", "")
    for k in ("CHAIN_DE", "CHAIN_ATE", "B3_AUTORIZADO", "EVENTO", "EVENTO_HASH", "V415_ENTREGA_DIR"):
        env.pop(k, None)
    if de:
        env["CHAIN_DE"] = de
    if ate:
        env["CHAIN_ATE"] = ate
    env.update(env_extra or {})
    r = subprocess.run([SH, script], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, stdin=subprocess.DEVNULL, timeout=300)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main():
    R = os.path.abspath(sys.argv[1])
    assert not os.path.exists(R), "a pasta de ensaio tem de ser NOVA: %s" % R
    os.makedirs(R)
    t0 = time.time()
    try:
        M = H.Mundo(os.path.join(R, "mundo"), REAL_BN)
        P, D, U, AU = M.P, M.D, M.U, M.AU
        V = P["V"]
        BNp = P["BN"]
        for n in ("bn_v415.sh",):
            t = open(os.path.join(REAL_BN, n), "rb").read().decode("utf-8")
            marca = 'B="/c/IALD/Central de Patentes/work/cadeia_de_selo/v415/bancada"'
            assert t.count(marca) == 1
            H.w(os.path.join(BNp, n), t.replace(marca, 'B="%s"' % ("/" + BNp[0].lower() + BNp[2:].replace("\\", "/"))))
        # Keep the actual shell and its guards. Model the two OS inputs in this copy only.
        util = os.path.join(BNp, "util_bn_v415.py")
        text = open(util, "rb").read().decode("utf-8")
        for anchor, stub in [
            ("def porta_aberta(porta, timeout=1.5):", "    assert int(porta) == 18799\n    return False"),
            ("def _ps(cmd, timeout=60):", """    assert "Win32_Process" in cmd and "ProcessId=987654'" in cmd
    return 0, "AUSENTE", "" """),
        ]:
            assert text.count(anchor) == 1
            text = text.replace(anchor, anchor + "\n" + stub)
        compile(text, util, "exec")
        H.w(util, text)
        sh_p = os.path.join(BNp, "bn_v415.sh")
        sandbox_quadro = D.QUADRO
        envb = {"FAKE_QUADRO": sandbox_quadro, "FAKE_BU": D._BANCADA_CONTRATOS, "G1_RAIZ_CEN": P["CEN"]}
        # os arquivos de mentira e o PINOS_BN
        fk = os.path.join(V, "fakes")
        esb, ger, drv, base, kman, selo_a, pre, cri, kr = (os.path.join(fk, n) for n in ("esb.py", "ger.py", "drv.py", "base.json", "kman.json", "selo_a.json", "pre.json", "cri.json", "kr.json"))
        esb6, decl = os.path.join(fk, "esb_r36.py"), os.path.join(fk, "residuo.json")   # [26/11] o R3.6 de mentira FALHA se for chamado: o pos-selo chama o esboco_R3_7 (esb)
        H.w(esb, ESB_FALSO)
        H.w(esb6, 'print("{}")\nraise SystemExit(9)\n')
        H.jw(decl, {"esquema": "iald.residuo_fora_do_manifesto/v1", "sairam_do_manifesto": [{"caminho": "_check_damming.lean"}]})
        H.w(os.path.join(V, "fakes_dummy"), "x")
        for p in (ger, ):
            H.w(p, GER_FALSO)
        for p in (drv, base, kman, selo_a, cri):
            H.w(p, json.dumps({"fake": os.path.basename(p)}))
        arv = os.path.join(fk, "arvore")
        os.makedirs(arv)
        KR_R37 = {"contrato": "KERNEL_RECIBO_R3_7", "arvore": arv, "pedras": [], "residuo_fora_do_manifesto": {"declaracao": {"path": decl, "sha256": H.shaf(decl)}, "arquivos": {"_check_damming.lean": "d" * 64}}}
        H.jw(kr, KR_R37)
        H.jw(pre, {"manifesto_anterior": {"sha256": "c" * 64, "deployment_id": "B21-v413-GPU3", "version": "v413"}})
        pin = lambda p, **kw: dict({"path": p, "sha256": H.shaf(p), "bytes": os.path.getsize(p)}, **kw)

        def pinos(**troca):
            d = {"esboco_R3_6": pin(esb6), "esboco_R3_7": pin(esb), "residuo_fora_do_manifesto": pin(decl, caminhos=["_check_damming.lean"], frase="RESIDUO FORA DO MANIFESTO (R3.7): _check_damming.lean"),
                 "gerador_bateria": pin(ger), "driver_t12_t14": pin(drv), "bateria_base_R2": pin(base), "kernel_recibo": pin(kr), "criterios": pin(cri), "candidato": pin(P["um"]), "candidato_json": pin(base),
                 "recibo_pre_selo": dict(pin(pre), utilizavel_como_recibo_pre_selo_do_B_n=True, veredito=D.VEREDITO_PRE_SELO, bancada_pina={"deployment_id": "B21-v413-GPU3"}), "selo_anterior_v413": pin(selo_a), "kernel_manifesto_anterior_v413": pin(kman),
                 "delta_bn": pin(os.path.join(BNp, "delta_bn_v415.py")), "util_bn": pin(os.path.join(BNp, "util_bn_v415.py")), "autorizacao_bn": pin(os.path.join(BNp, "autorizacao_bn_v415.py")), "pendentes": []}
            d.update(troca)
            H.jw(D.PINOS_BN_ARQ, d)
        # nos / rodada
        H.w(os.path.join(P["NOS"], "rodada_v415_stdout.txt"), "linha\nRITO_RC=0\nLANCADOR_RC=0 RODADA_ID=" + "a" * 32 + "\n")
        # ---- guardas e AGUARDA
        rc, o = sh(sh_p, envb, "10", "10")
        reg("passo 10 sem a conferencia A de hoje (portao C) -> rc 20 AGUARDA", rc == 20 and "portao C" in o, (rc, o[-300:]))
        saude = {"contrato": "SAUDE_BANCADA", "bancada": D.PRODUCAO, "veredito": "NO_AR_CONTRATO_VELHO", "quando": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
        H.jw(os.path.join(D.SAUDE_DIR, "SAUDE_BANCADA_%s_100000.json" % datetime.date.today().strftime("%Y%m%d")), saude)
        os.remove(D.PINOS_BN_ARQ) if os.path.exists(D.PINOS_BN_ARQ) else None
        rc, o = sh(sh_p, envb, "10", "10")
        reg("passo 10 sem o PINOS_BN_v415.json -> rc 20 AGUARDA", rc == 20 and "PINOS_BN_v415.json" in o, (rc, o[-300:]))
        pinos(cadeia_de_selos=pin(base))
        rc, o = sh(sh_p, envb, "10", "10")
        reg("PINOS_BN com o pino cadeia_de_selos (salto) -> rc 1 PARADA", rc == 1 and "cadeia_de_selos" in o, (rc, o[-300:]))
        pinos(candidato=pin(base))
        rc, o = sh(sh_p, envb, "10", "10")
        reg("pino candidato != o um.py do Nos -> rc 1 PARADA", rc == 1 and "candidato" in o, (rc, o[-300:]))
        pinos(pendentes=["criterios"])
        rc, o = sh(sh_p, envb, "10", "10")
        reg("PINOS_BN com pendentes -> rc 20 AGUARDA", rc == 20 and "pendentes" in o, (rc, o[-300:]))
        pinos()
        H.w(ger, GER_FALSO + "# adulterado\n")
        rc, o = sh(sh_p, envb, "10", "10")
        reg("o gerador da bateria diverge do pino -> rc 1 PARADA", rc == 1 and "diverge" in o, (rc, o[-300:]))
        H.w(ger, GER_FALSO)
        rc, o = sh(sh_p, envb, "10", "10")
        reg("passo 10 com tudo no lugar -> rc 0, bateria gerada por script, esboco em ENSAIO sem cadeia", rc == 0 and "ENSAIO pos-selo" in o and os.path.exists(os.path.join(D.BATERIA_POS_SELO_DIR, "PINOS_BATERIA_v415.json")), (rc, o[-500:]))
        args = json.load(open(os.path.join(fk, "esb_args_ensaio.json")))
        reg("o esboco foi chamado com --versao v415 --fase pos_selo --modo ensaio, --selo-anterior e --kernel-manifesto-anterior da v413, e SEM --cadeia-de-selos",
            args[args.index("--versao") + 1] == "v415" and "--cadeia-de-selos" not in args and args[args.index("--selo-anterior") + 1] == selo_a and args[args.index("--kernel-manifesto-anterior") + 1] == kman and "--cadeia-de-selos-sha256" not in args and args[args.index("--modo") + 1] == "ensaio", args)
        rc, o = sh(sh_p, envb, "10", "10")
        reg("passo 10 repetido: a bateria nao e' gerada de novo (pino ao lado conferido) e o ensaio passa", rc == 0 and "GERADA por script" not in o, (rc, o[-300:]))
        rc, o = sh(sh_p, dict(envb, FAKE_ESB_FALHA="1"), "10", "10")
        reg("o esboco reprova (rc 1) -> o executor PARA com rc 1", rc == 1 and "ENSAIO reprovou" in o, (rc, o[-300:]))
        rc, o = sh(sh_p, envb, "10", "10")
        reg("depois da reprovacao, o passo 10 refeito passa (rc 0): o stdout do ensaio vale o ultimo", rc == 0, (rc, o[-300:]))
        # [26/11] o esboco do pos-selo e' o R3.7 (o R3.6 de mentira sai 9 se chamado), o pino do residuo e o recibo do kernel R3_7
        reg("o executor chamou o esboco_R3_7 (o esboco_R3_6 de mentira sairia 9) e o b3_recibo conferiu o script e o T17 com o residuo", rc == 0 and "RESIDUO FORA DO MANIFESTO (R3.7): _check_damming.lean" in o, (rc, o[-400:]))
        H.jw(D.PINOS_BN_ARQ,{k_: v_ for k_, v_ in json.load(open(D.PINOS_BN_ARQ, encoding="utf-8")).items() if k_ != "esboco_R3_7"})
        rc, o = sh(sh_p, envb, "10", "10")
        reg("PINOS_BN sem o pino esboco_R3_7 -> rc 20 AGUARDA", rc == 20 and "esboco_R3_7" in o, (rc, o[-300:]))
        pinos()
        H.jw(kr, dict(KR_R37, contrato="KERNEL_RECIBO_R3_2"))
        pinos()
        rc, o = sh(sh_p, envb, "10", "10")
        reg("recibo do kernel R3_2 com o residuo pinado -> rc 1 PARADA (o esboco R3.7 recusaria a remocao)", rc == 1 and "KERNEL_RECIBO_R3_7" in o, (rc, o[-300:]))
        H.jw(kr, dict(KR_R37, residuo_fora_do_manifesto={"declaracao": {"path": decl, "sha256": "e" * 64}, "arquivos": {"_check_damming.lean": "d" * 64}}))
        pinos()
        rc, o = sh(sh_p, envb, "10", "10")
        reg("recibo do kernel R3_7 que cita outra declaracao -> rc 1 PARADA", rc == 1 and "KERNEL_RECIBO_R3_7" in o, (rc, o[-300:]))
        H.jw(kr, KR_R37)
        pinos()
        rc, o = sh(sh_p, envb, "10", "10")
        reg("restaurado o recibo do kernel R3_7, o passo 10 volta a passar (rc 0)", rc == 0, (rc, o[-300:]))
        # ---- 10a: sem o recibo da parada -> AGUARDA; com ele -> ok
        rc, o = sh(sh_p, envb, "10a", "10a")
        reg("10a sem o recibo da parada -> rc 20 AGUARDA", rc == 20 and "recibo da PARADA" in o, (rc, o[-300:]))
        env_aut = M.autorizar()
        st = H.fake_sistema(M, escuta=False)
        st["vivo"] = False
        assert H.sem_aut(M.m["recibo_parada_v415"].main, 0, [], dict(env_aut, V415_PARADA="registrar_pid_parado", V415_PID_PARADO="4242", V415_PID_PARADO_CRIADO="2026-11-22T06:44:01")) is None
        rc, o = sh(sh_p, envb, "10a", "10a")
        reg("10a com o recibo da parada e a porta fechada -> rc 0", rc == 0 and "porta fechada" in o, (rc, o[-300:]))
        # ---- 10b
        rc, o = sh(sh_p, envb, "10b", "10b")
        reg("10b sem B3_AUTORIZADO=sim -> rc 20 AGUARDA (nao aplica)", rc == 20 and "nao esta autorizado" in o, (rc, o[-300:]))
        rc, o = sh(sh_p, dict(envb, B3_AUTORIZADO="sim"), "10b", "10b")
        reg("10b autorizado mas sem EVENTO/EVENTO_HASH -> rc 20 AGUARDA", rc == 20 and "EVENTO" in o, (rc, o[-300:]))
        r = subprocess.run([H.PY, "-I", "-B", "-X", "utf8", os.path.join(BNp, "evento_c1_b3_v415.py")], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
        ev = dict(x.split("=") for x in [l for l in r.stdout.splitlines() if l.startswith("EVENTO=")][-1].split()) if "EVENTO=" in r.stdout else {}
        reg("o evento c1 e' anotado depois do ensaio e imprime EVENTO= e EVENTO_HASH=", r.returncode == 0 and "EVENTO" in ev and "EVENTO_HASH" in ev, (r.returncode, r.stdout[-300:], r.stderr[-300:]))
        rc, o = sh(sh_p, dict(envb, B3_AUTORIZADO="sim", EVENTO=ev.get("EVENTO", "0"), EVENTO_HASH="0" * 16), "10b", "10b")
        reg("10b com o hash do evento errado -> rc 1 PARADA (o evento nao confere no livro)", rc == 1 and "nao confere no livro" in o, (rc, o[-300:]))
        rc, o = sh(sh_p, dict(envb, B3_AUTORIZADO="sim", EVENTO=ev["EVENTO"], EVENTO_HASH=ev["EVENTO_HASH"]), "10b", "10b")
        args = json.load(open(os.path.join(fk, "esb_args_aplicar.json"))) if os.path.exists(os.path.join(fk, "esb_args_aplicar.json")) else []
        reg("10b com tudo: rc 0, esboco em APLICAR com --evento e --evento-hash, saida em bancada_B3 (pasta nova), sem cadeia", rc == 0 and args and args[args.index("--modo") + 1] == "aplicar" and args[args.index("--evento") + 1] == ev["EVENTO"] and "--cadeia-de-selos" not in args
            and os.path.isdir(os.path.join(V, "bancada_B3")) and args[args.index("--saida") + 1].endswith("bancada_B3"), (rc, o[-500:], args))
        # ---- 10c e 11
        rc, o = sh(sh_p, envb, "10c", "10c")
        reg("10c sem o recibo do religamento -> rc 20 AGUARDA", rc == 20 and "RELIGAMENTO" in o, (rc, o[-300:]))
        rc, o = sh(sh_p, envb, "11", "11")
        reg("11 sem o recibo do religamento -> rc 20 AGUARDA", rc == 20, (rc, o[-300:]))
        rec_rel = {"versao_servida": "v415", "pid": 987654, "hora": "x", "manifesto_sha256": "m"}
        H.jw(os.path.join(D.SERVICO_DIR, "RECIBO_RELIGAMENTO_v415.json"), rec_rel)
        rc, o = sh(sh_p, envb, "10c", "10c")
        reg("10c com o recibo do religamento -> rc 0", rc == 0, (rc, o[-300:]))
        rc, o = sh(sh_p, envb, "11", "11")
        reg("11: o PID do recibo do religamento nao esta' vivo como um_bancada.py (portao C) -> rc 1 PARADA", rc == 1 and "portao C" in o, (rc, o[-300:]))
        rc, o = sh(sh_p, dict(envb, ), "99", "99")
        reg("CHAIN_DE desconhecido -> rc 1", rc == 1 and "desconhecido" in o, (rc, o[-200:]))
    finally:
        res = {"contrato": "ENSAIO_EXECUTOR_BN_v415", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "segundos": round(time.time() - t0), "n": len(HIST), "passa": sum(1 for h in HIST if h["ok"]), "falha": sum(1 for h in HIST if not h["ok"]),
               "testes": HIST, "escopo": "hermetico: mundo falso; esboco, gerador e iald de mentira; nada real e' parado, lancado, sondado ou gravado"}
        H.jw(os.path.join(AQUI, "RESULTADO_ENSAIO_EXECUTOR_BN_v415_%s.json" % time.strftime("%Y%m%d_%H%M%S")), res)
        shutil.rmtree(R, ignore_errors=True)
    for h in HIST:
        if not h["ok"]:
            print("FALHA", h["suite"], "|", h["teste"], "|", h["obs"])
    print("RESULTADO: %d/%d passam em %d s" % (res["passa"], res["n"], res["segundos"]))
    return 0 if res["falha"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
