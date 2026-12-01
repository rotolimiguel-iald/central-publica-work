# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] molde v413/bancada/recibo_parada_v413.py (os dois modos, as chaves do recibo REAL, o livro do quadro conferido INTEIRO), com as diferencas da v415: (a) a Bancada ESTA no ar
# (PID 52908 lido em 22/11, ligada pelo lancador da casa): o modo principal e' PARAR PELO PID LIDO DA PORTA, feito por este script depois de conferir, pela linha de comando e pela hora de criacao (Win32_Process), que quem escuta
# na porta e' o um_bancada.py desta Bancada -- nunca por nome; (b) a autorizacao e' a fala do operador por bytes + o evento da gerencia (autorizacao_bn_v415.py); (c) nao ha recibo de religamento anterior do B(n): o ultimo PID conhecido, no modo ja_fora_do_ar, vem do ambiente.
"""10-bis-a da v415: a parada do servico da Bancada Um (porta lida do delta_bn) e o recibo dela. Modos (V415_PARADA):
  parar_pelo_pid        le o PID que escuta na porta (Get-NetTCPConnection), confere que o processo e' o um_bancada.py DESTA Bancada (nome python/pythonw, linha de comando com o caminho do um_bancada.py, e ele e' o UNICO),
                        grava a hora de criacao, e o PARA pelo PID (util.parar_pelo_pid: relida na mesma consulta; nunca por nome); espera a porta fechar; grava o recibo (modo pelo_pid). Com --seco: faz todas as conferencias,
                        imprime o que faria e NAO para nem grava nada. V415_PID_ESPERADO e V415_PID_CRIADO (opcionais) travam o PID e a hora de criacao que a gerencia/o operador leram.
  registrar_pid_parado  o operador JA parou o servico pelo PID fora deste script: V415_PID_PARADO e V415_PID_PARADO_CRIADO (lidos antes da parada); confere que o PID ja nao existe e a porta esta fechada; grava o recibo (modo pelo_pid).
  ja_fora_do_ar         nada foi parado (o servico ja estava fora, ex. depois de um reinicio): V415_SAUDE_RECIBO + V415_SAUDE_SHA256 (a conferencia A de hoje) e V415_ULTIMO_PID_CONHECIDO (ausente ou outro programa agora).
Exige a autorizacao do operador (autorizacao_bn_v415.py: a fala por bytes + o evento da gerencia) ANTES de qualquer leitura do sistema. Nao sobrescreve o recibo. rc 0 ok; 1 recusa (nada foi parado se a recusa veio antes da parada)."""
import datetime
import hashlib
import json
import os
import re
import sys
import time

sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import autorizacao_bn_v415 as AU  # noqa: E402
import delta_bn_v415 as DBN  # noqa: E402
import util_bn_v415 as U  # noqa: E402

P_REC = os.path.join(DBN.SERVICO_DIR, "RECIBO_PARADA_%s.json" % DBN.UM_VERSION_BN)
RX_CRIADO = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d$")


class Recusa(Exception):
    pass


DRENAGEM_S = 180          # o mesmo prazo do lancador da casa (ferramentas\iniciar_persistente.py, drain_and_stop)


def _drenar(pid, criado):
    """[ACRESCENTADO 25/11/2026, gerencia c1] o protocolo da propria casa antes de parar (drain_and_stop do lancador): fecha a admissao
    (maintenance/quiesce) e espera o servidor ficar ocioso (idle, nenhuma atividade), sob a MESMA identidade do processo lido da porta.
    Admissao reaberta, processo trocado ou prazo vencido: Recusa, nada parado (o servidor fica em manutencao ate' ser religado)."""
    t0 = time.monotonic()
    U.api_bancada(DBN.PORTA, "maintenance/quiesce", post=True)
    while True:
        st = U.api_bancada(DBN.PORTA, "atividades")
        if st.get("quiescing") is not True:
            raise Recusa("a admissao reabriu durante a drenagem (quiescing != true): nada foi parado")
        p2 = U.processo(pid)
        if not p2 or p2.get("criado") != criado:
            raise Recusa("o processo da porta mudou durante a drenagem (PID %s): nada foi parado" % pid)
        if st.get("idle") is True and st.get("active") == []:
            return {"protocolo": "maintenance/quiesce + atividades (o da casa)", "segundos": round(time.monotonic() - t0, 1), "atividades_no_fim": st}
        if time.monotonic() - t0 > DRENAGEM_S:
            raise Recusa("a drenagem passou de %d s sem ficar ociosa (%r): o servidor fica em manutencao e nada foi parado" % (DRENAGEM_S, st))
        time.sleep(1)


def _identidade_um_bancada(proc):
    """o processo e' o um_bancada.py DESTA Bancada (caminho do delta_bn), de um python/pythonw."""
    if not proc:
        return False
    alvo = U.texto_normalizado(DBN.UM_BANCADA)
    return str(proc.get("nome", "")).lower() in ("python.exe", "pythonw.exe") and alvo in U.texto_normalizado(proc.get("linha_de_comando", ""))


