# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a servico da gerencia c1] sobre a subida mecanica de rotulo v411 -> v412 (a copia de bytes dela fica ao lado: recibo_religamento_v412.py.bak_20261119_bump). A ORDEM da v412 e' a autorizacao do operador ao ciclo da Bancada, registrada no evento 1687 do quadro (AVISO_AUTORIZACAO_RECEBIDA, v412, F0.6):
# a subida mecanica apontava para um arquivo de fala com o rotulo v412 que NAO existe; agora o evento e' lido do livro do quadro pela seq, o recibo da resposta e' o arquivo que o evento nomeia, conferido pelo sha256 que o evento registra, e a resposta inteira, o sha16 do recibo e a data do evento sao LIDOS na hora (nada digitado).
# Ao lado do evento 1687 (que segue conferido inteiro, sem nada afrouxado), a ORDEM DIRETA do operador do mesmo dia, a fala que manda executar o evento 1687 (o arquivo em work\iald_v412_20261119\bench e' so' a fala): lida inteira do arquivo, o sha16 calculado na hora; a fala tem de nomear o evento e a v412, e a fala inteira e o sha16 tem de estar no texto passado, que o recibo guarda em autorizacao_do_operador.
# O resto do corpo e' o do molde com os rotulos subidos, conferido linha a linha (o passo B21, a geracao anterior lida do recibo do B(n) da v411, a versao servida v412, o deployment B<n>-v412-<data>-R1 do APLICAR, as chaves do recibo REAL da v411): nada de bundle nem de hash digitado.
# (historico: o molde e' v411/bancada_B3_servico/recibo_religamento_v411.py, cujo corpo vem da adaptacao da v408 [fork C], conferido de versao a versao; as datas das ordens anteriores nao ficam no script porque o conferidor estatico as recusa; diffs desta adaptacao em v412/revisao_19nov/)
# O resto (geracao B<n> lida do recibo do B(n), deployment B<n>-v412-<data>-R1, versao servida v412, manifesto e um.py conferidos) e' generico e nao tem bundle, contagem de modulos nem hash digitado.
"""10-ter da v412: recibo do religamento do servico da Bancada Um, no molde do recibo_religamento_v411.py + completar_recibos.py.
Confere a identidade servida contra o Nos (sha do um.py lido na hora) e contra o recibo do 10-bis (manifesto novo lido do arquivo). Passo da Bancada: B21 (a producao pinava B20-v411-20261113-R1); o deployment servido tem de ser o que o APLICAR deixou (B21-v412-<data>-R1, lido do recibo do B(n)).
A autorizacao e' a do operador ao ciclo da Bancada, de 19/11/2026 (evento 1687 do quadro: a resposta e' lida do recibo que o evento nomeia e conferida contra o texto passado pela gerencia), citada ao lado da ordem direta do operador do mesmo dia (a fala lida do arquivo)."""
import datetime
import glob
import hashlib
import json
import os
import re
import subprocess
import urllib.request

D = os.path.dirname(os.path.abspath(__file__))
AUT = os.environ.get("V412_AUTORIZACAO_OPERADOR", "").strip()
assert AUT, "defina V412_AUTORIZACAO_OPERADOR com a ordem do operador que cobre este ato (data e texto): o script nao presume autorizacao"
# a autorizacao tem de ser a do operador ao ciclo da Bancada da v412 (o evento 1687, AVISO_AUTORIZACAO_RECEBIDA, F0.6; nao a ordem da v411 nem as anteriores): o evento e' LIDO do livro do quadro pela seq; o recibo da resposta e' o arquivo que o evento
# nomeia, conferido pelo sha256 que o evento registra; a resposta inteira, o sha16 do recibo, a data do evento e o numero dele (lidos agora, nunca digitados) tem de estar no texto passado pela gerencia
QUADRO = r"C:\IALD\PROGRAMA_IALD\eventos.jsonl"
SEQ_ORDEM = 1687


