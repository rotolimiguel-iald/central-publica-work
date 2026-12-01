# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/p00_precondicoes_bn_v413.py (o corpo chk/pend/tenta, rc 0/3/1) reescrito para o CAMINHO COMUM da v415 (v413 -> v415): so' as pre-condicoes do elo da Bancada.
"""p00_precondicoes_bn_v415.py -- confere, SO LENDO, as pre-condicoes do B(n) da v415 (passo simples v413 -> v415, B22). Nada e' escrito fora de PRECONDICOES_BN_v415.json (backup de bytes do anterior). Pinos LIDOS dos arquivos.
Fail-closed: rc 1 se algo FALHA; rc 3 se nenhuma falha mas ha' PENDENTES (o que so' existe depois de outro passo, ou e' ato da gerencia/do operador); rc 0 so' com TODAS PASSARAM. Checagem que levanta excecao vira FALHA visivel.
uso: python -I -B -X utf8 p00_precondicoes_bn_v415.py"""
import sys

sys.dont_write_bytecode = True
import datetime
import glob
import importlib.util
import json
import os
import re
import shutil
import subprocess
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import autorizacao_bn_v415 as AU  # noqa: E402
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

sha = U.sha256_arquivo
res, PEND = [], []
ok_all = True


def chk(nome, cond, det=None):
    global ok_all
    ok = bool(cond)
    ok_all = ok_all and ok
    res.append({"checagem": nome, "ok": ok, "detalhe": det})
    print(("OK   " if ok else "FALHA"), nome, ("" if ok else "| %s" % (str(det)[:300])))


def pend(nome, motivo):
    PEND.append({"checagem": nome, "motivo": motivo})
    res.append({"checagem": nome, "ok": None, "pendente": motivo})
    print("PEND ", nome, "|", motivo[:220])


def tenta(nome, fn):
    try:
        r = fn()
        chk(nome, r[0] if isinstance(r, tuple) else r, r[1] if isinstance(r, tuple) else None)
    except Exception as e:   # noqa: BLE001
        chk(nome, False, "excecao: %r" % (e,))


P13 = U.ler_json(DBN.PINOS_BN_V413_ARQ)
ESB = P13["esboco_R3_6"]
tenta("o esboco R3.6 pinado em PINOS_BN_v413.json existe e tem o sha256 do pino", lambda: (sha(ESB["path"]) == ESB["sha256"], ESB["sha256"][:16]))
def _esboco_carrega():
    spec = importlib.util.spec_from_file_location("sincronizar_bancada_r36_p00_bn_v415", ESB["path"])
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return all(hasattr(mod, n) for n in ("verificar_kernel_recibo", "carregar_criterios", "normalizar_log", "impressao_formal")), None


tenta("o esboco carrega (o __main__ dele nao roda) e traz as funcoes que o B(n) usa", _esboco_carrega)


# [ACRESCENTADO 26/11/2026] o esboco do POS-SELO e' o R3.7 (derivado do R3.6, a base, por bancada_vinculo_12out\R3_7\gerar_R3_7.py) e a declaracao do residuo fora do manifesto
def _r37():
    dif = U.ler_json(DBN.DIFERENCAS_R3_7)
    s7 = sha(DBN.ESBOCO_R3_7)
    return ((dif.get("base") or {}).get("sha256") == ESB["sha256"] and (dif.get("resultado") or {}).get("sha256") == s7), s7[:16]


def _r37_carrega():
    spec = importlib.util.spec_from_file_location("sincronizar_bancada_r37_p00_bn_v415", DBN.ESBOCO_R3_7)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return (all(hasattr(mod, n) for n in ("verificar_kernel_recibo", "carregar_criterios", "normalizar_log", "impressao_formal", "conferir_residuo_fora_do_manifesto"))
            and getattr(mod, "KERNEL_CONTRATO_R3_7", None) == "KERNEL_RECIBO_R3_7" and str(getattr(mod, "REVISAO", "")).startswith("R3.7")), getattr(mod, "REVISAO", None)


