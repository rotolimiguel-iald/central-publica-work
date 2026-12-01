# -*- coding: utf-8 -*-
# [AUTORAL v415, 24/11/2026, gerencia c1] molde v412/bateria_pre_selo/conferir_recibo_pre_selo_v412.py (o caminho COMUM: ja_sincronizada=False, sem cadeia de selos),
#   com os lugares lidos do delta_bn_v415 (nunca literal aqui): a Bancada e o Nos na v413; o selo e o manifesto do kernel anteriores = copias de bytes em v415\base_v413;
#   o controle «selo anterior errado» usa a v412 (v413\base_v412).
"""conferir_recibo_pre_selo_v415.py -- READ ONLY. Checks the pre_selo receipt of the rehearsal (ensaio_1) BY THE SAME PATH the post_selo B(n) of v415 will use:
conferir_recibo_pre_selo(...) of the R3.6 sketch against the PRODUCTION Bancada (estado_anterior, read only), with the previous seal and kernel manifest
(--selo-anterior / --kernel-manifesto-anterior: the byte copies in v415\\base_v413) and WITHOUT a seal chain (no jump: the Bancada pins v413 and the
rehearsal read Nos at v413). ja_sincronizada=False: in the B(n) Nos will be v415 and the Bancada will still pin v413. Besides the sketch's function, it
repeats by script each condition of the rule (name, observed, expected) and runs negative controls (each tampering must be REFUSED by the sketch).
Nothing is written in production nor in Nos; it writes only conferencia_pelo_esboco_v415.json beside the rehearsal and the tampered copies in
<SANDBOX_CURTO>\\ctl. usage: python -I -B -X utf8 conferir_recibo_pre_selo_v415.py"""
import sys

sys.dont_write_bytecode = True
import glob
import hashlib
import importlib.util
import json
import os
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import delta_bn_v415 as DBN  # noqa: E402

OUTB = DBN.OUTB_PRE_SELO
os.makedirs(OUTB, exist_ok=True)
CTL = os.path.join(DBN.SANDBOX_CURTO, "ctl")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def lj(p):
    return json.load(open(p, encoding="utf-8"))


pbn = lj(DBN.PINOS_BN_V413_ARQ)
pbat = lj(DBN.BATERIA_V413_PINOS)
ESB, ESB_SHA = pbn["esboco_R3_6"]["path"], pbn["esboco_R3_6"]["sha256"]
BAT, BAT_SHA = pbat["bateria"]["path"], pbat["bateria"]["sha256"]
assert sha(ESB) == ESB_SHA, "the R3.6 sketch on disk is not the pinned one"
assert sha(BAT) == BAT_SHA, "the v413 battery on disk is not the pinned one"

spec = importlib.util.spec_from_file_location("sincronizar_bancada_r36", ESB)
MOD = importlib.util.module_from_spec(spec)
sys.modules["sincronizar_bancada_r36"] = MOD
spec.loader.exec_module(MOD)

ENS = os.path.join(OUTB, "ensaio_1")
rps = glob.glob(os.path.join(ENS, "RECIBO_SINCRONIZACAO_%s_*.json" % DBN.VERSAO_DO_PRE_SELO))
assert len(rps) == 1, rps
RP = rps[0]
raw = open(RP, "rb").read()
RSHA = hashlib.sha256(raw).hexdigest()
r = json.loads(raw.decode("utf-8"))
out_txt = open(os.path.join(OUTB, "etapa1_stdout.txt"), encoding="utf-8").read().splitlines()
imp = json.loads([l for l in out_txt if l.strip().startswith("{")][-1])
rc_lancador = int([l for l in out_txt if l.startswith("ETAPA1_RC=")][-1].split("=", 1)[1])

SELO_ANT = os.path.join(DBN.BASE_UM_PY_ANTERIOR, "um_absoluto_selo.json")
KM_ANT = os.path.join(DBN.BASE_UM_PY_ANTERIOR, "tgl_kernel_proof_manifest.json")
SELO_V412 = os.path.join(DBN.BASE_ANTES_DA_ANTERIOR, "um_absoluto_selo.json")      # the seal BEFORE the previous one (v412): the negative control «previous seal is the wrong one»
KM_V412 = os.path.join(DBN.BASE_ANTES_DA_ANTERIOR, "tgl_kernel_proof_manifest.json")
assert os.path.isfile(SELO_ANT) and os.path.isfile(KM_ANT), "the v413 base is not in v415\\base_v413 (copiar_base_v413_v415.py)"
assert os.path.isfile(SELO_V412) and os.path.isfile(KM_V412), "the v412 base (the seal before the previous one) is not in v413\\base_v412"

