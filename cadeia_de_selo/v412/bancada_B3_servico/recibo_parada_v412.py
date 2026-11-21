# [ADAPTADO v412, 19/11/2026, claude-site-custodia (construtor), a servico da gerencia c1] sobre a subida mecanica de rotulo v411 -> v412 (a copia de bytes dela fica ao lado: recibo_parada_v412.py.bak_20261119_bump). (1) A ORDEM da v412 e' a autorizacao do operador ao ciclo da Bancada, registrada no evento 1687 do quadro (AVISO_AUTORIZACAO_RECEBIDA, v412, F0.6): a subida mecanica apontava para um arquivo de fala com o rotulo v412 que NAO existe;
# agora o evento e' lido do livro do quadro pela seq, o recibo da resposta e' o arquivo que o evento nomeia, conferido pelo sha256 que o evento registra, e a resposta inteira, o sha16 do recibo e a data do evento sao LIDOS na hora (nada digitado). (2) O servico ja estava fora do ar quando o B(n) da v412 comecou: o recibo ganha DOIS modos, escolhidos por V412_PARADA e nunca presumidos:
# pelo_pid (o molde da v411: o servico no ar, parado pelo PID lido da porta, com V412_PID_PARADO e V412_PID_PARADO_CRIADO) e ja_fora_do_ar (o precedente da v394: NADA foi parado; o pid do recibo e' o ultimo conhecido, o do religamento da v411, dito como tal; o recibo guarda o diagnostico anterior ao ciclo, o do evento que o 1687 complementa, conferido pelo sha256 que aquele evento registra, e a conferencia de agora).
# As chaves do recibo sao as do recibo REAL da v411 nos dois modos; nada de bundle nem de hash digitado.
# (3) Ao lado do evento 1687 (que segue conferido inteiro, sem nada afrouxado), a ORDEM DIRETA do operador do mesmo dia, a fala que manda executar o evento 1687 (o arquivo em work\iald_v412_20261119\bench e' so' a fala): lida inteira do arquivo, o sha16 calculado na hora; a fala tem de nomear o evento e a v412, e a fala inteira e o sha16 tem de estar no texto passado, que o recibo guarda em autorizacao_do_operador.
# (historico: o molde e' v411/bancada_B3_servico/recibo_parada_v411.py, cujo corpo vem da adaptacao da v408 [fork C], conferido de versao a versao; o modo ja_fora_do_ar segue v394/bancada_B3_servico/recibo_parada_v394.py; as datas das ordens anteriores nao ficam no script porque o conferidor estatico as recusa; diffs desta adaptacao em v412/revisao_19nov/)
"""10-bis-a da v412: recibo da parada do servico da Bancada Um (porta 18777), no molde do recibo_parada_v411.py (e, para o servico que ja estava fora do ar, no do recibo_parada_v394.py). Passo da Bancada: B21 (a producao pina B20-v411-20261113-R1). A autorizacao e' a do operador ao ciclo da Bancada, de 19/11/2026 (evento 1687 do quadro: a resposta e' lida do recibo que o evento nomeia e conferida contra o texto passado pela gerencia), citada ao lado da ordem direta do operador do mesmo dia (a fala lida do arquivo).
O ultimo religamento conhecido e' o do B(n) da v411 (RECIBO_RELIGAMENTO_v411.json, em v411/bancada_B3_servico). Com V412_PARADA=pelo_pid, o PID registrado e' o LIDO DA PORTA antes da parada e o recibo diz se e' o mesmo do religamento da v411. Com V412_PARADA=ja_fora_do_ar, nenhum PID foi parado: o recibo diz isso, registra o ultimo PID conhecido como tal e guarda a evidencia."""
import datetime
import hashlib
import json
import os
import socket
import subprocess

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
MODO = os.environ.get("V412_PARADA", "").strip()
assert MODO in ("pelo_pid", "ja_fora_do_ar"), "defina V412_PARADA=pelo_pid (o servico estava no ar e foi parado pelo PID lido da porta; com V412_PID_PARADO e V412_PID_PARADO_CRIADO) ou V412_PARADA=ja_fora_do_ar (o servico ja estava fora do ar quando o B(n) comecou: nada foi parado): o script nao presume qual"
s = socket.socket()
s.settimeout(1)
aberta = s.connect_ex(("127.0.0.1", 18777)) == 0
s.close()
assert not aberta, "a porta 18777 esta aberta: parar o servico pelo PID antes deste recibo"
ps = subprocess.run(["powershell", "-NoProfile", "-Command",
                     "(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*um_bancada.py*' -and $_.ProcessId -ne $PID } | "
                     "Measure-Object).Count"], capture_output=True, text=True)
