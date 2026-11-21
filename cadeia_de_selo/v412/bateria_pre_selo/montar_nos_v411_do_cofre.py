# -*- coding: utf-8 -*-
# [AUTORAL v412, 19/11/2026, claude-site-custodia (construtor), a serviço da gerência c1] a via B do B(n) pre-selo da v412 (decisao da gerencia c1 de 19/11/2026, recebida pelo construtor por mensagem)
"""montar_nos_v411_do_cofre.py -- monta bateria_pre_selo\\nos_v411_do_cofre\\: a reconstrucao do Nos da v411 SO com os arquivos que a fase pre_selo do esboco R3.6 le do --nos
(ler_nos, l.550-637: um.py, um_absoluto_selo.json, um_absoluto.json e o tgl_kernel_proof_manifest.json que o selo pina; o T01 rele o um.py e o selo; o T12 rele o um.py), copiados BYTE A BYTE do cofre
vault\\originals_copy\\um_unificado_v411. Cada sha256 e' conferido contra o CUSTODY_MANIFEST.json do cofre e contra o selo da v411 (que pina os outros tres; o selo, que nao se pina a si mesmo, contra o
selo que a Bancada de producao pina e contra a copia v412\\base_v411). Nada do cofre tgl_kernel_v411 e' copiado: o pre-selo nao le a arvore do kernel pelo --nos (so' o manifesto do kernel).
Grava ao lado MOMENTO_DO_PRE_SELO.json com a verdade do momento: quando, de onde vieram os bytes, e que o Nos canonico ja' esta' na v412.
So' LE o cofre, o Nos canonico e o manifesto da Bancada de producao; escreve so' a pasta nova e o MOMENTO (temporario -> tamanho -> troca). Recusa se a pasta ou o MOMENTO ja existirem. Nenhum hash digitado.
uso: python -I -B -X utf8 montar_nos_v411_do_cofre.py"""
import datetime
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))                   # ...\cadeia_de_selo\v412\bateria_pre_selo
V = os.path.dirname(HERE)                                           # ...\cadeia_de_selo\v412
CENTRAL = os.path.dirname(os.path.dirname(os.path.dirname(V)))       # ...\Central de Patentes
COFRE = os.path.join(CENTRAL, "vault", "originals_copy", "um_unificado_v411")
CM_P = os.path.join(COFRE, "CUSTODY_MANIFEST.json")
DEST = os.path.join(HERE, "nos_v411_do_cofre")
MOM = os.path.join(HERE, "MOMENTO_DO_PRE_SELO.json")
NOS = os.path.join("C:" + os.sep, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "Nós")
BANCADA_MAN = os.path.join("C:" + os.sep, "IALD", "Bancada_Um", "canonical_contracts.json")
BASE_SELO = os.path.join(V, "base_v411", "um_absoluto_selo.json")
ARQUIVOS = ("um.py", "um_absoluto_selo.json", "um_absoluto.json", "tgl_kernel_proof_manifest.json")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rd(p):
    with open(p, "rb") as fh:
        return fh.read()


def gravar(p, b):
    t = p + ".tmp"
    with open(t, "xb") as fh:
        fh.write(b)
    if os.path.getsize(t) != len(b):
        raise SystemExit("tamanho do temporario nao confere: " + t)
    os.replace(t, p)
    if sha(rd(p)) != sha(b):
        raise SystemExit("os bytes gravados nao conferem: " + p)


if os.path.exists(DEST) or os.path.exists(MOM):
    raise SystemExit("ja existe, nao sobrescrevo: %s ou %s" % (DEST, MOM))
cm_raw = rd(CM_P)
cm = json.loads(cm_raw.decode("utf-8"))
if not (cm.get("version") == "v411" and cm.get("um_version_no_selo") == "v411" and cm.get("mismatches") == 0):
    raise SystemExit("o CUSTODY_MANIFEST do cofre nao e' o da v411 sem divergencia: %r" % ({k: cm.get(k) for k in ("version", "um_version_no_selo", "mismatches")},))
