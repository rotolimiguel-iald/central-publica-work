# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/recibo_religamento_v413.py (a identidade servida contra o Nos e contra o recibo do APLICAR; o recibo do APLICAR achado tambem numa repeticao; os logs; o
# recibo que RECUSA e deixa o processo), com as diferencas da v415: (a) quem RELIGA e' o LANCADOR DA CASA (C:\IALD\Bancada_Um\ferramentas\iniciar_persistente.py, o de 22/11: sobe sempre no modo da placa, tira CUDA_VISIBLE_DEVICES do ambiente
# e confere o contrato servido contra o manifesto em disco), nao um lancamento proprio; (b) o modo da placa nao e' escolha deste passo: e' a ordem permanente de 21/11 (a fala e' lida e pinada por sha256); (c) a identidade e' lida SO' de
# GET /api/contratos (nunca /api/estado, nunca `um_bancada.py --check`: criam contexto CUDA); (d) a autorizacao e' a fala por bytes + o evento da gerencia (autorizacao_bn_v415.py).
"""10-ter da v415: religa o servico da Bancada Um pelo lancador da casa e grava o recibo do religamento. Confere a identidade servida (/api/contratos) contra o Nos (um.py e selo lidos na hora) e contra o recibo do APLICAR
(B22-v415-<data>-R1, o manifesto novo). Exige a autorizacao (a mesma da parada) ANTES de ler ou lancar qualquer coisa. Porta fechada e nenhum um_bancada.py vivo antes de lancar (senao RECUSA: nao sobe um segundo servico).
Com --seco: todas as conferencias que nao lancam; imprime o que faria; NAO lanca nem grava. Se o lancador falha ou a identidade servida nao confere, grava RECUSA_RELIGAMENTO_v415_<carimbo>.json (nao e' recibo) e o processo FICA:
parar e' ato do operador, pelo PID que a recusa grava. rc 0 ok; 1 recusa; 20 aguarda (autorizacao ausente)."""
import datetime
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time

sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import autorizacao_bn_v415 as AU  # noqa: E402
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

P_REC = os.path.join(DBN.SERVICO_DIR, "RECIBO_RELIGAMENTO_%s.json" % DBN.UM_VERSION_BN)


class Recusa(Exception):
    pass


def _um_bancada(proc):
    return bool(proc) and U.texto_normalizado(DBN.UM_BANCADA) in U.texto_normalizado(proc.get("linha_de_comando", ""))


def _recibo_do_aplicar():
    """2.3: o recibo do APLICAR (bancada_B3 ou uma repeticao bancada_B3_<k>): so' os de veredito APLICADA, exatamente 1 cujo manifesto novo e' o do disco."""
    man_disco = U.sha256_arquivo(DBN._BANCADA_CONTRATOS)
    cands = sorted(glob.glob(os.path.join(DBN.V415, "bancada_B3", "RECIBO_SINCRONIZACAO_%s_*.json" % DBN.UM_VERSION_BN)) + glob.glob(os.path.join(DBN.V415, "bancada_B3_[0-9]*", "RECIBO_SINCRONIZACAO_%s_*.json" % DBN.UM_VERSION_BN)))
    ap = [p for p in cands if (lambda j: j.get("veredito") == DBN.VEREDITO_APLICAR and (j.get("manifesto_novo") or {}).get("sha256") == man_disco)(U.ler_json(p))]
    if len(ap) != 1:
        raise Recusa("exige exatamente 1 recibo do APLICAR (veredito %s) cujo manifesto novo e' o do disco (%s); achados %d entre %s" % (DBN.VEREDITO_APLICAR, man_disco[:16], len(ap), [os.path.relpath(x, DBN.V415) for x in cands]))
    b = U.ler_json(ap[0])
    ma = b.get("manifesto_anterior") or {}
    m = re.match(r"^B(\d+)-", str(ma.get("deployment_id") or ""))
    if not (ma.get("version") == DBN.BANCADA_ANTERIOR and m and int(m.group(1)) + 1 == DBN.N_SEGUINTE):
        raise Recusa("o APLICAR nao partiu do B%d da v413: %r" % (DBN.N_SEGUINTE - 1, ma.get("deployment_id")))
    dep = (b.get("manifesto_novo") or {}).get("deployment_id")
    pc = (b.get("aplicacao") or {}).get("pos_conferencia") or {}
    if not (DBN.RE_DEPLOYMENT_NOVO.match(str(dep)) and pc.get("deployment_id") == dep and pc.get("canonical_manifest_sha256") == b["manifesto_novo"]["sha256"] == man_disco):
        raise Recusa("a pos_conferencia do APLICAR nao confere com o deployment e o manifesto do disco: %r" % (dep,))
    return ap[0], b, dep, man_disco