tenta("o esboco R3.7 (o do pos-selo) existe e e' a derivacao que DIFERENCAS_R3_6_R3_7.json registra a partir do R3.6 pinado", _r37)
tenta("o esboco R3.7 carrega (o __main__ dele nao roda) e traz o contrato KERNEL_RECIBO_R3_7 e a conferencia do residuo", _r37_carrega)
BP = DBN.BANCADA_PINA_HOJE
tenta("a Bancada de producao pina o B21 da v413 (antes do APLICAR) ou o B22 da v415 (depois): o delta_bn o confere ao ser importado", lambda: (BP["version"] in (DBN.BANCADA_ANTERIOR, DBN.UM_VERSION_BN), BP))
SELO_NOS = U.ler_json(os.path.join(DBN.NOS, "um_absoluto_selo.json"))
UM_NOS = sha(os.path.join(DBN.NOS, "um.py"))
NOS_V = SELO_NOS.get("um_version") if (SELO_NOS.get("sha256") or {}).get("um.py") == UM_NOS else None
tenta("o Nos tem um selo que pina o um.py do disco (v413 antes da instalacao da v415; v415 depois)", lambda: (NOS_V in (DBN.VERSAO_DO_PRE_SELO, DBN.UM_VERSION_BN), {"um_version": SELO_NOS.get("um_version"), "um_py_sha16": UM_NOS[:16]}))
if not os.path.exists(DBN.RESIDUO_ARQ):   # [26/11]
    pend("a declaracao do residuo fora do manifesto (RESIDUO_FORA_DO_MANIFESTO_v415.json)", "declarar_residuo_fora_do_manifesto_v415.py (depois da instalacao da v415)")
else:
    def _residuo():
        rz = U.ler_json(DBN.RESIDUO_ARQ)
        it = rz.get("sairam_do_manifesto") or []
        return (rz.get("esquema") == "iald.residuo_fora_do_manifesto/v1" and bool(it) and all(i.get("embutido_no_um_py_v413") is False and i.get("embutido_no_um_py_v415") is False and i.get("arquivos_embutidos_na_v415_que_o_importam") == [] for i in it)
                and (NOS_V != DBN.UM_VERSION_BN or (rz.get("novo") or {}).get("um_py_sha256") == UM_NOS)), sorted(i.get("caminho") for i in it)
    tenta("a declaracao do residuo fora do manifesto: esquema v1, caminhos nunca embutidos nem importados, e (com o Nos na v415) a do um.py do Nos", _residuo)


def _base():
    d = DBN.BASE_UM_PY_ANTERIOR
    s = U.ler_json(os.path.join(d, "um_absoluto_selo.json"))
    um, km = sha(os.path.join(d, "um.py")), sha(os.path.join(d, "tgl_kernel_proof_manifest.json"))
    return (s.get("um_version") == DBN.UM_PY_ANTERIOR and (s.get("sha256") or {}).get("um.py") == um and (s.get("sha256") or {}).get("tgl_kernel_proof_manifest.json") == km), {"um_py": um[:16], "kernel": km[:16]}


tenta("v415\\base_v413 e' a v413 selada (o selo diz v413 e pina o um.py e o kernel da copia): o anterior do UM.PY (e a v414 nao e' anterior de nada)", _base)
if NOS_V == DBN.VERSAO_DO_PRE_SELO:
    tenta("antes da instalacao da v415: v415\\base_v413 == o Nos (um.py, selo, kernel), byte a byte por sha256", lambda: (all(sha(os.path.join(DBN.BASE_UM_PY_ANTERIOR, n)) == sha(os.path.join(DBN.NOS, n)) for n in ("um.py", "um_absoluto_selo.json", "tgl_kernel_proof_manifest.json")), None))