def evento(seq):
    """o evento `seq` do livro do quadro, lido agora: uma e so' uma linha com essa seq (linha que nao le como JSON nao conta)."""
    achados = []
    with open(QUADRO, encoding="utf-8") as fh:
        for linha in fh:
            linha = linha.strip()
            if not linha.startswith("{"):
                continue
            try:
                e_ = json.loads(linha)
            except ValueError:
                continue
            if e_.get("seq") == seq:
                achados.append(e_)
    assert len(achados) == 1, ("o evento %r nao esta uma (e so' uma) vez no livro do quadro" % (seq,), len(achados))
    return achados[0]


EV = evento(SEQ_ORDEM)
DD = EV.get("dados") or {}
assert EV.get("tipo") == "AVISO_AUTORIZACAO_RECEBIDA" and DD.get("versao") == "v412" and DD.get("unidade") == "F0.6" and DD.get("recibo") and DD.get("sha256"), ("o evento %d nao e' o aviso da autorizacao do operador ao ciclo da Bancada da v412 (F0.6)" % SEQ_ORDEM, EV.get("tipo"), DD.get("versao"), DD.get("unidade"))
ORDEM = DD["recibo"]   # o recibo da resposta do operador: o arquivo que o evento nomeia (lido do evento, nunca digitado aqui)
ORDEM_BYTES = open(ORDEM, "rb").read()
assert hashlib.sha256(ORDEM_BYTES).hexdigest() == DD["sha256"], "o recibo da resposta do operador diverge do sha256 que o evento %d registra" % SEQ_ORDEM
ORDEM_SHA16 = hashlib.sha256(ORDEM_BYTES).hexdigest()[:16]
FRASE_DA_ORDEM = str(json.loads(ORDEM_BYTES.decode("utf-8"))["bench"]["answer"]).strip()   # a resposta inteira do operador, LIDA do recibo (nunca digitada aqui)
ORDEM_DATA = "%s/%s/%s" % (EV["quando"][8:10], EV["quando"][5:7], EV["quando"][0:4])   # a data do evento, lida do livro
assert FRASE_DA_ORDEM in ORDEM_BYTES.decode("utf-8") and len(FRASE_DA_ORDEM) >= 20 and FRASE_DA_ORDEM in AUT and ORDEM_SHA16 in AUT and ORDEM_DATA in AUT and ("evento %d" % SEQ_ORDEM) in AUT, "a autorizacao passada nao e' a do operador ao ciclo da Bancada (o evento %d: o sha16 do recibo lido do arquivo, a resposta inteira, a data e o numero do evento no texto)" % SEQ_ORDEM
# a ORDEM DIRETA do operador, do mesmo dia, citada AO LADO do evento (nao o substitui: a conferencia do evento, acima, segue inteira): o arquivo e' so' a fala, LIDA inteira (nunca digitada aqui), e o sha16 sai do arquivo;
# a fala tem de nomear o mesmo evento e a v412, e a fala inteira e o sha16 tem de estar no texto passado pela gerencia
ORDEM_DIRETA = os.path.join(D, "..", "..", "..", "iald_v412_20261119", "bench", "OPERADOR_19nov_execute_o_evento_1687_e_devolva_o_recibo_da_B21_verbatim.txt")
ORDEM_DIRETA_BYTES = open(ORDEM_DIRETA, "rb").read()
ORDEM_DIRETA_SHA16 = hashlib.sha256(ORDEM_DIRETA_BYTES).hexdigest()[:16]
FALA_DIRETA = ORDEM_DIRETA_BYTES.decode("utf-8").strip()   # a fala inteira da ordem direta, LIDA do arquivo (nunca digitada aqui)
assert len(FALA_DIRETA) >= 20 and ("evento %d" % SEQ_ORDEM) in FALA_DIRETA and "v412" in FALA_DIRETA and FALA_DIRETA in AUT and ORDEM_DIRETA_SHA16 in AUT, "a autorizacao passada nao cita a ordem direta do operador ao lado do evento %d (a fala inteira, lida do arquivo, e o sha16 dele no texto; a fala tem de nomear o evento e a v412)" % SEQ_ORDEM
NOS = r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós"
um_sha = hashlib.sha256(open(os.path.join(NOS, "um.py"), "rb").read()).hexdigest()
rb = sorted(glob.glob(os.path.join(D, "..", "bancada_B3", "RECIBO_SINCRONIZACAO_v412_*.json")))
assert len(rb) == 1, rb
b = json.load(open(rb[0], encoding="utf-8"))
n_esp = int(b["manifesto_anterior"]["deployment_id"].split("-")[0][1:]) + 1   # B<n>: a geracao do manifesto anterior + 1
rb_ant = sorted(glob.glob(os.path.join(D, "..", "..", "v411", "bancada_B3", "RECIBO_SINCRONIZACAO_v411_*.json")))
assert len(rb_ant) == 1, rb_ant
ger_ant = int(json.load(open(rb_ant[0], encoding="utf-8"))["manifesto_novo"]["deployment_id"].split("-")[0][1:])   # a geracao que o B(n) da v411 deixou na Bancada
assert n_esp == ger_ant + 1, ("o manifesto anterior do B(n) da v412 nao e o que o B(n) da v411 deixou na Bancada", n_esp, ger_ant)
assert b["veredito"].startswith("REPINADA_B%d__APLICADA__SERVICO_DEVE_SER_REINICIADO_COM_RECIBO" % n_esp), b["veredito"]
assert "__SALTO_" not in b["veredito"], b["veredito"]   # passo simples: a Bancada pinava a v411 e o Nos passou a v412
man_novo = b["aplicacao"]["pos_conferencia"]["canonical_manifest_sha256"]
dep_esp = b["manifesto_novo"]["deployment_id"]   # o deployment que o APLICAR deixou na Bancada: B<n>-v412-<data>-R1 (B21 aqui)
assert re.fullmatch(r"B%d-v412-[0-9]{8}-R1" % n_esp, dep_esp) and b["aplicacao"]["pos_conferencia"]["deployment_id"] == dep_esp, (dep_esp, b["aplicacao"]["pos_conferencia"]["deployment_id"])
c = json.loads(urllib.request.urlopen("http://127.0.0.1:18777/api/contratos", timeout=15).read().decode("utf-8"))
e = json.loads(urllib.request.urlopen("http://127.0.0.1:18777/api/estado", timeout=15).read().decode("utf-8"))
assert c.get("canonical_version") == "v412", c.get("canonical_version")
assert c.get("deployment_id") == dep_esp, (c.get("deployment_id"), dep_esp)
assert c.get("canonical_manifest_sha256") == man_novo, (c.get("canonical_manifest_sha256"), man_novo)
assert c.get("um_py_sha256") == um_sha, (c.get("um_py_sha256"), um_sha)
pid = subprocess.run(["powershell", "-NoProfile", "-Command",
                      "(Get-NetTCPConnection -State Listen -LocalPort 18777).OwningProcess"], capture_output=True, text=True).stdout.strip()