cma = {a["file"]: a for a in cm["artifacts"]}
selo_raw = rd(os.path.join(COFRE, "um_absoluto_selo.json"))
selo = json.loads(selo_raw.decode("utf-8"))
if selo.get("um_version") != "v411":
    raise SystemExit("o selo do cofre nao e' o da v411: %r" % selo.get("um_version"))
ban = json.loads(rd(BANCADA_MAN).decode("utf-8"))                   # so' leitura da producao
can = ban.get("canonical") or {}
sinc = ban.get("sincronizacao") or {}

dados, linhas = {}, []
for nome in ARQUIVOS:
    b = rd(os.path.join(COFRE, nome))
    h = sha(b)
    ent = cma.get(nome)
    if not ent or ent.get("sha256") != h:
        raise SystemExit("o arquivo do cofre nao e' o do manifesto do cofre: %s (%s != %s)" % (nome, h[:16], str((ent or {}).get("sha256"))[:16]))
    lin = {"arquivo": nome, "bytes": len(b), "sha256": h, "origem": os.path.join(COFRE, nome),
           "manifesto_do_cofre": {"sha256": ent["sha256"], "matches_seal": ent.get("matches_seal"), "estatuto": ent.get("estatuto"), "igual": True}}
    if nome == "um_absoluto_selo.json":
        ok_ban, ok_base = h == (can.get("seal") or {}).get("sha256"), h == sha(rd(BASE_SELO))
        if not (ok_ban and ok_base):
            raise SystemExit("o selo do cofre nao e' o selo da v411 que a Bancada pina ou o da base_v411: bancada=%s base=%s" % (ok_ban, ok_base))
        lin["contra_o_selo_v411"] = {"e_o_proprio_selo": True, "um_version": selo.get("um_version"), "igual_ao_selo_pinado_pela_bancada": True, "igual_a_copia_v412_base_v411": True}
    else:
        pin = (selo.get("sha256") or {}).get(nome)
        if pin != h:
            raise SystemExit("o selo da v411 nao pina este arquivo: %s (%s != %s)" % (nome, h[:16], str(pin)[:16]))
        lin["contra_o_selo_v411"] = {"pino_do_selo_v411": pin, "igual": True}
    if nome == "um.py":
        if h != (can.get("script") or {}).get("sha256"):
            raise SystemExit("o um.py do cofre nao e' o que a Bancada pina")
        lin["igual_ao_um_py_pinado_pela_bancada"] = True
    if nome == "tgl_kernel_proof_manifest.json":
        if h != str(sinc.get("kernel_manifesto_sha256") or "").lower():
            raise SystemExit("o manifesto do kernel do cofre nao e' o que a Bancada registrou")
        lin["igual_ao_manifesto_do_kernel_registrado_pela_bancada"] = True
    dados[nome] = b
    linhas.append(lin)

os.makedirs(DEST)
for nome, b in dados.items():
    gravar(os.path.join(DEST, nome), b)
if sorted(os.listdir(DEST)) != sorted(ARQUIVOS):
    raise SystemExit("a pasta nova tem outro conteudo: %r" % sorted(os.listdir(DEST)))