if BP["version"] == DBN.BANCADA_ANTERIOR:
    def _bancada_pina_a_base():
        m = U.ler_json(DBN._BANCADA_CONTRATOS)
        c = m.get("canonical") or {}
        return ((c.get("script") or {}).get("sha256") == sha(os.path.join(DBN.BASE_UM_PY_ANTERIOR, "um.py")) and (c.get("seal") or {}).get("sha256") == sha(os.path.join(DBN.BASE_UM_PY_ANTERIOR, "um_absoluto_selo.json"))), m.get("deployment_id")
    tenta("a Bancada (B21) pina o um.py e o selo de v415\\base_v413", _bancada_pina_a_base)
# o recibo pre-selo e o prazo
if not os.path.exists(DBN.PINO_RECIBO_PRE_SELO_ARQ):
    if NOS_V == DBN.VERSAO_DO_PRE_SELO:
        pend("o recibo pre-selo (PINO_RECIBO_PRE_SELO_v415.json)", "rodar_bn_pre_selo_v415.sh, AINDA dentro do prazo: o Nos esta' na v413")
    else:
        chk("o prazo do pre-selo", False, "o Nos ja nao esta' na v413 e nao ha' recibo pre-selo: a janela se perdeu (a Bancada so' volta por um salto na v416)")
else:
    PR = U.ler_json(DBN.PINO_RECIBO_PRE_SELO_ARQ)
    tenta("o recibo pre-selo: arquivo == pino; utilizavel; veredito EXATO (%s); versao_nos v413; sem salto" % DBN.VEREDITO_PRE_SELO,
          lambda: (sha(PR["path"]) == PR["sha256"] and PR.get("utilizavel_como_recibo_pre_selo_do_B_n") is True and PR.get("veredito") == DBN.VEREDITO_PRE_SELO and PR.get("versao_nos") == DBN.VERSAO_DO_PRE_SELO
                   and (PR.get("bancada_pina") or {}).get("version") == DBN.BANCADA_ANTERIOR and not PR.get("salto"), {"veredito": PR.get("veredito"), "utilizavel": PR.get("utilizavel_como_recibo_pre_selo_do_B_n")}))
    if BP["version"] == DBN.BANCADA_ANTERIOR:
        def _ainda_pina():
            v = PR["valido_enquanto"]["bancada_pina"]
            raw = open(DBN._BANCADA_CONTRATOS, "rb").read()
            m = json.loads(raw)
            c = m.get("canonical") or {}
            return (m.get("deployment_id") == v["deployment_id"] and U.sha256_bytes(raw) == v["manifesto_sha256"] and c.get("version") == v["version"] and (c.get("script") or {}).get("sha256") == v["um_py_sha256"]
                    and (c.get("seal") or {}).get("sha256") == v["seal_sha256"]), v.get("deployment_id")
        tenta("a Bancada AINDA pina o que o recibo pre-selo viu (deployment, manifesto por sha256, versao, um.py, selo): o recibo embute o manifesto anterior", _ainda_pina)
if not os.path.exists(DBN.PROVA_PRODUCAO_ARQ):
    pend("a prova de que a producao so' foi lida no pre-selo", "o pre-selo nao rodou")
else:
    tenta("a prova de que a producao so' foi lida no pre-selo: producao_intacta True", lambda: (U.ler_json(DBN.PROVA_PRODUCAO_ARQ).get("producao_intacta") is True, None))
# a rodada, o recibo do kernel e os criterios
if not os.path.isdir(DBN.RODADA):
    pend("a pasta da rodada %s" % DBN.RODADA, "a rodada da v415 ainda nao rodou (ou ja foi movida): o gerador do recibo do kernel so' roda depois dela")
else:
    tenta("a rodada tem o manifesto do kernel, tgl_kernel\\, o um.py e as duas capturas do lake build e do Audit", lambda: (all(os.path.exists(os.path.join(DBN.RODADA, n)) for n in ("tgl_kernel_proof_manifest.json", "tgl_kernel", "um.py", "tgl_kernel_build_capture.txt", "tgl_kernel_audit_capture.txt")), None))