def main(argv, env):
    seco = "--seco" in argv
    try:
        aut = AU.ler(env)                                              # ANTES de qualquer leitura do sistema
    except AU.AutorizacaoRecusada as exc:
        raise Recusa("AUTORIZACAO_RECUSADA: %s" % exc)
    modo_pedido = (env.get("V415_PARADA") or "").strip()
    if modo_pedido not in ("parar_pelo_pid", "registrar_pid_parado", "ja_fora_do_ar"):
        raise Recusa("defina V415_PARADA = parar_pelo_pid | registrar_pid_parado | ja_fora_do_ar: o script nao presume qual")
    if os.path.exists(P_REC) and not seco:
        raise Recusa("o recibo ja existe: nao sobrescrevo (%s)" % P_REC)
    boot = U.ultimo_boot()
    extra = {}
    parou_aqui = False
    if modo_pedido == "parar_pelo_pid":
        pid = U.pid_da_porta(DBN.PORTA)
        if not pid:
            raise Recusa("ninguem escuta na porta %d: nada a parar (se o servico ja estava fora, use V415_PARADA=ja_fora_do_ar)" % DBN.PORTA)
        proc = U.processo(pid)
        if not _identidade_um_bancada(proc):
            raise Recusa("quem escuta na porta %d (PID %s) NAO e' o um_bancada.py desta Bancada (%r): nada foi parado" % (DBN.PORTA, pid, proc))
        if not RX_CRIADO.match(str(proc.get("criado", ""))):
            raise Recusa("a hora de criacao do PID %s nao foi lida: %r" % (pid, proc.get("criado")))
        outros = [p_["pid"] for p_ in U.processos_um_bancada() if p_["pid"] != pid and _identidade_um_bancada(p_)]
        if outros:
            raise Recusa("ha outro um_bancada.py desta Bancada vivo alem do PID %s da porta (%s): ambiguo, nada foi parado" % (pid, outros))
        esp_pid, esp_criado = (env.get("V415_PID_ESPERADO") or "").strip(), (env.get("V415_PID_CRIADO") or "").strip()
        if esp_pid and esp_pid != str(pid):
            raise Recusa("o PID da porta (%s) nao e' o esperado (V415_PID_ESPERADO=%s): nada foi parado" % (pid, esp_pid))
        if esp_criado and esp_criado != proc["criado"]:
            raise Recusa("a hora de criacao do PID %s (%s) nao e' a esperada (V415_PID_CRIADO=%s): nada foi parado" % (pid, proc["criado"], esp_criado))
        if seco:
            print("SECO: pararia o PID %s (criado %s; %s) lido da porta %d; nada foi parado nem gravado" % (pid, proc["criado"], proc["linha_de_comando"][:160], DBN.PORTA))
            return 0
        extra["drenagem"] = _drenar(pid, proc["criado"])              # o trabalho em curso termina antes; nenhum novo entra
        r = U.parar_pelo_pid(pid, proc["criado"], "um_bancada.py")
        if r != "PARADO":
            raise Recusa("a parada do PID %s foi recusada na releitura (%s): nada mais foi tentado" % (pid, r))
        parou_aqui = True
        for _ in range(20):                                           # a porta fecha logo depois da saida do processo
            if not U.porta_aberta(DBN.PORTA) and U.processo(pid) is None:
                break
            time.sleep(1)
        pid_rec, criado, linha_parada, nome = pid, proc["criado"], proc["linha_de_comando"], proc["nome"]
        pid_estado = "PID lido da porta (processo criado em %s; linha de comando e hora de criacao conferidas por Win32_Process), PARADO por este script pelo PID (nunca por nome) e relido: ja nao existe" % criado
        modo = "pelo_pid"
        extra["processo_parado"] = {"pid": pid, "criado": criado, "nome": nome, "linha_de_comando": linha_parada, "lido_da_porta": DBN.PORTA, "parada_executada_por": "recibo_parada_v415.py (U.parar_pelo_pid)"}
        evidencia = None
        nota = "a parada foi feita por este script, pelo PID lido da porta (nunca por nome); depois dela a porta fechou e nenhum um_bancada.py segue vivo; ultimo boot da maquina: %s" % boot
    elif modo_pedido == "registrar_pid_parado":
        pid_s, criado = (env.get("V415_PID_PARADO") or "").strip(), (env.get("V415_PID_PARADO_CRIADO") or "").strip()
        if not pid_s.isdigit() or not RX_CRIADO.match(criado):
            raise Recusa("defina V415_PID_PARADO (o PID lido da porta antes da parada) e V415_PID_PARADO_CRIADO (AAAA-MM-DDTHH:MM:SS, lido de Win32_Process antes da parada)")
        if U.processo(int(pid_s)) is not None:
            raise Recusa("o PID %s ainda existe: a parada nao se consumou" % pid_s)
        pid_rec, evidencia, nome, linha_parada = int(pid_s), None, None, None
        pid_estado = "PID lido da porta antes da parada (processo criado em %s), parado pelo PID fora deste script; conferido aqui que ja nao existe" % criado
        modo = "pelo_pid"
        extra["processo_parado"] = {"pid": int(pid_s), "criado": criado, "parada_executada_por": "fora deste script (pelo PID; nunca por nome)"}
        nota = "nenhum um_bancada.py vivo e a porta fechada, conferidos por este script; a parada que precede este recibo foi feita pelo PID %s (nunca por nome); ultimo boot da maquina: %s" % (pid_s, boot)
    else:
        if (env.get("V415_PID_PARADO") or "").strip() or (env.get("V415_PID_PARADO_CRIADO") or "").strip():
            raise Recusa("no modo ja_fora_do_ar nenhum PID foi parado: V415_PID_PARADO e V415_PID_PARADO_CRIADO nao podem estar definidos")
        sa_p, sa_pino = (env.get("V415_SAUDE_RECIBO") or "").strip(), (env.get("V415_SAUDE_SHA256") or "").strip().lower()
        ult = (env.get("V415_ULTIMO_PID_CONHECIDO") or "").strip()
        if not (sa_p and os.path.isfile(sa_p) and re.fullmatch(r"[0-9a-f]{64}", sa_pino) and ult.isdigit()):
            raise Recusa("defina V415_SAUDE_RECIBO (a conferencia A de hoje), V415_SAUDE_SHA256 (o sha256 dela, lido por script) e V415_ULTIMO_PID_CONHECIDO")
        sa_b = open(sa_p, "rb").read()
        if hashlib.sha256(sa_b).hexdigest() != sa_pino:
            raise Recusa("a conferencia A diverge do sha256 que a gerencia passou")
        sa = json.loads(sa_b.decode("utf-8"))
        if not (sa.get("contrato") == "SAUDE_BANCADA" and sa.get("veredito") in ("FORA_DO_AR", "FORA_DO_AR_APOS_REINICIO") and str(sa.get("quando", ""))[:10] == datetime.date.today().isoformat()
                and sa.get("porta_aberta") is False and sa.get("processos_um_bancada") == []):
            raise Recusa("a conferencia A nao e' de hoje ou nao diz servico fora do ar (porta fechada e nenhum um_bancada.py)")
        pu = U.processo(int(ult))
        if pu is not None and "um_bancada" in str(pu.get("linha_de_comando")):
            raise Recusa("o ultimo PID conhecido (%s) ainda e' um um_bancada.py vivo" % ult)
        pid_rec, modo = int(ult), "ja_fora_do_ar"
        evidencia = {"conferencia_A": {"path": os.path.abspath(sa_p), "sha256": sa_pino, "veredito": sa.get("veredito"), "quando": sa.get("quando")},
                     "ultimo_pid_conhecido": ult, "hoje": "AUSENTE" if pu is None else "VIVO|" + str(pu.get("linha_de_comando"))[:160]}
        pid_estado = "nenhum PID foi parado: o servico ja estava fora do ar; %s e' o ultimo PID conhecido (informado pela gerencia) e hoje %s" % (ult, "o processo ja nao existe" if pu is None else "o PID existe, mas e' outro programa")
        nota = "o servico ja estava fora do ar: a conferencia A de hoje (sha256 %s) diz %s; ultimo boot da maquina: %s; NADA foi parado por esta cadeia" % (sa_pino[:16], sa.get("veredito"), boot)
    # as duas conferencias finais, no momento do recibo
    if U.porta_aberta(DBN.PORTA):
        raise Recusa("a porta %d continua aberta: o recibo da parada nao e' gravado%s" % (DBN.PORTA, " (o script JA parou o PID: conferir a porta e o processo)" if parou_aqui else ""))
    vivos = U.processos_um_bancada()
    vivos = [p_ for p_ in vivos if _identidade_um_bancada(p_)]
    if vivos:
        raise Recusa("ha %d um_bancada.py vivo(s) desta Bancada: %s" % (len(vivos), [p_["pid"] for p_ in vivos]))
    agora = datetime.datetime.now().astimezone().isoformat()
    cmd_religar = '"%s" -I -B -X utf8 "%s"   (o lancador da casa; pelo recibo_religamento_v415.py; sobe sempre com a placa, ordem de 21/11)' % (DBN.PYTHON, DBN.INICIAR_PERSISTENTE)
    rec = {"passo": "10-bis-a", "servico": "um_bancada.py", "pid": pid_rec, "pid_estado": pid_estado, "processos_um_bancada_vivos": 0, "linha_de_comando": cmd_religar,
           "porta": DBN.PORTA, "porta_fechada": True, "hora_recibo": agora, "hora": agora, "nota": nota, "religar": cmd_religar,
           "autor": "claude-c1 (gerencia)", "autorizacao_do_operador": aut["fala"]["texto"], "modo": modo, "autorizacao_conferida": aut,
           "evidencia_fora_do_ar": evidencia, "ultimo_boot": boot}
    rec.update(extra)
    os.makedirs(DBN.SERVICO_DIR, exist_ok=True)
    U.gravar_json_novo(P_REC, rec)
    print("ok", P_REC, "modo", modo, "pid", pid_rec)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:], os.environ))
    except Recusa as exc:
        print("PARADA_RECUSADA:", exc)
        sys.exit(1)