sn_raw = rd(os.path.join(NOS, "um_absoluto_selo.json"))
sn = json.loads(sn_raw.decode("utf-8"))
um_nos = sha(rd(os.path.join(NOS, "um.py")))
quando = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
mom = {
    "contrato": "MOMENTO_DO_PRE_SELO_v412",
    "quando": quando,
    "quem": "claude-site-custodia (construtor), a servico da gerencia c1",
    "decisao": ("via (B) da gerencia c1, 19/11/2026 (redacao do construtor da mensagem da gerencia; a decisao do autor esta' sendo levada a ele): o pre-selo do B(n) da v412 e' ENSAIO em copia, "
                "com --nos apontando para esta reconstrucao do Nos da v411 tirada byte a byte do cofre; nenhuma trava afrouxada; se o pos-selo recusar, a recusa e' resultado"),
    "verdade_do_momento": ("montado em %s, DEPOIS do selo da v412: o Nos canonico ja' esta' na v412 (selo um_version %s, timestamp %s, um.py %s). Os bytes sao os da v411 guardados no cofre; "
                           "nada aqui e' anterior ao selo da v412 nem pode ser lido como se fosse" % (quando, sn.get("um_version"), sn.get("timestamp"), um_nos[:16])),
    "nos_canonico_agora": {"dir": NOS, "selo_um_version": sn.get("um_version"), "selo_timestamp": sn.get("timestamp"), "selo_sha256": sha(sn_raw), "um_py_sha256": um_nos,
                           "selo_pina_o_um_py_do_disco": (sn.get("sha256") or {}).get("um.py") == um_nos},
    "bancada_de_producao_agora": {"deployment_id": ban.get("deployment_id"), "version": can.get("version"), "um_py_pinado": (can.get("script") or {}).get("sha256"),
                                  "seal_sha_pinado": (can.get("seal") or {}).get("sha256"), "kernel_manifesto_registrado": sinc.get("kernel_manifesto_sha256"), "lida_so_para_conferir": True},
    "origem": {"cofre": COFRE, "custody_manifest": {"path": CM_P, "sha256": sha(cm_raw), "version": cm.get("version"), "seal_timestamp": cm.get("seal_timestamp"), "mismatches": cm.get("mismatches")}},
    "reconstrucao": {"dir": DEST, "n": len(linhas), "arquivos": linhas},
    "o_que_o_pre_selo_le_do_nos": {
        "ler_nos_R3_6_l550_637": ["um.py", "um_absoluto_selo.json", "um_absoluto.json", "tgl_kernel_proof_manifest.json (so' porque o selo o pina; a raiz, o Audit e a impressao formal saem do formal_files_sha256 dele)"],
        "bateria": "T01_IDENTIDADE rele <nos>\\um.py e <nos>\\um_absoluto_selo.json; T12_T13_T14 rele <nos>\\um.py (as outras fontes pre-registradas do T12 sao caminhos ABSOLUTOS do Nos canonico, nao do --nos); os demais testes leem a copia da Bancada",
        "nao_le": "a arvore tgl_kernel do --nos: por isso nada do cofre tgl_kernel_v411 foi copiado"},
    "aviso_lido_no_codigo": ("[DERIVADO da leitura do esboco R3.6, nao executado] com --producao, um --nos que nao e' o Nos pinado pelo manifesto da Bancada (identidade st_dev+st_ino, mesmo_no) "
                             "e' recusado NOS_DIFERENTE_DO_PINADO (l.2789-2792), com RECUSA_ em --saida e nada gravado na Bancada; com --sandbox na producao, SANDBOX_NA_PRODUCAO (l.2640-2641); "
                             "e ja_sincronizada exige o Nos pinado (l.2809-2811), sem o que o veredito nao e' JA_SINCRONIZADA, o unico que o pos-selo aceita sem salto (l.1086-1088)"),
    "script": {"path": os.path.abspath(__file__), "sha256": sha(rd(os.path.abspath(__file__)))},
    "escopo": "copia de bytes conferida; nada gravado na Bancada nem no Nos; validade nao e' creditacao; NOT_FALSIFIED nao e' CONFIRMED; o gate nao se move",
}
gravar(MOM, (json.dumps(mom, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"momento": MOM, "momento_sha16": sha(rd(MOM))[:16], "pasta": DEST, "arquivos": {x["arquivo"]: x["sha256"][:16] for x in linhas},
                  "nos_canonico": [sn.get("um_version"), um_nos[:16]], "bancada": ban.get("deployment_id")}, ensure_ascii=False))