# o PINOS_BN
if not os.path.exists(DBN.PINOS_BN_ARQ):
    pend("PINOS_BN_v415.json", "diff_e_pinos_bn_v415.py (o FINAL, pendentes == [], antes do 10)")
else:
    PBN = U.ler_json(DBN.PINOS_BN_ARQ)

    def _pbn():
        div = [k for k, v in PBN.items() if isinstance(v, dict) and v.get("path") and v.get("sha256") and (not os.path.exists(v["path"]) or sha(v["path"]) != v["sha256"])]
        obr = [k for k in ("esboco_R3_6", "esboco_R3_7", "residuo_fora_do_manifesto", "selo_anterior_v413", "kernel_manifesto_anterior_v413", "delta_bn", "util_bn", "autorizacao_bn") if not (PBN.get(k) or {}).get("sha256")]
        iguais = all((PBN.get(k) or {}).get("sha256") == sha(os.path.join(HERE, n)) for k, n in (("delta_bn", "delta_bn_v415.py"), ("util_bn", "util_bn_v415.py"), ("autorizacao_bn", "autorizacao_bn_v415.py")))
        return (not div and not obr and iguais and "cadeia_de_selos" not in PBN and (PBN.get("bancada_anterior_v413") or {}).get("version") == DBN.BANCADA_ANTERIOR), {"divergem": div, "faltam": obr, "iguais": iguais}
    tenta("PINOS_BN_v415.json: todo pino com arquivo confere com o disco; os anteriores da v413, o delta_bn, o util_bn e o autorizacao_bn presentes e iguais aos de hoje; SEM cadeia de selos", _pbn)
    for p in PBN.get("pendentes") or []:
        pend("PINOS_BN_v415.json: o pino %s esta' pendente" % p, "diff_e_pinos_bn_v415.py de novo quando o insumo existir")
    if (PBN.get("kernel_recibo") or {}).get("sha256"):
        tenta("a arvore so-fontes do recibo do kernel (campo arvore) existe", lambda: (os.path.isdir(str(U.ler_json(PBN["kernel_recibo"]["path"]).get("arvore"))), U.ler_json(PBN["kernel_recibo"]["path"]).get("arvore")))
        if (PBN.get("residuo_fora_do_manifesto") or {}).get("sha256"):   # [26/11]
            tenta("o recibo do kernel e' o KERNEL_RECIBO_R3_7 e cita a declaracao do residuo pinada (sha256)", lambda: (
                U.ler_json(PBN["kernel_recibo"]["path"]).get("contrato") == "KERNEL_RECIBO_R3_7"
                and ((U.ler_json(PBN["kernel_recibo"]["path"]).get("residuo_fora_do_manifesto") or {}).get("declaracao") or {}).get("sha256") == PBN["residuo_fora_do_manifesto"]["sha256"],
                U.ler_json(PBN["kernel_recibo"]["path"]).get("contrato")))
# a autorizacao do operador (so' se o ambiente a trouxer)
if not os.environ.get("V415_AUTORIZACAO_ARQ") and not os.environ.get("V415_AUTORIZACAO_OPERADOR"):
    pend("a autorizacao do operador (a fala por bytes e o evento da gerencia)", "ato do operador e da gerencia: V415_AUTORIZACAO_ARQ, V415_AUTORIZACAO_SHA256, V415_EVENTO_DECISAO, V415_EVENTO_DECISAO_HASH (evento_decisao_operador_v415.py anota o evento)")
else:
    def _aut():
        r = AU.ler()
        return True, {"fala_sha16": r["fala"]["sha256"][:16], "evento": r["evento_decisao"]["seq"]}
    tenta("a autorizacao do operador confere (a fala por bytes, o sha256 pinado, o evento da gerencia no livro inteiro)", _aut)
