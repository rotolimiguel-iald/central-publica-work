# -*- coding: utf-8 -*-
"""religar_pos_reinicio_v413.py -- gerencia c1, 21/11/2026: religa o servico da Bancada Um depois de um REINICIO da maquina, no modo que o operador
escolheu por ultimo (normal: RECIBO_TROCA_DE_MODO_v413_normal.json, fala por bytes). Nao e' passo do ciclo do B(n) (fechado). So' lanca se a porta
esta' fechada, nenhum um_bancada.py vive e a maquina reiniciou depois do ultimo recibo de servico (conferencia A de hoje). Lanca como o
recibo_religamento_v413.py (o mesmo comando, cwd, logs anexados, flags, sem variaveis PYTHON*), sem CUDA_VISIBLE_DEVICES; confere /api/contratos
(ok, v413, o deployment e o manifesto do APLICAR, o um.py e o selo do Nos) e o PID da porta; grava RECIBO_RELIGAMENTO_POS_REINICIO_v413_<ts>.json em
v413\\bn_pos_selo (FORA de bancada_B3*). Se algo falhar depois do lancamento, o processo FICA (parar e' ato pelo PID do recibo). Recusa -O."""
import datetime, glob, hashlib, json, os, subprocess, sys, time

if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O")
D = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, D)
import delta_bn_v413 as DBN  # noqa: E402
import util_bn_v413 as U  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
sh = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()  # noqa: E731
RT = os.path.join(DBN.V413, "bn_pos_selo", "RECIBO_TROCA_DE_MODO_v413_normal.json")
SAUDE = sorted(glob.glob(os.path.join(DBN.V413, "bn_pos_selo", "saude", "SAUDE_BANCADA_*.json")))[-1]
OUT = os.path.join(DBN.V413, "bn_pos_selo", "RECIBO_RELIGAMENTO_POS_REINICIO_v413_%s.json" % time.strftime("%Y%m%d_%H%M%S"))
rt, sa = U.ler_json(RT), U.ler_json(SAUDE)
assert rt.get("ok") is True and rt["novo"]["modo_da_placa"] == "normal", "o ultimo modo escolhido nao e' o normal"
assert sa.get("veredito") == "FORA_DO_AR_APOS_REINICIO", ("a conferencia A mais nova nao diz FORA_DO_AR_APOS_REINICIO", sa.get("veredito"))
assert time.time() - os.path.getmtime(SAUDE) < 3600, "a conferencia A tem mais de uma hora: refaca-a"
assert not U.porta_aberta(DBN.PORTA) and not U.processos_um_bancada(), "a porta responde ou ha' um_bancada.py vivo: nao subo um segundo servico"
APL = [p for p in sorted(glob.glob(os.path.join(DBN.V413, "bancada_B3", "RECIBO_SINCRONIZACAO_%s_*.json" % DBN.UM_VERSION_BN))) if U.ler_json(p).get("veredito") == DBN.VEREDITO_APLICAR]
assert len(APL) == 1, APL
b = U.ler_json(APL[0])
dep_esp, man_novo = b["manifesto_novo"]["deployment_id"], b["aplicacao"]["pos_conferencia"]["canonical_manifest_sha256"]
assert man_novo == U.sha256_arquivo(DBN._BANCADA_CONTRATOS), "o manifesto em disco nao e' o do APLICAR"
um_sha, selo_sha = U.sha256_arquivo(os.path.join(DBN.NOS, "um.py")), U.sha256_arquivo(os.path.join(DBN.NOS, "um_absoluto_selo.json"))
TAM_ANTES = {p_: (os.path.getsize(p_) if os.path.exists(p_) else None) for p_ in (DBN.LOG_SERVIDOR, DBN.LOG_SERVIDOR_ERROS)}
AMB = dict(os.environ)
AMB.pop("CUDA_VISIBLE_DEVICES", None)
RETIRADAS = [v_ for v_ in ("PYTHONPATH", "PYTHONHOME", "PYTHONSTARTUP", "PYTHONUSERBASE", "PYTHONPLATLIBDIR", "PYTHONEXECUTABLE", "PYTHONINSPECT", "PYTHONOPTIMIZE") if v_ in AMB]
for v_ in RETIRADAS:
    AMB.pop(v_, None)