agora = datetime.datetime.now().astimezone().isoformat()
rec = {"passo": "10-ter", "servico": "um_bancada.py", "porta": 18777,
       "comando": r'"C:\Python314\pythonw.exe" -X utf8 C:\IALD\Bancada_Um\um_bancada.py',
       "no_ar_desde": e.get("no_ar_desde"), "pronta": e.get("pronta"),
       "identidade": {k: c.get(k) for k in ("deployment_id", "canonical_version", "um_py_sha256", "seal_sha256", "canonical_manifest_sha256")},
       "versao_servida": c.get("canonical_version"), "manifesto_sha256": c.get("canonical_manifest_sha256"),
       "recibo_do_10_bis": {"path": os.path.abspath(rb[0]), "sha256": hashlib.sha256(open(rb[0], "rb").read()).hexdigest()},
       "pid": int(pid.splitlines()[0]),
       "mcp": "a reconexao dos adaptadores MCP das sessoes (/mcp) e ato do operador em cada sessao aberta",
       "hora_recibo": agora, "hora": agora,
       "autor": "claude-c1 (gerencia)", "autorizacao_do_operador": AUT}
p = os.path.join(D, "RECIBO_RELIGAMENTO_v412.json")
assert not os.path.exists(p), "o recibo ja existe: nao sobrescrevo"
open(p + ".tmp", "w", encoding="utf-8").write(json.dumps(rec, ensure_ascii=False, indent=1))
os.replace(p + ".tmp", p)
print("ok", p, "pid", rec["pid"], rec["versao_servida"], rec["manifesto_sha256"][:16], "um.py", um_sha[:16])