n_proc = int(ps.stdout.strip().splitlines()[-1])
assert n_proc == 0, "ha %d processo(s) um_bancada.py vivos: parar pelo PID antes deste recibo" % n_proc
rel411 = json.load(open(os.path.join(D, "..", "..", "v411", "bancada_B3_servico", "RECIBO_RELIGAMENTO_v411.json"), encoding="utf-8"))   # o ultimo religamento conhecido: o do B(n) da v411 (o servico que a v411 deixou no ar)
pid_v411 = rel411["pid"]
assert str(pid_v411).isdigit() and rel411.get("no_ar_desde") and rel411.get("hora_recibo"), rel411
if MODO == "pelo_pid":
    # emenda da gerencia c1 (28/10/2026, antes do uso): o numero corrige a frase -- o PID registrado e o LIDO DA PORTA antes da parada (V412_PID_PARADO), nao o de nenhum recibo anterior,
    # porque o servico pode ter sido religado de novo depois do ultimo recibo (o processo da porta foi criado em outra hora); o PID do recibo anterior (o da v411) fica ao lado, como referencia.
    PIDP = os.environ.get("V412_PID_PARADO", "").strip()
    assert PIDP.isdigit(), "defina V412_PID_PARADO com o PID lido da porta 18777 antes da parada (linha de comando conferida): o script nao presume o PID"
    CRIADO = os.environ.get("V412_PID_PARADO_CRIADO", "").strip()
    assert CRIADO, "defina V412_PID_PARADO_CRIADO com a data/hora de criacao do processo parado (lida de Win32_Process antes da parada)"
    vivo = subprocess.run(["powershell", "-NoProfile", "-Command", "(Get-Process -Id %s -ErrorAction SilentlyContinue | Measure-Object).Count" % PIDP], capture_output=True, text=True)
    assert vivo.stdout.strip().splitlines()[-1] == "0", "o PID %s ainda existe: a parada nao se consumou" % PIDP
    PID_REC = int(PIDP)
    PID_ESTADO = "PID lido da porta 18777 antes da parada (processo criado em %s; linha de comando conferida), parado pelo PID; conferido aqui que ja nao existe; o recibo do religamento da v411 (RECIBO_RELIGAMENTO_v411.json, de %s/%s) registrou o PID %s, no ar desde %s: %s" % (CRIADO, rel411["hora_recibo"][8:10], rel411["hora_recibo"][5:7], pid_v411, rel411["no_ar_desde"], "igual ao parado" if str(pid_v411) == PIDP else "diferente do parado (o servico foi religado de novo depois do religamento da v411)")
    NOTA = ("nenhum processo um_bancada.py vivo e a porta 18777 fechada, conferidos por este script no momento do recibo; o script nao para nada: o servico foi religado no passo %s da v411 (PID %s, no ar desde %s); o PID parado, %s, e o lido da porta, "
            "e a parada que precede este recibo e feita pelo PID (nunca por nome), nao por este script; quem a executou e sob que ordem do operador consta em autorizacao_do_operador" % (rel411.get("passo"), pid_v411, rel411["no_ar_desde"], PIDP))