canon, _pin = MOD.carregar_canonical(MOD.PRODUCAO)
ant = MOD.estado_anterior(MOD.PRODUCAO, canon)      # read only, as the B(n) does
GER = int(MOD.RE_GERACAO.match(str(ant["deployment_id"])).group(1))   # the generation B<n> the Bancada pins now; the B(n) of v415 writes B<n+1>


def conferir(rp, sha_esp, selo, km, ja=False):
    try:
        res = MOD.conferir_recibo_pre_selo(Path(rp), ant, MOD.PRODUCAO, ja, sha_esp, selo, km, None)
        return True, None, res
    except MOD.Recusa as exc:
        return False, str(exc), None


aceito, recusa, res = conferir(RP, RSHA, SELO_ANT, KM_ANT)
checks = []


def chk(nome, ok, observado, esperado):
    checks.append({"nome": nome, "ok": bool(ok), "observado": observado, "esperado": esperado})


H64 = lambda x: isinstance(x, str) and len(x) == 64 and all(c in "0123456789abcdef" for c in x)
bat = r.get("bateria_resultado") or {}
ids = {t.get("id"): t.get("resultado") for t in bat.get("testes") or []}
nos = r.get("nos") or {}
kern = nos.get("kernel") or {}
selo_r = nos.get("selo") or {}
pv = (r.get("bateria") or {}).get("pinos_da_versao") or {}
selo_ant_j = lj(SELO_ANT)
pin_k = str((selo_ant_j.get("sha256") or {}).get("tgl_kernel_proof_manifest.json") or "")
man_sinc = (ant["_man"].get("sincronizacao") or {})

chk("fase", r.get("fase") == "pre_selo", r.get("fase"), "pre_selo")
chk("modo_ensaio_nada_gravado", r.get("modo") == "ensaio" and str(r.get("veredito") or "").endswith("__ENSAIO__NADA_GRAVADO_NA_BANCADA"), [r.get("modo"), r.get("veredito")],
    "ensaio / ...__ENSAIO__NADA_GRAVADO_NA_BANCADA")
chk("bateria_passa", bat.get("veredito") == "BATERIA_PASSA", bat.get("veredito"), "BATERIA_PASSA")
chk("veredito_ja_sincronizada", str(r.get("veredito") or "") == DBN.VEREDITO_PRE_SELO, r.get("veredito"), DBN.VEREDITO_PRE_SELO)
chk("sem_salto_e_sem_cadeia", r.get("salto") is None and r.get("cadeia_de_selos") is None, [r.get("salto"), r.get("cadeia_de_selos")], "ambos ausentes")
chk("versao_alvo_igual_a_versao_pinada_pela_bancada", r.get("versao_alvo") == ant["version"] == DBN.BANCADA_ANTERIOR, [r.get("versao_alvo"), ant["version"]], "iguais (v413)")
chk("um_py_do_recibo_igual_ao_pinado_pela_bancada", (nos.get("um_py") or {}).get("sha256") == ant["um_py_pinado"],
    [str((nos.get("um_py") or {}).get("sha256"))[:16], str(ant["um_py_pinado"])[:16]], "iguais")
chk("selo_do_recibo_igual_ao_pinado_pela_bancada", selo_r.get("sha256") == ant["seal_sha_pinado"], [str(selo_r.get("sha256"))[:16], str(ant["seal_sha_pinado"])[:16]], "iguais")
chk("bancada_do_recibo_e_a_producao_por_identidade", os.path.samefile((r.get("bancada") or {}).get("dir"), str(MOD.PRODUCAO)), (r.get("bancada") or {}).get("dir"), str(MOD.PRODUCAO))
chk("T01_e_T15_passam", ids.get("T01_IDENTIDADE") == "PASSA" and ids.get("T15_SONDAS") == "PASSA", [ids.get("T01_IDENTIDADE"), ids.get("T15_SONDAS")], "PASSA e PASSA")
chk("kernel_do_recibo_completo", all(H64(kern.get(c)) for c in ("sha256", "raiz_sha256", "audit_sha256", "impressao_formal")), sorted(k for k in kern if H64(kern.get(k))),
    "sha256, raiz_sha256, audit_sha256, impressao_formal (64 hex)")
chk("manifesto_do_kernel_do_recibo_igual_ao_pino_do_selo_do_recibo", kern.get("sha256") == selo_r.get("tgl_kernel_proof_manifest_sha256"),
    [str(kern.get("sha256"))[:16], str(selo_r.get("tgl_kernel_proof_manifest_sha256"))[:16]], "iguais")