def main(argv, env):
    seco = "--seco" in argv
    try:
        aut = AU.ler(env)
    except AU.AutorizacaoRecusada as exc:
        print("AGUARDA_OPERADOR: a autorizacao do operador nao confere (%s); nada foi lido nem lancado" % exc)
        return 20
    if os.path.exists(P_REC) and not seco:
        raise Recusa("o recibo ja existe: nao sobrescrevo (e nao religo de novo): %s" % P_REC)
    # a ordem de 21/11 (placa de video permanente): lida e pinada por sha256; o lancador da casa a cumpre (tira CUDA_VISIBLE_DEVICES do ambiente do servidor)
    if not os.path.isfile(DBN.FALA_GPU_21NOV):
        raise Recusa("a ordem do operador de 21/11 sobre a placa nao esta em %s" % DBN.FALA_GPU_21NOV)
    gpu_b = open(DBN.FALA_GPU_21NOV, "rb").read()
    gpu_txt = gpu_b.decode("utf-8", "replace")
    if "placa" not in U.texto_normalizado(gpu_txt):
        raise Recusa("a ordem de 21/11 nao fala da placa")
    if not os.path.isfile(DBN.INICIAR_PERSISTENTE):
        raise Recusa("o lancador da casa nao existe: %s" % DBN.INICIAR_PERSISTENTE)
    lanc_src = open(DBN.INICIAR_PERSISTENTE, "rb").read().decode("utf-8", "replace")
    remove_cuda = bool(re.search(r'k\.upper\(\)\s*!=\s*"CUDA_VISIBLE_DEVICES"', lanc_src))
    if not remove_cuda:
        raise Recusa("o lancador da casa NAO tira CUDA_VISIBLE_DEVICES do ambiente do servidor (nao se pode afirmar o modo da placa): decisao da gerencia")
    rb, b, dep_esp, man_novo = _recibo_do_aplicar()
    um_sha, selo_sha = U.sha256_arquivo(os.path.join(DBN.NOS, "um.py")), U.sha256_arquivo(os.path.join(DBN.NOS, "um_absoluto_selo.json"))
    if U.porta_aberta(DBN.PORTA):
        raise Recusa("a porta %d ja responde: este passo religa e nao sobe um segundo servico (parar pelo PID antes)" % DBN.PORTA)
    if [p for p in U.processos_um_bancada() if _um_bancada(p)]:
        raise Recusa("ha' um_bancada.py vivo: este passo nao sobe um segundo servico")
    cmd = [DBN.PYTHON, "-I", "-B", "-X", "utf8", DBN.INICIAR_PERSISTENTE]
    amb = {k: v for k, v in os.environ.items() if not k.upper().startswith("PYTHON") and k.upper() != "CUDA_VISIBLE_DEVICES"}
    if seco:
        print("SECO: lancaria %s (cwd %s) com o ambiente sem PYTHON* nem CUDA_VISIBLE_DEVICES; esperaria /api/contratos == %s %s; nada foi lancado nem gravado" % (" ".join(cmd), DBN.PRODUCAO, dep_esp, man_novo[:16]))
        return 0
    tam_antes = {p: (os.path.getsize(p) if os.path.exists(p) else None) for p in (DBN.LOG_SERVIDOR, DBN.LOG_SERVIDOR_ERROS)}
    lancado_em = datetime.datetime.now().astimezone().isoformat()
    rr = subprocess.run(cmd, cwd=DBN.PRODUCAO, env=amb, capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=420, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    prob = []
    c = None
    t0 = time.time()
    while time.time() - t0 < 60 and rr.returncode == 0:
        try:
            c = U.get_json("http://127.0.0.1:%d/api/contratos" % DBN.PORTA, timeout=5)    # SO' /api/contratos
            break
        except Exception:   # noqa: BLE001
            time.sleep(2)
    try:
        pid_porta = U.pid_da_porta(DBN.PORTA)
        proc = U.processo(pid_porta) if pid_porta else None
    except Exception as e_:   # noqa: BLE001
        pid_porta, proc = None, None
        prob.append("a leitura do processo da porta falhou: %r" % (e_,))
    if rr.returncode != 0:
        prob.append("o lancador da casa saiu com rc %d: %s | %s" % (rr.returncode, (rr.stdout or "")[-200:], (rr.stderr or "")[-200:]))
    elif c is None:
        prob.append("/api/contratos nao respondeu")
    else:
        for k, v in (("ok", True), ("canonical_version", DBN.UM_VERSION_BN), ("deployment_id", dep_esp), ("canonical_manifest_sha256", man_novo), ("um_py_sha256", um_sha), ("seal_sha256", selo_sha)):
            if c.get(k) != v:
                prob.append("%s servido %r != esperado %r" % (k, c.get(k), v))
    if not (pid_porta and _um_bancada(proc)):
        prob.append("quem escuta na porta (%r) nao e' o um_bancada.py desta Bancada (%r)" % (pid_porta, (proc or {}).get("linha_de_comando")))
    tam_depois = {p: (os.path.getsize(p) if os.path.exists(p) else None) for p in (DBN.LOG_SERVIDOR, DBN.LOG_SERVIDOR_ERROS)}
    log = {"stdout": DBN.LOG_SERVIDOR, "stderr": DBN.LOG_SERVIDOR_ERROS, "bytes_antes": tam_antes, "bytes_depois": tam_depois, "modo": "anexado (ab) pelo lancador da casa"}
    if prob:
        rp = os.path.join(DBN.SERVICO_DIR, "RECUSA_RELIGAMENTO_%s_%s.json" % (DBN.UM_VERSION_BN, time.strftime("%Y%m%d_%H%M%S")))
        os.makedirs(DBN.SERVICO_DIR, exist_ok=True)
        U.gravar_json_novo(rp, {"passo": "10-ter", "recusa": prob, "lancador_rc": rr.returncode, "lancador_stdout": (rr.stdout or "")[-1500:], "lancador_stderr": (rr.stderr or "")[-1500:], "lancado_em": lancado_em,
                                "pid_da_porta": pid_porta, "processo": proc, "servido": c, "log": log,
                                "nota": "se um processo subiu, ELE FICA: parar e' ato do operador, pelo PID (nunca por nome); nenhum recibo de religamento foi gravado"})
        raise Recusa("RELIGAMENTO_RECUSADO (recusa em %s): %s" % (rp, "; ".join(prob)))
    agora = datetime.datetime.now().astimezone().isoformat()
    rec = {"passo": "10-ter", "servico": "um_bancada.py", "porta": DBN.PORTA, "comando": " ".join(cmd), "no_ar_desde": proc.get("criado"),
           "pronta": "nao lida: /api/estado cria contexto CUDA; a identidade vem de /api/contratos (o lancador da casa a conferiu contra o manifesto em disco)",
           "identidade": {k: c.get(k) for k in ("deployment_id", "canonical_version", "um_py_sha256", "seal_sha256", "canonical_manifest_sha256")},
           "versao_servida": c.get("canonical_version"), "manifesto_sha256": c.get("canonical_manifest_sha256"), "recibo_do_10_bis": {"path": os.path.abspath(rb), "sha256": U.sha256_arquivo(rb)},
           "pid": pid_porta, "mcp": "a reconexao dos adaptadores MCP das sessoes (/mcp) e' ato do operador em cada sessao aberta", "hora_recibo": agora, "hora": agora,
           "autor": "claude-c1 (gerencia)", "autorizacao_do_operador": aut["fala"]["texto"], "autorizacao_conferida": aut,
           "modo_da_placa": DBN.MODO_DA_PLACA,
           "fala_do_modo_da_placa": {"path": DBN.FALA_GPU_21NOV, "sha256": hashlib.sha256(gpu_b).hexdigest(), "nota": "a ordem permanente de 21/11 (seletor de GPU na configuracao): lida e pinada; nao e' escolha deste passo"},
           "lancador": {"path": DBN.INICIAR_PERSISTENTE, "sha256": hashlib.sha256(open(DBN.INICIAR_PERSISTENTE, "rb").read()).hexdigest(), "rc": rr.returncode, "lancado_em": lancado_em,
                        "tira_CUDA_VISIBLE_DEVICES_do_ambiente_do_servidor": True, "estatuto": "[DERIVADO] da leitura do codigo do lancador; o ambiente do processo nao foi lido"},
           "ambiente_do_lancador": {"CUDA_VISIBLE_DEVICES": None, "variaveis_PYTHON_retiradas": True}, "log": log,
           "processo": {"pid_da_porta": pid_porta, "linha_de_comando": proc.get("linha_de_comando"), "nome": proc.get("nome"), "criado": proc.get("criado")}}
    os.makedirs(DBN.SERVICO_DIR, exist_ok=True)
    U.gravar_json_novo(P_REC, rec)
    print("ok", P_REC, "pid", rec["pid"], rec["versao_servida"], rec["manifesto_sha256"][:16], "um.py", um_sha[:16], "modo da placa", DBN.MODO_DA_PLACA)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:], os.environ))
    except Recusa as exc:
        print("RELIGAMENTO_RECUSADO:", exc)
        sys.exit(1)