else:
    # ja_fora_do_ar (o precedente do recibo_parada_v394.py): o servico ja estava fora do ar quando o B(n) da v412 comecou; NADA foi parado por esta cadeia e o recibo nao finge uma parada: o pid do recibo e' o ultimo conhecido
    # (o do religamento da v411), dito como tal; a evidencia e' o diagnostico anterior ao ciclo (o do evento que o 1687 complementa, conferido pelo sha256 que aquele evento registra) e a conferencia de agora (porta e processos, acima)
    assert not os.environ.get("V412_PID_PARADO", "").strip() and not os.environ.get("V412_PID_PARADO_CRIADO", "").strip(), "no modo ja_fora_do_ar nenhum PID foi parado: V412_PID_PARADO e V412_PID_PARADO_CRIADO nao podem estar definidos (se houve parada, o modo e' pelo_pid)"
    SEQ_DIAG = DD.get("em_complemento_ao_evento")
    assert isinstance(SEQ_DIAG, int), ("o evento %d nao diz qual evento complementa (em_complemento_ao_evento)" % SEQ_ORDEM, SEQ_DIAG)
    DG = (evento(SEQ_DIAG).get("dados") or {}).get("diagnostico") or {}
    assert DG.get("path") and DG.get("sha256"), ("o evento %d nao registra o diagnostico da Bancada (path e sha256)" % SEQ_DIAG, DG)
    DG_BYTES = open(DG["path"], "rb").read()
    assert hashlib.sha256(DG_BYTES).hexdigest() == DG["sha256"], "o diagnostico da Bancada diverge do sha256 que o evento %d registra" % SEQ_DIAG
    DIAG = json.loads(DG_BYTES.decode("utf-8"))
    VIVO_DIAG = DIAG.get("live") or {}
    assert VIVO_DIAG.get("processos_correspondentes") == 0 and DIAG.get("observado_em"), ("o diagnostico anterior ao ciclo nao diz servico fora do ar (processos_correspondentes 0 e observado_em)", VIVO_DIAG, DIAG.get("observado_em"))
    ult = subprocess.run(["powershell", "-NoProfile", "-Command", "$p = Get-CimInstance Win32_Process -Filter 'ProcessId=%d'; if ($p) { 'VIVO|' + $p.CommandLine } else { 'AUSENTE' }" % int(pid_v411)], capture_output=True, text=True)
    ULT = (ult.stdout.strip().splitlines() or ["ILEGIVEL"])[-1].strip()
    assert ULT == "AUSENTE" or (ULT.startswith("VIVO|") and "um_bancada" not in ULT), ("o ultimo PID conhecido (%s) nao foi lido como ausente nem como outro programa" % pid_v411, ULT)
    boot = subprocess.run(["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_OperatingSystem).LastBootUpTime.ToString('yyyy-MM-ddTHH:mm:ss')"], capture_output=True, text=True)
    BOOT = ((boot.stdout.strip().splitlines() or ["ilegivel"])[-1].strip()) if boot.returncode == 0 else "ilegivel (rc %d)" % boot.returncode
    PID_REC = int(pid_v411)
    PID_ESTADO = "nenhum PID foi parado: o servico ja estava fora do ar quando o B(n) da v412 comecou; %s e' o ultimo PID conhecido, o do religamento da v411 (RECIBO_RELIGAMENTO_v411.json, de %s/%s; no ar desde %s), e hoje %s" % (pid_v411, rel411["hora_recibo"][8:10], rel411["hora_recibo"][5:7], rel411["no_ar_desde"], "o processo ja nao existe" if ULT == "AUSENTE" else "o PID existe, mas e' outro programa (PID reusado): " + ULT[5:][:160])
    NOTA = ("o servico ja estava fora do ar antes do B(n) da v412: o diagnostico de %s (%s, sha256 %s, registrado no evento %d) viu %r e %d processo(s) um_bancada.py; este script conferiu de novo, no momento do recibo, a porta 18777 fechada e nenhum processo um_bancada.py vivo; "
            "ultimo boot da maquina (lido agora): %s; NADA foi parado por esta cadeia, e o pid deste recibo e' o ultimo conhecido (o do religamento da v411), nao um PID parado; quem conferiu e sob que ordem do operador consta em autorizacao_do_operador"
            % (DIAG["observado_em"], os.path.basename(DG["path"]), DG["sha256"][:16], SEQ_DIAG, VIVO_DIAG.get("resultado"), VIVO_DIAG.get("processos_correspondentes"), BOOT))
agora = datetime.datetime.now().astimezone().isoformat()
rec = {"passo": "10-bis-a", "servico": "um_bancada.py", "pid": PID_REC,
       "pid_estado": PID_ESTADO,
       "processos_um_bancada_vivos": n_proc,
       "linha_de_comando": r'"C:\Python314\pythonw.exe" -X utf8 C:\IALD\Bancada_Um\um_bancada.py',
       "porta": 18777, "porta_fechada": True,
       "hora_recibo": agora, "hora": agora,
       "nota": NOTA,
       "religar": r'"C:\Python314\pythonw.exe" -X utf8 C:\IALD\Bancada_Um\um_bancada.py',
       "autor": "claude-c1 (gerencia)", "autorizacao_do_operador": AUT}
p = os.path.join(D, "RECIBO_PARADA_v412.json")
assert not os.path.exists(p), "o recibo ja existe: nao sobrescrevo"
open(p + ".tmp", "w", encoding="utf-8").write(json.dumps(rec, ensure_ascii=False, indent=1))
os.replace(p + ".tmp", p)
print("ok", p, "modo", MODO, "pid", PID_REC, "pid_recibo_v411", pid_v411, "processos", n_proc)