chk("selo_anterior_da_custodia_igual_ao_pinado_pela_bancada", sha(SELO_ANT) == ant["seal_sha_pinado"], [sha(SELO_ANT)[:16], str(ant["seal_sha_pinado"])[:16]], "iguais")
chk("selo_anterior_da_custodia_diz_a_versao_da_bancada", selo_ant_j.get("um_version") == ant["version"], [selo_ant_j.get("um_version"), ant["version"]], "iguais")
chk("manifesto_do_kernel_da_custodia_igual_ao_pino_do_selo_anterior", sha(KM_ANT) == pin_k, [sha(KM_ANT)[:16], pin_k[:16]], "iguais")
chk("manifesto_do_kernel_do_recibo_igual_ao_da_custodia", kern.get("sha256") == sha(KM_ANT), [str(kern.get("sha256"))[:16], sha(KM_ANT)[:16]], "iguais")
chk("kernel_registrado_na_bancada_igual_ao_pino_do_selo_anterior", str(man_sinc.get("kernel_manifesto_sha256")).lower() == pin_k.lower(),
    [str(man_sinc.get("kernel_manifesto_sha256"))[:16], pin_k[:16]], "iguais")
chk("estado_do_contrato_instalado_ok", ant["estado_do_contrato_instalado"] == "OK", ant["estado_do_contrato_instalado"], "OK")
chk("pinos_da_versao_da_bateria_conferidos_contra_o_nos_lido", pv.get("declarados") is True and pv.get("conferidos_contra_o_nos_lido") is True and pv.get("versao") == ant["version"],
    {k: pv.get(k) for k in ("declarados", "conferidos_contra_o_nos_lido", "versao")}, "declarados, conferidos e da versao pinada pela bancada")
chk("script_do_recibo_e_o_esboco_pinado", r.get("script_sha256") == ESB_SHA, [str(r.get("script_sha256"))[:16], ESB_SHA[:16]], "iguais")
chk("bateria_do_recibo_e_a_pinada", (r.get("bateria") or {}).get("sha256") == BAT_SHA, [str((r.get("bateria") or {}).get("sha256"))[:16], BAT_SHA[:16]], "iguais")
chk("stdout_cita_o_recibo_com_o_sha_lido", imp.get("recibo_sha256") == RSHA and os.path.samefile(imp.get("recibo"), RP), [str(imp.get("recibo_sha256"))[:16], RSHA[:16]], "iguais")
chk("lancador_saiu_com_rc_0", rc_lancador == 0, rc_lancador, 0)

# ---- negative controls: the sketch's function must REFUSE each tampering (production read; the copies stay in <SANDBOX_CURTO>\ctl)
os.makedirs(CTL, exist_ok=True)
controles = []


def controle(nome, esperado_prefixo, ok_recusou, recusa_txt):
    controles.append({"nome": nome, "recusou": (not ok_recusou), "esperado_comecar_por": esperado_prefixo, "recusa": recusa_txt,
                      "como_esperado": (not ok_recusou) and str(recusa_txt).startswith(esperado_prefixo)})


ok, rec_t, _ = conferir(RP, "0" * 64, SELO_ANT, KM_ANT)
controle("sha_do_recibo_errado", "RECIBO_PRE_SELO_SHA_DIVERGE", ok, rec_t)
ok, rec_t, _ = conferir(RP, RSHA, SELO_V412, KM_V412)
controle("selo_anterior_e_o_da_v412_nao_o_pinado", "SELO_ANTERIOR_NAO_E_O_PINADO", ok, rec_t)