chk("o livro do quadro confere INTEIRO (cadeia de hash)", bool(U.livro_conferido(DBN.QUADRO)["n_elos"] > 0), None)
tenta("a ordem de 21/11 sobre a placa existe e fala da placa; o lancador da casa existe e tira CUDA_VISIBLE_DEVICES", lambda: (
    "placa" in U.texto_normalizado(open(DBN.FALA_GPU_21NOV, encoding="utf-8", errors="replace").read()) and os.path.isfile(DBN.INICIAR_PERSISTENTE)
    and bool(re.search(r'k\.upper\(\)\s*!=\s*"CUDA_VISIBLE_DEVICES"', open(DBN.INICIAR_PERSISTENTE, encoding="utf-8", errors="replace").read())), None))
# a forma estatica dos scripts do pos-selo
SCRIPTS = ["delta_bn_v415.py", "util_bn_v415.py", "autorizacao_bn_v415.py", "bn_v415.sh", "b3_recibo_v415.py", "recibo_parada_v415.py", "recibo_religamento_v415.py", "evento_c1_b3_v415.py", "evento_decisao_operador_v415.py",
           "fechar_bn_v415.py", "aviso_f06_v415.py", "gravar_pino_bateria_v415.py", "saude_bancada.py", "gerar_kernel_recibo_e_criterios_v415.py", "diff_e_pinos_bn_v415.py", "p00_precondicoes_bn_v415.py"]


def _estatico():
    sh = shutil.which("sh") or r"C:\Program Files\Git\usr\bin\sh.exe"
    falhas = []
    for n in SCRIPTS:
        p = os.path.join(HERE, n)
        if not os.path.isfile(p):
            falhas.append("ausente: " + n)
            continue
        t = open(p, "rb").read().decode("utf-8")
        if n.endswith(".py"):
            try:
                compile(t, p, "exec")
            except SyntaxError as e:
                falhas.append("nao compila: %s (%s)" % (n, e.msg))
        else:
            if subprocess.run([sh, "-n", p], capture_output=True, stdin=subprocess.DEVNULL).returncode != 0:
                falhas.append("sh -n recusa: " + n)
            if any(re.search(r"(python[^\s]*|\$PY)\s+(-[A-Za-z]+\s+)*-c\s", l) for l in t.splitlines() if l.strip() and not l.strip().startswith("#")):
                falhas.append("python -c num runner: " + n)
    return not falhas, falhas


tenta("os scripts do pos-selo existem, compilam (sem gravar .pyc), passam em `sh -n`, sem `python -c` nos .sh", _estatico)
tmps = [p for d in (HERE, DBN.SERVICO_DIR, DBN.SAIDAS_BN_DIR) for p in glob.glob(os.path.join(d, "**", "*.tmp"), recursive=True)]
chk("nenhum .tmp nas pastas do B(n)", not tmps, tmps[:5])
v = "TODAS PASSARAM" if (ok_all and not PEND) else ("NENHUMA FALHA, %d PENDENTE(S)" % len(PEND) if ok_all else "FALHOU")
out = {"contrato": "PRECONDICOES_BN_v415", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "veredito": v, "n_checagens": len(res), "n_ok": sum(1 for r in res if r.get("ok") is True),
       "n_falhas": sum(1 for r in res if r.get("ok") is False), "n_pendentes": len(PEND), "pendentes": PEND, "checagens": res, "escopo": "so leitura; o B(n) do passo simples v413 -> v415; NOT_FALSIFIED nao e' creditacao; o gate nao se move"}
p = DBN.PRECONDICOES_BN_ARQ
dados = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if os.path.exists(p):
    with open(p + ".bak_" + time.strftime("%Y%m%d_%H%M%S"), "xb") as fh:
        fh.write(open(p, "rb").read())
with open(p + ".tmp", "wb") as fh:
    fh.write(dados)
os.replace(p + ".tmp", p)
print("\nPRECONDICOES_BN:", v, "|", p)
sys.exit(0 if (ok_all and not PEND) else (3 if ok_all else 1))
