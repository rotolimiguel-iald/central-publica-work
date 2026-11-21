# -*- coding: utf-8 -*-
# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a serviço da gerência c1] molde v411 (o corpo: entradas e saida em OUTB, lido do delta) com os rotulos da v412 (o anterior = v412\base_v411, a copia de bytes da v411 selada; pinos de v411\); caso COM modulo como a v410: nada aqui depende do bundle. (Revisao de 19/11: o texto dizia v411\base_v411, que nao existe.)
#   Mais: o esboco e' o R3.6 (pino esboco_R3_6); o controle «selo anterior errado» usa a v410, guardada em v411\base_v410 (a subida deixara v411\base_v409, que nao existe); o delta lido e' o vigente, delta_v412_r7.py (o delta_v412.py, do contrato R4, nao carrega com o bundle de hoje).
# [ADAPTADO v411, 12/11/2026, claude-construtor-v411 (retomada, fork B)] o controle «selo anterior errado» com a v409 (v410\base_v409; a subida deixara v410\base_v408, que nao existe); o anterior = v411\base_v410; esboco e bateria lidos dos pinos da v410; as entradas e a saida em OUTB (no ensaio do topo proposto, a pasta de ensaio)
# (nota herdada da adaptacao da v408 [fork C, 04/11/2026], reconferida de versao a versao) molde v410/bateria_pre_selo/conferir_recibo_pre_selo_v410.py (rotulos subidos por _bump_copia_v411.py; diff em bump/). Adaptado (v411, 12/11/2026, fork B): o controle negativo «selo anterior errado» usa o selo da versao ANTES da anterior: na v411 e' a v409, guardada em v410\base_v409
# (a subida mecanica deixara `v410\base_v408`, que nao existe); o controle chama-se selo_anterior_e_o_da_v409_nao_o_pinado. O resto nao depende de bundle nem de contagem de modulos (tudo e' LIDO do recibo, dos pinos e da producao).
"""conferir_recibo_pre_selo_v412.py -- SO LEITURA. Confere o recibo pre_selo do ensaio (ensaio_1) PELO MESMO CAMINHO que o B(n) pos_selo da v412 usara:
conferir_recibo_pre_selo(...) do esboco R3.6 (a funcao e' a da R3.5: pelo RESULTADO_R3_6.md, so' verificar_kernel_recibo difere) contra a Bancada de PRODUCAO (estado_anterior, so leitura), com o sha do recibo pinado, o selo e o manifesto do kernel da v411
(--selo-anterior / --kernel-manifesto-anterior: as copias de bytes de v412/base_v411) e SEM cadeia de selos (nao ha salto: a Bancada pina a v411 e o ensaio leu o Nos na v411).
ja_sincronizada=False: no B(n) o Nos sera a v412 e a Bancada ainda pinara a v411. Alem da funcao do esboco, repete por script cada condicao da regra (nome, observado, esperado)
e roda cinco controles negativos (recibo adulterado / pino errado), que a funcao do esboco tem de recusar. Esboco e bateria sao os PINADOS (path e sha256 lidos dos pinos, conferidos
contra o disco). Nada e' escrito na producao nem no Nos; so' grava conferencia_pelo_esboco_v412.json ao lado do ensaio e as copias adulteradas em C:\\t\\vb23\\ctl.
uso: python -I -B -X utf8 conferir_recibo_pre_selo_v412.py"""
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
V = os.path.dirname(HERE)                                   # ...\cadeia_de_selo\v412
V14 = os.path.join(os.path.dirname(V), "v411")
def _saida_pre_selo():
    """(v412) onde a bateria grava, lido do delta VIGENTE (delta_v412_r7.py, o do candidato selado): o caminho do ensaio do topo proposto e' o herdado da v411, mas o delta da v412 fixa
    ENSAIO_TOPO_PROPOSTO=False e SAIDA = a pasta da cadeia; logo, esta pasta e v412\\ (como na v411)."""
    import importlib.util as _u
    _s = _u.spec_from_file_location("delta_v412_r7_pre_selo", os.path.join(V, "delta_v412_r7.py")); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
    return (os.path.join(_m.SAIDA, "bateria_pre_selo") if _m.ENSAIO_TOPO_PROPOSTO else HERE), _m.SAIDA, _m


OUTB, OUTV, _DLM = _saida_pre_selo()
os.makedirs(OUTB, exist_ok=True)
CTL = os.path.join("C:" + os.sep, "t", "vb23", "ctl")        # copias adulteradas (sandbox curto, apagado no fim)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def lj(p):
    return json.load(open(p, encoding="utf-8"))


# os pinos do esboco R3.6 e da bateria da v411: path e sha256 LIDOS dos pinos e conferidos contra o disco
pbn = lj(os.path.join(V14, "PINOS_BN_v411.json"))
pbat = lj(os.path.join(V14, "bateria_pos_selo", "PINOS_BATERIA_v411.json"))
ESB, ESB_SHA = pbn["esboco_R3_6"]["path"], pbn["esboco_R3_6"]["sha256"]
BAT, BAT_SHA = pbat["bateria"]["path"], pbat["bateria"]["sha256"]
assert sha(ESB) == ESB_SHA, "o esboco R3.6 em disco nao e o pinado"
assert sha(BAT) == BAT_SHA, "a bateria da v411 em disco nao e a pinada"