def mutado(nome, fn):
    m = json.loads(raw.decode("utf-8"))
    fn(m)
    b = (json.dumps(m, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    p = os.path.join(CTL, nome + ".json")
    with open(p, "wb") as fh:
        fh.write(b)
    return p, hashlib.sha256(b).hexdigest()


p, s_ = mutado("veredito_de_outra_forma", lambda m: m.__setitem__("veredito", "REPINADA_B%d__ENSAIO__NADA_GRAVADO_NA_BANCADA" % (GER + 1)))
ok, rec_t, _ = conferir(p, s_, SELO_ANT, KM_ANT)
controle("veredito_nao_e_ja_sincronizada", "RECIBO_PRE_SELO_NAO_CORRESPONDE", ok, rec_t)


def _bat_falha(m):
    m["bateria_resultado"]["veredito"] = "BATERIA_FALHOU"


p, s_ = mutado("bateria_falhou", _bat_falha)
ok, rec_t, _ = conferir(p, s_, SELO_ANT, KM_ANT)
controle("bateria_nao_passa", "RECIBO_PRE_SELO_INVALIDO", ok, rec_t)


def _um_outro(m):
    m["nos"]["um_py"]["sha256"] = "1" * 64


p, s_ = mutado("um_py_de_outra_versao", _um_outro)
ok, rec_t, _ = conferir(p, s_, SELO_ANT, KM_ANT)
controle("um_py_do_recibo_nao_e_o_pinado", "RECIBO_PRE_SELO_NAO_CORRESPONDE", ok, rec_t)

motivos = [c["nome"] + ": observado %r, esperado %r" % (c["observado"], c["esperado"]) for c in checks if not c["ok"]]
if not aceito:
    motivos.append("conferir_recibo_pre_selo do esboco R3.6 RECUSOU: %s" % recusa)
motivos += ["controle negativo nao recusou como esperado: " + c["nome"] for c in controles if not c["como_esperado"]]
utilizavel = (not motivos)
resumo_res = None
if res is not None:
    resumo_res = {k: res.get(k) for k in ("path", "sha256", "bytes", "versao", "veredito", "um_py_sha256", "bancada_dir", "bateria", "selo_sha256", "selo_cruzado_com_o_manifesto_anterior",
                                          "kernel_manifesto_anterior_sha256", "kernel_anterior", "salto")}
    resumo_res["kernel_cruzado_com_o_selo_anterior"] = res.get("kernel_cruzado_com_o_selo_anterior")
conf = {
    "contrato": "CONFERENCIA_PELO_ESBOCO_RECIBO_PRE_SELO_v415",
    "como": ("conferir_recibo_pre_selo do esboco R3.6 com ja_sincronizada=False (no B(n) da v415 o Nos sera a v415 e a Bancada ainda pinara a v413), sem cadeia de selos, "
             "selo e manifesto do kernel anteriores = copias de bytes v415/base_v413; producao so lida"),
    "script": {"path": os.path.abspath(__file__), "sha256": sha(os.path.abspath(__file__))},
    "esboco": {"path": ESB, "sha256": ESB_SHA, "revisao": getattr(MOD, "REVISAO", None)},
    "bateria": {"path": BAT, "sha256": BAT_SHA},
    "recibo": {"path": RP, "sha256": RSHA, "bytes": len(raw)},
    "selo_anterior": {"path": SELO_ANT, "sha256": sha(SELO_ANT)},
    "kernel_manifesto_anterior": {"path": KM_ANT, "sha256": sha(KM_ANT)},
    "bancada_de_producao_lida": {"deployment_id": ant["deployment_id"], "version": ant["version"], "manifesto_sha256": ant["sha256"], "um_py_pinado": ant["um_py_pinado"],
                                 "seal_sha_pinado": ant["seal_sha_pinado"], "estado_do_contrato_instalado": ant["estado_do_contrato_instalado"]},
    "esboco_aceita": aceito,
    "recusa_do_esboco": recusa,
    "resultado_do_esboco": resumo_res,
    "condicoes": checks,
    "n_condicoes": len(checks),
    "n_condicoes_ok": sum(1 for c in checks if c["ok"]),
    "controles_negativos": controles,
    "n_controles_como_esperado": sum(1 for c in controles if c["como_esperado"]),
    "utilizavel_como_recibo_pre_selo_do_B_n": utilizavel,
    "motivos_de_nao_ser_utilizavel": motivos,
    "validade": ("vale enquanto a Bancada de producao pinar o que esta em bancada_de_producao_lida (deployment_id, manifesto, um.py, selo); um re-pino da producao antes do "
                 "B(n) da v415 torna o recibo obsoleto e a conferencia o recusa"),
    "escopo": "so leitura da producao; nada gravado na Bancada nem no Nos; NOT_FALSIFIED nao e creditacao; o gate nao se move",
}
dest = os.path.join(OUTB, "conferencia_pelo_esboco_v415.json")
if os.path.exists(dest):
    raise SystemExit("ja existe, nao sobrescrevo: " + dest)
dados = (json.dumps(conf, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
with open(dest + ".tmp", "wb") as fh:
    fh.write(dados)
if os.path.getsize(dest + ".tmp") != len(dados):
    raise SystemExit("tamanho do temporario nao confere")
os.replace(dest + ".tmp", dest)
print(json.dumps({"arquivo": dest, "sha16": sha(dest)[:16], "esboco_aceita": aceito, "recusa": recusa, "condicoes_ok": "%d/%d" % (conf["n_condicoes_ok"], conf["n_condicoes"]),
                  "controles_como_esperado": "%d/%d" % (conf["n_controles_como_esperado"], len(controles)), "utilizavel": utilizavel, "motivos": motivos}, ensure_ascii=False))
sys.exit(0 if utilizavel else 1)