COMANDO = [DBN.PYTHONW, "-X", "utf8", DBN.UM_BANCADA]
_out, _err = open(DBN.LOG_SERVIDOR, "ab"), open(DBN.LOG_SERVIDOR_ERROS, "ab")
FLAGS = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
try:
    PROC = subprocess.Popen(COMANDO, cwd=DBN.PRODUCAO, stdout=_out, stderr=_err, stdin=subprocess.DEVNULL, env=AMB, creationflags=FLAGS | subprocess.CREATE_BREAKAWAY_FROM_JOB, close_fds=True)
    BREAKAWAY = True
except OSError:
    PROC = subprocess.Popen(COMANDO, cwd=DBN.PRODUCAO, stdout=_out, stderr=_err, stdin=subprocess.DEVNULL, env=AMB, creationflags=FLAGS, close_fds=True)
    BREAKAWAY = False
_out.close(); _err.close()
PID = PROC.pid
LANCADO_EM = datetime.datetime.now().astimezone().isoformat()
c, t0 = None, time.time()
while time.time() - t0 < 180:
    try:
        c = U.get_json("http://127.0.0.1:%d/api/contratos" % DBN.PORTA, timeout=5)
        break
    except Exception:  # noqa: BLE001
        time.sleep(2)
PROB = []
try:
    PID_PORTA = U.pid_da_porta(DBN.PORTA)
    INFO = U.processo(PID_PORTA) if PID_PORTA else None
except Exception as e_:  # noqa: BLE001
    PID_PORTA, INFO = None, None
    PROB.append("a leitura do processo da porta falhou: %r" % (e_,))
if c is None:
    PROB.append("/api/contratos nao respondeu em 180 s")
else:
    for k_, v_ in (("ok", True), ("canonical_version", DBN.UM_VERSION_BN), ("deployment_id", dep_esp), ("canonical_manifest_sha256", man_novo), ("um_py_sha256", um_sha), ("seal_sha256", selo_sha)):
        if c.get(k_) != v_:
            PROB.append("%s servido %r != esperado %r" % (k_, c.get(k_), v_))
if PID_PORTA != PID or not INFO or "um_bancada.py" not in INFO.get("linha_de_comando", ""):
    PROB.append("o PID da porta (%r) nao e' o lancado (%r) ou nao e' o um_bancada.py" % (PID_PORTA, PID))
rec = {"contrato": "RECIBO_RELIGAMENTO_POS_REINICIO_v413", "ok": not PROB, "problemas": PROB, "quando": datetime.datetime.now().astimezone().isoformat(),
       "autor": "claude-c1 (gerencia)", "o_que_e": "religamento depois de reinicio da maquina, no modo que o operador escolheu por ultimo; ao lado do ciclo do B(n) ja' fechado",
       "motivo": {"conferencia_a": {"path": SAUDE, "sha256": sh(SAUDE), "veredito": sa.get("veredito"), "ultimo_boot": sa.get("ultimo_boot")},
                  "modo_escolhido": {"recibo": RT, "sha256": sh(RT), "fala": rt["fala_do_operador"]}},
       "novo": {"pid": PID, "pid_da_porta": PID_PORTA, "processo": INFO, "modo_da_placa": "normal", "lancado_em": LANCADO_EM, "comando": COMANDO, "cwd": DBN.PRODUCAO,
                "breakaway_do_job": BREAKAWAY, "variaveis_python_retiradas": RETIRADAS, "contratos_servidos": c,
                "esperado": {"versao": DBN.UM_VERSION_BN, "deployment_id": dep_esp, "manifesto": man_novo, "um_py": um_sha, "selo": selo_sha}},
       "log": {"stdout": DBN.LOG_SERVIDOR, "stderr": DBN.LOG_SERVIDOR_ERROS, "bytes_antes": TAM_ANTES,
               "bytes_depois": {p_: (os.path.getsize(p_) if os.path.exists(p_) else None) for p_ in (DBN.LOG_SERVIDOR, DBN.LOG_SERVIDOR_ERROS)}},
       "nota": ("o processo lancado FICA mesmo com problema: parar e' ato pelo PID %d" % PID) if PROB else "a Bancada serve a v413 no modo normal"}
bb = json.dumps(rec, ensure_ascii=False, indent=1).encode("utf-8")
tmp = OUT + ".tmp"; open(tmp, "wb").write(bb); assert os.path.getsize(tmp) == len(bb); os.replace(tmp, OUT)
print("%s %s | pid %d | servido %s %s | problemas: %s" % ("ok" if not PROB else "PROBLEMA", OUT, PID, (c or {}).get("canonical_version"), ((c or {}).get("canonical_manifest_sha256") or "")[:16], PROB or "nenhum"))
sys.exit(0 if not PROB else 1)