spec = importlib.util.spec_from_file_location("sincronizar_bancada_r36", ESB)
MOD = importlib.util.module_from_spec(spec)
sys.modules["sincronizar_bancada_r36"] = MOD
spec.loader.exec_module(MOD)

ENS = os.path.join(OUTB, "ensaio_1")
rps = glob.glob(os.path.join(ENS, "RECIBO_SINCRONIZACAO_v411_*.json"))
assert len(rps) == 1, rps
RP = rps[0]
raw = open(RP, "rb").read()
RSHA = hashlib.sha256(raw).hexdigest()
r = json.loads(raw.decode("utf-8"))
out_txt = open(os.path.join(OUTB, "etapa1_stdout.txt"), encoding="utf-8").read().splitlines()
imp = json.loads([l for l in out_txt if l.strip().startswith("{")][-1])
rc_lancador = int([l for l in out_txt if l.startswith("ETAPA1_RC=")][-1].split("=", 1)[1])

SELO_ANT = os.path.join(V, "base_v411", "um_absoluto_selo.json")
KM_ANT = os.path.join(V, "base_v411", "tgl_kernel_proof_manifest.json")
SELO_V410 = os.path.join(V14, "base_v410", "um_absoluto_selo.json")      # o selo da versao ANTES da anterior (a v410, guardada em v411\base_v410): o controle negativo "selo anterior errado"
KM_V410 = os.path.join(V14, "base_v410", "tgl_kernel_proof_manifest.json")
assert os.path.isfile(SELO_V410) and os.path.isfile(KM_V410), "a base v410 (o selo da versao antes da anterior) nao esta em v411\\base_v410"

canon, _pin = MOD.carregar_canonical(MOD.PRODUCAO)
ant = MOD.estado_anterior(MOD.PRODUCAO, canon)      # so leitura da producao, como o B(n) faz
GER = int(MOD.RE_GERACAO.match(str(ant["deployment_id"])).group(1))   # a geracao B<n> que a Bancada pina agora; o B(n) da v412 grava a B<n+1>


def conferir(rp, sha_esp, selo, km, ja=False):
    try:
        res = MOD.conferir_recibo_pre_selo(Path(rp), ant, MOD.PRODUCAO, ja, sha_esp, selo, km, None)
        return True, None, res
    except MOD.Recusa as exc:
        return False, str(exc), None


aceito, recusa, res = conferir(RP, RSHA, SELO_ANT, KM_ANT)

# ---- cada condicao da regra, repetida por script (nome, observado, esperado)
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
chk("veredito_ja_sincronizada", str(r.get("veredito") or "").startswith("JA_SINCRONIZADA__ENSAIO"), r.get("veredito"), "prefixo JA_SINCRONIZADA__ENSAIO")
chk("sem_salto_e_sem_cadeia", r.get("salto") is None and r.get("cadeia_de_selos") is None, [r.get("salto"), r.get("cadeia_de_selos")], "ambos ausentes")
chk("versao_alvo_igual_a_versao_pinada_pela_bancada", r.get("versao_alvo") == ant["version"], [r.get("versao_alvo"), ant["version"]], "iguais")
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

# ---- controles negativos: a funcao do esboco tem de RECUSAR cada adulteracao (leitura da producao; as copias ficam em C:\t\vb23\ctl)
os.makedirs(CTL, exist_ok=True)
controles = []


def controle(nome, esperado_prefixo, ok_recusou, recusa_txt):
    controles.append({"nome": nome, "recusou": (not ok_recusou), "esperado_comecar_por": esperado_prefixo, "recusa": recusa_txt,
                      "como_esperado": (not ok_recusou) and str(recusa_txt).startswith(esperado_prefixo)})


ok, rec_t, _ = conferir(RP, "0" * 64, SELO_ANT, KM_ANT)
controle("sha_do_recibo_errado", "RECIBO_PRE_SELO_SHA_DIVERGE", ok, rec_t)
ok, rec_t, _ = conferir(RP, RSHA, SELO_V410, KM_V410)
controle("selo_anterior_e_o_da_v410_nao_o_pinado", "SELO_ANTERIOR_NAO_E_O_PINADO", ok, rec_t)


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
    "contrato": "CONFERENCIA_PELO_ESBOCO_RECIBO_PRE_SELO_v412",
    "como": ("conferir_recibo_pre_selo do esboco R3.6 com ja_sincronizada=False (no B(n) da v412 o Nos sera a v412 e a Bancada ainda pinara a v411), sem cadeia de selos, "
             "selo e manifesto do kernel anteriores = copias de bytes v412/base_v411; producao so lida"),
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
                 "B(n) da v412 torna o recibo obsoleto e a conferencia o recusa"),
    "escopo": "so leitura da producao; nada gravado na Bancada nem no Nos; NOT_FALSIFIED nao e creditacao; o gate nao se move",
}
dest = os.path.join(OUTB, "conferencia_pelo_esboco_v412.json")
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
