# -*- coding: utf-8 -*-
# [AUTORAL v415, 25/11/2026, ajudante do pos-selo da gerencia c1] os testes HERMETICOS dos scripts do pos-selo do B(n) da v415 (molde de objetivo: v413/bancada/ensaio_hermetico, mas escrito para o caminho comum e SEM processo lancado nem parado:
# o sistema e' substituido por funcoes de mentira no processo do teste). Um MUNDO FALSO numa pasta nova (C:\t\vb26): Bancada, Nos, quadro com cadeia de hash e um iald.py de mentira, falas de mentira (rotuladas), copias dos scripts com o delta_bn reapontado.
"""ensaio_hermetico_bn_v415.py <pasta de ensaio NOVA (inexistente)> [--sem-gerador]
Nada real e' gravado, parado, lancado ou sondado: a Bancada real nao e' tocada (nenhum GET, nenhuma porta); o quadro real nao e' tocado. O unico acesso ao real e' LEITURA: o esboco R3.6 pinado, a funcao da G1 (custodia_g1.fatos.recibos_bn_resolvidos, importada para ler),
os arquivos da v413 selada (o teste do gerador do recibo do kernel usa a v413 como se fosse a rodada, e compara o resultado com o KERNEL_RECIBO_v413.json REAL) e a recusa do gerador diante da pasta de rodada inexistente.
[26/11/2026] Mais leituras do real, todas SO' LEITURA: o esboco R3.7 (bancada_vinculo_12out\\R3_7), a rodada C:\\t\\k415\\rodada (o que o gerador le e' COPIADO para o sandbox), o Nos (ler_nos do R3.7),
a declaracao RESIDUO_FORA_DO_MANIFESTO_v415.json e o recibo pre-selo pinado; a suite do gerador foi reescrita (a de 25/11 supunha a rodada inexistente e o Nos na v413) e a suite_r3_7 confere o contrato
KERNEL_RECIBO_R3_7 em processo (positivo, negativos e controle negativo por mutacao do R3.7 copiado no sandbox).
Parte 2 (CONTROLE NEGATIVO): cada mutacao de um guarda (uma troca de texto, casada UMA vez) tem de FAZER FALHAR o teste que a cobre; senao o teste nao prova nada. Grava RESULTADO_ENSAIO_HERMETICO_BN_v415.json ao lado e apaga o mundo ao fim."""
import ast
import datetime
import hashlib
import importlib
import importlib.util
import json
import os
import re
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
REAL_BN = os.path.dirname(AQUI)
REAL_V415 = os.path.dirname(REAL_BN)
REAL_CEN = os.path.dirname(os.path.dirname(os.path.dirname(REAL_V415)))
PY = r"C:\Python314\python.exe"
SCRIPTS = ["delta_bn_v415.py", "util_bn_v415.py", "autorizacao_bn_v415.py", "recibo_parada_v415.py", "recibo_religamento_v415.py", "evento_c1_b3_v415.py", "evento_decisao_operador_v415.py", "fechar_bn_v415.py", "aviso_f06_v415.py",
           "b3_recibo_v415.py", "gravar_pino_bateria_v415.py", "saude_bancada.py"]
MODS = ["delta_bn_v415", "util_bn_v415", "autorizacao_bn_v415", "recibo_parada_v415", "recibo_religamento_v415", "evento_c1_b3_v415", "evento_decisao_operador_v415", "fechar_bn_v415", "aviso_f06_v415", "b3_recibo_v415"]
sha = lambda b: hashlib.sha256(b).hexdigest()
shaf = lambda p: sha(open(p, "rb").read())
FALA_TXT = "[TEXTO DE ENSAIO, NAO E' FALA DO OPERADOR] Pode parar a bancada pelo PID, aplicar o B22 da v415 e religar a bancada com a placa de video."
TRECHO = "Pode parar a bancada pelo PID, aplicar o B22 da v415 e religar a bancada com a placa de video."
HIST = []
_REAL_RUN = subprocess.run


def reg(suite, nome, ok, obs=None):
    HIST.append({"suite": suite, "teste": nome, "ok": bool(ok), "obs": None if ok else str(obs)[:300]})
    return bool(ok)


def hash_evento(e):
    return hashlib.sha256(json.dumps({k: v for k, v in e.items() if k != "hash"}, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def w(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(b if isinstance(b, bytes) else b.encode("utf-8"))
    return p


def jw(p, o):
    return w(p, (json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


FAKE_IALD = r'''# iald.py de mentira (ensaio): so' "anotar", acrescenta ao quadro de mentira com a cadeia de hash; imprime {"ok": true, "evento": N, "hash": H16}
import datetime, hashlib, json, os, sys
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "eventos.jsonl")
a = sys.argv[2:]
d = {a[i][2:]: a[i + 1] for i in range(0, len(a) - 1, 2) if a[i].startswith("--")}
linhas = [l for l in open(Q, encoding="utf-8").read().splitlines() if l.strip()]
ult = json.loads(linhas[-1]) if linhas else {"seq": 0, "hash": "0" * 64}
e = {"seq": ult["seq"] + 1, "quando": datetime.datetime.now().astimezone().isoformat(), "quem": d["quem"], "tipo": d["tipo"], "unidade": d.get("unidade"), "dados": json.loads(d["dados"]), "anterior": ult["hash"]}
e["hash"] = hashlib.sha256(json.dumps({k: v for k, v in e.items() if k != "hash"}, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
open(Q, "a", encoding="utf-8").write(json.dumps(e, ensure_ascii=False) + "\n")
print(json.dumps({"ok": True, "evento": e["seq"], "hash": e["hash"][:16]}))
'''
LANCADOR_FALSO = 'def f(k):\n    return {k: v for k, v in {}.items() if k.upper() != "CUDA_VISIBLE_DEVICES"}\nenv = {k:v for k,v in {}.items() if not k.upper().startswith("PYTHON") and k.upper() != "CUDA_VISIBLE_DEVICES"}\n'


def montar_mundo(R, bn_origem):
    """cria o mundo falso em R e devolve o dicionario de caminhos; as copias dos scripts saem de bn_origem."""
    C = os.path.join(R, "C")
    CEN = os.path.join(R, "CEN")
    BN = os.path.join(CEN, "work", "cadeia_de_selo", "v415", "bancada")
    V = os.path.dirname(BN)
    BU = os.path.join(C, "IALD", "Bancada_Um")
    NOS = os.path.join(C, "IALD", "Artigo", "Haja_Luz", "A Ponte e o Um", "N\u00f3s")
    PQ = os.path.join(C, "IALD", "PROGRAMA_IALD")
    for n in SCRIPTS:
        src = open(os.path.join(bn_origem, n), "rb").read().decode("utf-8")
        if n == "delta_bn_v415.py":
            assert src.count('C = "C:" + os.sep') == 1
            src = src.replace('C = "C:" + os.sep', 'C = r"%s" + os.sep' % C)
            src += '\nPYTHON = r"C:\\Python314\\python.exe"\nPYTHONW = r"C:\\Python314\\pythonw.exe"\nPORTA = 18799\n'
        w(os.path.join(BN, n), src)
    um, selo = os.path.join(NOS, "um.py"), os.path.join(NOS, "um_absoluto_selo.json")
    w(um, "# um.py de mentira v415\n")
    jw(selo, {"um_version": "v415", "sha256": {"um.py": shaf(um)}})
    w(os.path.join(BU, "um_bancada.py"), "# servidor de mentira\n")
    w(os.path.join(BU, "ferramentas", "iniciar_persistente.py"), LANCADOR_FALSO)
    w(os.path.join(BU, "estado", "servidor.log"), "")
    w(os.path.join(BU, "estado", "servidor_erros.log"), "")
    man = {"deployment_id": "B21-v413-GPU3", "canonical": {"version": "v413", "script": {"sha256": "a" * 64}, "seal": {"sha256": "b" * 64}}}
    jw(os.path.join(BU, "canonical_contracts.json"), man)
    w(os.path.join(PQ, "iald.py"), FAKE_IALD)
    w(os.path.join(PQ, "eventos.jsonl"), "")
    fala = w(os.path.join(CEN, "work", "cunhagens_13out", "OPERADOR_25nov_ENSAIO_bancada_verbatim.txt"), FALA_TXT)
    w(os.path.join(CEN, "work", "bancada_gpu_selector_v413_20261121", "ORIGINAL.txt"), "[ENSAIO] incorpore essa melhoria: rodar constantemente com a placa de video.")
    return {"C": C, "CEN": CEN, "BN": BN, "V": V, "BU": BU, "NOS": NOS, "PQ": PQ, "fala": fala, "um": um, "selo": selo}


def purgar():
    for m in list(sys.modules):
        if m in MODS or m.startswith("custodia_g1"):
            del sys.modules[m]


class Mundo:
    def __init__(self, R, bn_origem):
        self.P = montar_mundo(R, bn_origem)
        purgar()
        sys.path.insert(0, self.P["BN"])
        self.m = {n: importlib.import_module(n) for n in MODS}
        self.D, self.U, self.AU = self.m["delta_bn_v415"], self.m["util_bn_v415"], self.m["autorizacao_bn_v415"]

    def fechar(self):
        sys.path.remove(self.P["BN"])
        purgar()

    def anota(self, quem, tipo, dados):
        r = _REAL_RUN([PY, "-B", "-X", "utf8", os.path.join(self.P["PQ"], "iald.py"), "anotar", "--quem", quem, "--tipo", tipo, "--unidade", "F0.6", "--dados", json.dumps(dados, ensure_ascii=False)], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
        assert r.returncode == 0, r.stderr
        return json.loads(r.stdout.strip().splitlines()[-1])

    def autorizar(self, **troca):
        """emite o evento da decisao do operador pelo script real (com o iald de mentira) e devolve o ambiente V415_*; `troca` altera o evento por um anotado a mao (casos negativos)."""
        P = self.P
        fala_b = open(P["fala"], "rb").read()
        dados = {"versao": "v415", "aviso": "ensaio", "fala": P["fala"], "fala_sha16": sha(fala_b)[:16], "decisao_do_operador": TRECHO, "atos": list(self.D.ATOS_AUTORIZADOS), "unidade": "F0.6"}
        dados.update(troca.get("dados", {}))
        ret = self.anota(troca.get("quem", "claude-c1"), troca.get("tipo", self.D.TIPO_DECISAO), dados)
        return {"V415_AUTORIZACAO_ARQ": P["fala"], "V415_AUTORIZACAO_SHA256": sha(fala_b), "V415_EVENTO_DECISAO": str(ret["evento"]), "V415_EVENTO_DECISAO_HASH": ret["hash"]}


def sem_aut(f, env=None, *a, **k):
    try:
        f(*a, **k)
        return None
    except Exception as e:   # noqa: BLE001
        return e


def rc_de(f, *a):
    """o valor devolvido por f(*a), ou a excecao que ela levantou (um teste NUNCA derruba o ensaio: excecao e' resultado)."""
    try:
        return f(*a)
    except Exception as e:   # noqa: BLE001
        return e


def suite_autorizacao(M, S="autorizacao"):
    AU, D = M.AU, M.D
    ok = []
    env = M.autorizar()
    ok.append(reg(S, "ambiente vazio -> recusa", isinstance(sem_aut(AU.ler, {}, {}), AU.AutorizacaoRecusada), "nao recusou"))
    ok.append(reg(S, "fala FORA de cunhagens_13out -> recusa", isinstance(sem_aut(AU.ler, 0, dict(env, V415_AUTORIZACAO_ARQ=M.P["um"])), AU.AutorizacaoRecusada), "aceitou"))
    ok.append(reg(S, "sha256 pinado errado -> recusa", isinstance(sem_aut(AU.ler, 0, dict(env, V415_AUTORIZACAO_SHA256="0" * 64)), AU.AutorizacaoRecusada), "aceitou"))
    ok.append(reg(S, "evento inexistente -> recusa", isinstance(sem_aut(AU.ler, 0, dict(env, V415_EVENTO_DECISAO="9999")), AU.AutorizacaoRecusada), "aceitou"))
    ok.append(reg(S, "hash do evento errado -> recusa", isinstance(sem_aut(AU.ler, 0, dict(env, V415_EVENTO_DECISAO_HASH="0" * 16)), AU.AutorizacaoRecusada), "aceitou"))
    for nome, troca in (("atos fora do conjunto dos tres", {"dados": {"atos": ["parar_pelo_pid"]}}), ("tipo errado", {"tipo": "OUTRO_TIPO"}), ("autor errado", {"quem": "codex"}),
                        ("decisao que nao e' trecho literal da fala", {"dados": {"decisao_do_operador": "autorizo tudo, sem limite algum"}}), ("sha16 da fala errado", {"dados": {"fala_sha16": "0" * 16}})):
        e2 = M.autorizar(**troca)
        ok.append(reg(S, "evento com " + nome + " -> recusa", isinstance(sem_aut(AU.ler, 0, e2), AU.AutorizacaoRecusada), "aceitou"))
    ok.append(reg(S, "texto em V415_AUTORIZACAO_OPERADOR diferente dos bytes -> recusa", isinstance(sem_aut(AU.ler, 0, dict(env, V415_AUTORIZACAO_OPERADOR="outro texto qualquer sobre a bancada, longo o bastante")), AU.AutorizacaoRecusada), "aceitou"))
    try:
        b = AU.ler(env)
        ok.append(reg(S, "tudo certo -> bloco conferido (fala, sha256, evento)", b["fala"]["sha256"] == env["V415_AUTORIZACAO_SHA256"] and b["evento_decisao"]["seq"] == int(env["V415_EVENTO_DECISAO"]), b))
        AU.reconferir(b)
        ok.append(reg(S, "reconferir o bloco gravado -> ok", True))
        w(M.P["fala"], FALA_TXT + " (adulterada)")
        ok.append(reg(S, "reconferir depois de a fala mudar -> recusa", isinstance(sem_aut(AU.reconferir, 0, b), AU.AutorizacaoRecusada), "aceitou"))
        w(M.P["fala"], FALA_TXT)
    except Exception as e:   # noqa: BLE001
        ok.append(reg(S, "tudo certo -> bloco conferido", False, repr(e)))
    return all(ok)


def fake_sistema(M, pid=4242, criado="2026-11-22T06:44:01", escuta=True, linha=None, outros=(), stop="PARADO", fica_porta=False, drenagem="ok"):
    """substitui, no util do mundo, o que leria o sistema; devolve o registro das chamadas. drenagem: ok | reabre | troca | nunca_ociosa."""
    U, D = M.U, M.D
    estado = {"vivo": True, "porta": escuta, "chamadas": [], "urls": [], "api": []}

    def api(porta, rota, post=False, timeout=10):
        estado["api"].append((rota, bool(post), estado["vivo"]))
        if rota == "maintenance/quiesce":
            return {"idle": False, "active": ["x"], "quiescing": True}
        if drenagem == "reabre":
            return {"idle": True, "active": [], "quiescing": False}
        if drenagem == "troca":
            proc["criado"] = "2026-11-25T23:59:59"
        if drenagem == "nunca_ociosa":
            return {"idle": False, "active": ["calculo"], "quiescing": True}
        return {"idle": True, "active": [], "quiescing": True}
    U.api_bancada = api
    linha = linha or '"C:\\Python314\\pythonw.exe" -X utf8 "%s"' % D.UM_BANCADA
    proc = {"pid": pid, "nome": "pythonw.exe", "criado": criado, "linha_de_comando": linha}
    U.pid_da_porta = lambda porta: (pid if estado["porta"] else None)
    U.processo = lambda p: (dict(proc) if (estado["vivo"] and int(p) == pid) else None)
    U.processos_um_bancada = lambda: ([dict(proc)] if estado["vivo"] else []) + [dict(proc, pid=x) for x in outros]
    U.porta_aberta = lambda porta, timeout=1.5: bool(estado["porta"])
    U.ultimo_boot = lambda: "2026-11-25T08:00:00"

    def parar(p, c, marca="um_bancada.py"):
        estado["chamadas"].append((p, c, marca))
        if stop == "PARADO":
            estado["vivo"] = False
            estado["porta"] = fica_porta
        return stop
    U.parar_pelo_pid = parar
    return estado


def suite_parada(M, S="parada"):
    RP, U, D = M.m["recibo_parada_v415"], M.U, M.D
    ok = []
    env = dict(M.autorizar(), V415_PARADA="parar_pelo_pid")
    prec = os.path.join(D.SERVICO_DIR, "RECIBO_PARADA_v415.json")
    rodar = lambda e, argv=(): sem_aut(RP.main, 0, list(argv), e)
    # 1. sem autorizacao: recusa ANTES de qualquer leitura do sistema
    st = fake_sistema(M)
    lido = []
    U.pid_da_porta = lambda p: lido.append(p) or 4242
    e = rodar({"V415_PARADA": "parar_pelo_pid"})
    ok.append(reg(S, "sem autorizacao -> Recusa e o sistema nem foi lido", isinstance(e, RP.Recusa) and not lido and not st["chamadas"], (e, lido)))
    # 2. --seco: confere e nao para nem grava
    st = fake_sistema(M)
    e = rodar(env, ["--seco"])
    ok.append(reg(S, "--seco: rc 0, nada parado, nada gravado", e is None and not st["chamadas"] and not os.path.exists(prec), (e, st["chamadas"])))
    ok.append(reg(S, "--seco: nenhuma chamada a' API (nem a drenagem)", not st["api"], st["api"]))
    # 2b. a drenagem (o protocolo da casa) antes da parada
    for modo_d, nome_d in (("reabre", "a admissao reabre durante a drenagem"), ("troca", "o processo da porta muda durante a drenagem")):
        st = fake_sistema(M, drenagem=modo_d)
        e = rodar(env)
        ok.append(reg(S, nome_d + " -> Recusa, nada parado, nenhum recibo", isinstance(e, RP.Recusa) and not st["chamadas"] and not os.path.exists(prec), (e, st["chamadas"])))
    _prazo = RP.DRENAGEM_S
    RP.DRENAGEM_S = 0
    try:
        st = fake_sistema(M, drenagem="nunca_ociosa")
        e = rodar(env)
        ok.append(reg(S, "a drenagem vence o prazo sem ficar ociosa -> Recusa, nada parado, nenhum recibo",
                      isinstance(e, RP.Recusa) and not st["chamadas"] and not os.path.exists(prec), (e, st["chamadas"])))
    finally:
        RP.DRENAGEM_S = _prazo
    # 3. outro programa na porta
    st = fake_sistema(M, linha='"C:\\Python314\\python.exe" "C:\\outro\\servidor.py"')
    e = rodar(env)
    ok.append(reg(S, "quem escuta na porta NAO e' o um_bancada.py desta Bancada -> Recusa, nada parado", isinstance(e, RP.Recusa) and not st["chamadas"], e))
    st = fake_sistema(M, outros=(777,))
    e = rodar(env)
    ok.append(reg(S, "dois um_bancada.py vivos -> Recusa (ambiguo), nada parado", isinstance(e, RP.Recusa) and not st["chamadas"], e))
    st = fake_sistema(M)
    e = rodar(dict(env, V415_PID_ESPERADO="1111"))
    ok.append(reg(S, "PID da porta != V415_PID_ESPERADO -> Recusa, nada parado", isinstance(e, RP.Recusa) and not st["chamadas"], e))
    st = fake_sistema(M)
    e = rodar(dict(env, V415_PID_CRIADO="2020-01-01T00:00:00"))
    ok.append(reg(S, "hora de criacao != V415_PID_CRIADO -> Recusa, nada parado", isinstance(e, RP.Recusa) and not st["chamadas"], e))
    st = fake_sistema(M, escuta=False)
    e = rodar(env)
    ok.append(reg(S, "ninguem na porta -> Recusa (use ja_fora_do_ar)", isinstance(e, RP.Recusa) and not st["chamadas"], e))
    st = fake_sistema(M, stop="RECUSADO:criacao")
    e = rodar(env)
    ok.append(reg(S, "releitura na hora de parar recusa -> Recusa, nenhum recibo", isinstance(e, RP.Recusa) and not os.path.exists(prec), e))
    st = fake_sistema(M, fica_porta=True)
    e = rodar(env)
    ok.append(reg(S, "a porta segue aberta depois da parada -> Recusa, nenhum recibo", isinstance(e, RP.Recusa) and not os.path.exists(prec), e))
    # 4. o caminho feliz: parar pelo PID lido da porta
    st = fake_sistema(M)
    e = rodar(env)
    rec = json.load(open(prec, encoding="utf-8")) if os.path.exists(prec) else {}
    ok.append(reg(S, "parar_pelo_pid: parou UMA vez, SO' o PID lido da porta, com a hora de criacao lida; recibo com modo, pid, porta fechada, autorizacao",
                  e is None and st["chamadas"] == [(4242, "2026-11-22T06:44:01", "um_bancada.py")] and rec.get("modo") == "pelo_pid" and rec.get("pid") == 4242 and rec.get("porta_fechada") is True and rec.get("processo_parado", {}).get("criado") == "2026-11-22T06:44:01"
                  and rec.get("autorizacao_conferida", {}).get("evento_decisao", {}).get("seq") == int(env["V415_EVENTO_DECISAO"]), (e, st["chamadas"], list(rec))))
    ok.append(reg(S, "parar_pelo_pid: a drenagem veio antes da parada (quiesce por POST com o processo vivo) e esta' no recibo",
                  bool(st["api"]) and st["api"][0] == ("maintenance/quiesce", True, True) and all(a[2] for a in st["api"]) and "drenagem" in rec, (st["api"], list(rec))))
    ok.append(reg(S, "o recibo se reconfere (autorizacao por sha256 e evento no livro)", sem_aut(M.AU.reconferir, 0, rec.get("autorizacao_conferida")) is None, rec.get("autorizacao_conferida")))
    st = fake_sistema(M)
    e = rodar(env)
    ok.append(reg(S, "recibo ja existe -> Recusa (nao sobrescreve, nao para de novo)", isinstance(e, RP.Recusa) and not st["chamadas"], e))
    os.remove(prec)
    # 5. registrar_pid_parado
    st = fake_sistema(M, escuta=False)
    e = rodar(dict(env, V415_PARADA="registrar_pid_parado", V415_PID_PARADO="4242", V415_PID_PARADO_CRIADO="2026-11-22T06:44:01"))
    ok.append(reg(S, "registrar_pid_parado com o PID ainda vivo -> Recusa", isinstance(e, RP.Recusa) and not os.path.exists(prec), e))
    st = fake_sistema(M, escuta=False)
    st["vivo"] = False
    e = rodar(dict(env, V415_PARADA="registrar_pid_parado", V415_PID_PARADO="4242", V415_PID_PARADO_CRIADO="2026-11-22T06:44:01"))
    ok.append(reg(S, "registrar_pid_parado com o PID ausente e a porta fechada -> recibo (modo pelo_pid)", e is None and json.load(open(prec, encoding="utf-8"))["modo"] == "pelo_pid", e))
    os.remove(prec)
    # 6. ja_fora_do_ar (a conferencia A de hoje)
    sa = {"contrato": "SAUDE_BANCADA", "veredito": "FORA_DO_AR", "quando": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "porta_aberta": False, "processos_um_bancada": []}
    sap = jw(os.path.join(D.SAUDE_DIR, "SAUDE_BANCADA_ensaio.json"), sa)
    st = fake_sistema(M, escuta=False)
    st["vivo"] = False
    e = rodar(dict(env, V415_PARADA="ja_fora_do_ar", V415_SAUDE_RECIBO=sap, V415_SAUDE_SHA256=shaf(sap), V415_ULTIMO_PID_CONHECIDO="52908"))
    ok.append(reg(S, "ja_fora_do_ar com a conferencia A de hoje -> recibo, nada parado", e is None and json.load(open(prec, encoding="utf-8"))["modo"] == "ja_fora_do_ar" and not st["chamadas"], e))
    os.remove(prec)
    sa["veredito"] = "NO_AR_EM_DIA"
    jw(sap, sa)
    e = rodar(dict(env, V415_PARADA="ja_fora_do_ar", V415_SAUDE_RECIBO=sap, V415_SAUDE_SHA256=shaf(sap), V415_ULTIMO_PID_CONHECIDO="52908"))
    ok.append(reg(S, "ja_fora_do_ar com a conferencia A dizendo NO_AR -> Recusa", isinstance(e, RP.Recusa), e))
    e = rodar(dict(env, V415_PARADA=""))
    ok.append(reg(S, "V415_PARADA ausente -> Recusa (nao presume o modo)", isinstance(e, RP.Recusa), e))
    return all(ok)


def man_aplicado(M, dep="B22-v415-20261125-R1"):
    """o manifesto de producao 'depois do APLICAR' e o recibo do APLICAR coerente; devolve (recibo_path, manifesto_sha)."""
    D, U = M.D, M.U
    man = {"deployment_id": dep, "canonical": {"version": "v415", "script": {"sha256": shaf(M.P["um"])}, "seal": {"sha256": shaf(M.P["selo"])}}}
    jw(D._BANCADA_CONTRATOS, man)
    msha = shaf(D._BANCADA_CONTRATOS)
    ev = M.anota("claude-c1", "SINCRONIZACAO_BANCADA", {"versao": "v415", "acao": "sincronizacao", "bancada": D.PRODUCAO, "um_py": shaf(M.P["um"]), "selo": shaf(M.P["selo"]), "unidade": "F0.6"})
    L = U.livro_conferido(D.QUADRO)
    eh = L["eventos"][ev["evento"]]["hash"]
    rec = {"modo": "aplicar", "fase": "pos_selo", "versao_alvo": "v415", "veredito": D.VEREDITO_APLICAR, "bateria_resultado": {"veredito": "BATERIA_PASSA"}, "manifesto_anterior": {"version": "v413", "deployment_id": "B21-v413-GPU3", "sha256": "c" * 64},
           "manifesto_novo": {"deployment_id": dep, "sha256": msha}, "aplicacao": {"pos_conferencia": {"ok": True, "canonical_version": "v415", "deployment_id": dep, "canonical_manifest_sha256": msha}},
           "evento_c1": {"evento": ev["evento"], "verificado": True, "hash": eh}, "salto": None, "recibo_pre_selo": {"sha256": "d" * 64}, "fim_utc": "2026-11-25T23:00:00+00:00"}
    return jw(os.path.join(D.V415, "bancada_B3", "RECIBO_SINCRONIZACAO_v415_20261125_230000.json"), rec), msha, rec


def suite_religamento(M, S="religamento"):
    RR, U, D = M.m["recibo_religamento_v415"], M.U, M.D
    ok = []
    env = M.autorizar()
    prec = os.path.join(D.SERVICO_DIR, "RECIBO_RELIGAMENTO_v415.json")
    lancou = []
    real_run = subprocess.run
    um_sha, selo_sha = shaf(M.P["um"]), shaf(M.P["selo"])

    def sistema(porta_aberta=False, servido=None, rc=0, vivo_antes=False):
        estado = {"lancado": False, "urls": []}

        def run(cmd, **kw):
            lancou.append((cmd, kw.get("env") or {}))
            estado["lancado"] = True
            return subprocess.CompletedProcess(cmd, rc, stdout="ok", stderr="")
        subprocess.run = run
        U.porta_aberta = lambda p, timeout=1.5: porta_aberta
        U.processos_um_bancada = lambda: ([{"pid": 5150, "nome": "pythonw.exe", "criado": "2026-11-25T23:10:00", "linha_de_comando": '"C:\\Python314\\pythonw.exe" -X utf8 "%s"' % D.UM_BANCADA}] if vivo_antes else [])
        U.pid_da_porta = lambda p: (5150 if estado["lancado"] else None)
        U.processo = lambda p: ({"pid": 5150, "nome": "pythonw.exe", "criado": "2026-11-25T23:10:00", "linha_de_comando": '"C:\\Python314\\pythonw.exe" -X utf8 "%s"' % D.UM_BANCADA} if int(p) == 5150 else None)

        def gj(url, timeout=10):
            estado["urls"].append(url)
            return servido
        U.get_json = gj
        return estado
    try:
        # sem autorizacao -> rc 20, nada lancado
        st = sistema()
        r = rc_de(RR.main, [], {})
        ok.append(reg(S, "sem autorizacao -> rc 20 e NADA lancado", r == 20 and not lancou and not st["lancado"], (r, lancou)))
        # sem recibo do APLICAR -> Recusa antes de lancar
        r = sem_aut(RR.main, 0, [], env)
        ok.append(reg(S, "sem recibo do APLICAR -> Recusa e nada lancado", isinstance(r, RR.Recusa) and not lancou, r))
        rb, msha, _ = man_aplicado(M)
        ident = {"ok": True, "canonical_version": "v415", "deployment_id": "B22-v415-20261125-R1", "canonical_manifest_sha256": msha, "um_py_sha256": um_sha, "seal_sha256": selo_sha}
        st = sistema(porta_aberta=True, servido=ident)
        r = sem_aut(RR.main, 0, [], env)
        ok.append(reg(S, "porta ja aberta -> Recusa (nao sobe segundo servico), nada lancado", isinstance(r, RR.Recusa) and not lancou, r))
        st = sistema(vivo_antes=True, servido=ident)
        r = sem_aut(RR.main, 0, [], env)
        ok.append(reg(S, "um_bancada.py ja vivo -> Recusa, nada lancado", isinstance(r, RR.Recusa) and not lancou, r))
        st = sistema(servido=ident)
        r = rc_de(RR.main, ["--seco"], env)
        ok.append(reg(S, "--seco: rc 0, nada lancado, nada gravado", r == 0 and not lancou and not os.path.exists(prec), (r, lancou)))
        # identidade servida errada -> RECUSA gravada, nenhum recibo
        st = sistema(servido=dict(ident, deployment_id="B21-v413-GPU3"))
        r = sem_aut(RR.main, 0, [], env)
        recusas = [x for x in os.listdir(D.SERVICO_DIR) if x.startswith("RECUSA_RELIGAMENTO_v415_")] if os.path.isdir(D.SERVICO_DIR) else []
        ok.append(reg(S, "identidade servida diferente do APLICAR -> RECUSA gravada (nao e' recibo) e nenhum recibo", isinstance(r, RR.Recusa) and len(recusas) == 1 and not os.path.exists(prec), (r, recusas)))
        for x in recusas:
            os.remove(os.path.join(D.SERVICO_DIR, x))
        st = sistema(servido=ident, rc=1)
        r = sem_aut(RR.main, 0, [], env)
        ok.append(reg(S, "o lancador da casa saiu com rc 1 -> Recusa, nenhum recibo", isinstance(r, RR.Recusa) and not os.path.exists(prec), r))
        for x in [x for x in os.listdir(D.SERVICO_DIR) if x.startswith("RECUSA_")]:
            os.remove(os.path.join(D.SERVICO_DIR, x))
        # o caminho feliz
        lancou.clear()
        st = sistema(servido=ident)
        r = sem_aut(RR.main, 0, [], env)
        rec = json.load(open(prec, encoding="utf-8")) if os.path.exists(prec) else {}
        cmd, amb = (lancou[0] if lancou else (None, {}))
        ok.append(reg(S, "caminho feliz: o lancador DA CASA foi chamado (so' ele), sem CUDA_VISIBLE_DEVICES nem PYTHON* no ambiente; so' /api/contratos foi lido",
                      r is None and cmd and cmd[-1] == D.INICIAR_PERSISTENTE and "CUDA_VISIBLE_DEVICES" not in amb and not [k for k in amb if k.upper().startswith("PYTHON")] and st["urls"] and all(u.endswith("/api/contratos") for u in st["urls"]), (r, cmd, st["urls"])))
        ok.append(reg(S, "o recibo traz versao servida, deployment, manifesto, recibo do 10-bis por sha, pid, modo da placa e a ordem de 21/11 pinada",
                      rec.get("versao_servida") == "v415" and rec.get("identidade", {}).get("deployment_id") == "B22-v415-20261125-R1" and rec.get("manifesto_sha256") == msha and rec.get("recibo_do_10_bis", {}).get("sha256") == shaf(rb) and rec.get("pid") == 5150
                      and rec.get("modo_da_placa") == "placa" and len(rec.get("fala_do_modo_da_placa", {}).get("sha256", "")) == 64, list(rec)))
        r = sem_aut(RR.main, 0, [], env)
        ok.append(reg(S, "recibo ja existe -> Recusa", isinstance(r, RR.Recusa), r))
    finally:
        subprocess.run = real_run
    return all(ok)


def suite_b3_recibo(M, S="b3_recibo"):
    B3, D = M.m["b3_recibo_v415"], M.D
    ok = []
    pre = jw(os.path.join(M.P["V"], "pre_selo_recibo_ensaio.json"), {"manifesto_anterior": {"sha256": "c" * 64, "deployment_id": "B21-v413-GPU3", "version": "v413"}})
    FRASE = "RESIDUO FORA DO MANIFESTO (R3.7): _check_damming.lean"   # [26/11] o pino do residuo e o do esboco R3.7 (b3_recibo item 8)
    jw(D.PINOS_BN_ARQ, {"recibo_pre_selo": {"path": pre, "sha256": shaf(pre), "bancada_pina": {"deployment_id": "B21-v413-GPU3"}}, "esboco_R3_7": {"path": "x", "sha256": "7" * 64},
                        "residuo_fora_do_manifesto": {"path": "y", "sha256": "8" * 64, "caminhos": ["_check_damming.lean"], "frase": FRASE}})
    T17 = {"id": "T17_LEAN_KERNEL", "resultado": "PASSA", "detalhe": "recibo do kernel (KERNEL_RECIBO_R3_7): ...; " + FRASE + " (declarado em ...)", "kernel_recibo": {"contrato": "KERNEL_RECIBO_R3_7"}}

    def recibo(modo, **troca):
        r = {"modo": modo, "fase": "pos_selo", "versao_alvo": "v415", "veredito": D.VEREDITO_ENSAIO_POS_SELO if modo == "ensaio" else D.VEREDITO_APLICAR, "bateria_resultado": {"veredito": "BATERIA_PASSA", "testes": [T17]},
             "script_sha256": "7" * 64,
             "manifesto_anterior": {"version": "v413", "deployment_id": "B21-v413-GPU3", "sha256": "c" * 64}, "manifesto_novo": {"deployment_id": "B22-v415-20261125-R1", "sha256": "e" * 64}, "recibo_pre_selo": {"sha256": shaf(pre)},
             "bateria": {"pinos_da_versao": {"versao": "v415", "declarados": True, "conferidos_contra_o_nos_lido": True}}, "salto": None}
        if modo == "aplicar":
            r["aplicacao"] = {"pos_conferencia": {"ok": True, "canonical_version": "v415", "canonical_manifest_sha256": "e" * 64}}
        r.update(troca)
        p = jw(os.path.join(M.P["V"], "r_%s.json" % hashlib.md5(json.dumps(r, sort_keys=True).encode()).hexdigest()[:8]), r)
        out = w(p + ".stdout", json.dumps({"veredito": r["veredito"], "recusa": None, "recibo": p, "recibo_sha256": shaf(p)}) + "\n")
        return B3.main(["x", out, modo])
    ok.append(reg(S, "ensaio coerente -> rc 0", recibo("ensaio") == 0, None))
    ok.append(reg(S, "aplicar coerente -> rc 0", recibo("aplicar") == 0, None))
    ok.append(reg(S, "veredito de SALTO -> rc 1", recibo("ensaio", veredito="REPINADA_B22__SALTO_v413_v415__ENSAIO__NADA_GRAVADO_NA_BANCADA") == 1, None))
    ok.append(reg(S, "recibo que declara salto/cadeia -> rc 1", recibo("ensaio", salto={"contrato": "SALTO_R3_4", "declarado": True}) == 1, None))
    ok.append(reg(S, "bateria que falha -> rc 1", recibo("ensaio", bateria_resultado={"veredito": "BATERIA_FALHA"}) == 1, None))
    ok.append(reg(S, "anterior != o B21 que o pre-selo viu -> rc 1", recibo("ensaio", manifesto_anterior={"version": "v413", "deployment_id": "B21-v413-OUTRO", "sha256": "c" * 64}) == 1, None))
    ok.append(reg(S, "manifesto anterior com sha diferente do pre-selo (a producao mudou) -> rc 1", recibo("ensaio", manifesto_anterior={"version": "v413", "deployment_id": "B21-v413-GPU3", "sha256": "9" * 64}) == 1, None))
    ok.append(reg(S, "anterior v414 (rotulo subido por conta) -> rc 1", recibo("ensaio", manifesto_anterior={"version": "v414", "deployment_id": "B21-v413-GPU3", "sha256": "c" * 64}) == 1, None))
    ok.append(reg(S, "ensaio que traz aplicacao -> rc 1", recibo("ensaio", aplicacao={"pos_conferencia": {"ok": True}}) == 1, None))
    ok.append(reg(S, "deployment novo fora do padrao B22-v415-<data>-R1 -> rc 1", recibo("ensaio", manifesto_novo={"deployment_id": "B21-v415-20261125-R1", "sha256": "e" * 64}) == 1, None))
    ok.append(reg(S, "recibo pre-selo do recibo != o pinado -> rc 1", recibo("ensaio", recibo_pre_selo={"sha256": "f" * 64}) == 1, None))
    # [26/11] item 8: o esboco R3.7 pinado e o residuo dito no T17
    ok.append(reg(S, "recibo feito pelo esboco R3.6 (script_sha256 != o pino esboco_R3_7) -> rc 1", recibo("ensaio", script_sha256="6" * 64) == 1, None))
    ok.append(reg(S, "T17 sem a frase RESIDUO FORA DO MANIFESTO (R3.7) -> rc 1", recibo("ensaio", bateria_resultado={"veredito": "BATERIA_PASSA", "testes": [dict(T17, detalhe="recibo do kernel ok")]}) == 1, None))
    ok.append(reg(S, "T17 noutro contrato (KERNEL_RECIBO_R3_4) -> rc 1", recibo("ensaio", bateria_resultado={"veredito": "BATERIA_PASSA", "testes": [dict(T17, kernel_recibo={"contrato": "KERNEL_RECIBO_R3_4"})]}) == 1, None))
    ok.append(reg(S, "sem o T17 na bateria -> rc 1", recibo("ensaio", bateria_resultado={"veredito": "BATERIA_PASSA", "testes": []}) == 1, None))
    return all(ok)


def suite_fechar_evento_aviso(M, S="fechar"):
    FE, AV, EV, U, D = M.m["fechar_bn_v415"], M.m["aviso_f06_v415"], M.m["evento_c1_b3_v415"], M.U, M.D
    ok = []
    env = M.autorizar()
    # a parada pelo script real (modo registrar, o sistema e' de mentira), o APLICAR e o religamento escritos a mao no formato dos reais
    st = fake_sistema(M, escuta=False)
    st["vivo"] = False
    RP = M.m["recibo_parada_v415"]
    assert sem_aut(RP.main, 0, [], dict(env, V415_PARADA="registrar_pid_parado", V415_PID_PARADO="4242", V415_PID_PARADO_CRIADO="2026-11-22T06:44:01")) is None
    rb, msha, rec_ap = man_aplicado(M)
    pre = os.path.join(M.P["V"], "pre_selo_recibo_ensaio.json")
    jw(D.PINOS_BN_ARQ, {"recibo_pre_selo": {"path": pre, "sha256": "0" * 64, "bancada_pina": {"deployment_id": "B21-v413-GPU3"}}, "candidato": {"sha256": shaf(M.P["um"])}})
    rec_rel = {"versao_servida": "v415", "manifesto_sha256": msha, "identidade": {"deployment_id": "B22-v415-20261125-R1"}, "recibo_do_10_bis": {"sha256": shaf(rb)}, "pid": 5150, "hora": "2026-11-25T23:11:00-03:00", "modo_da_placa": "placa"}
    prel = jw(os.path.join(D.SERVICO_DIR, "RECIBO_RELIGAMENTO_v415.json"), rec_rel)
    U.processo = lambda p: ({"pid": 5150, "nome": "pythonw.exe", "criado": "x", "linha_de_comando": 'pythonw -X utf8 "%s"' % D.UM_BANCADA} if int(p) == 5150 else None)
    cen = M.P["CEN"]
    FE.CUSTODIA_TOOLS = os.path.join(REAL_CEN, "tools")      # so' LEITURA: a funcao da G1 e' importada para achar os recibos do mundo falso
    # 1. faltando o religamento: rc 2 e nada gravado
    os.rename(prel, prel + ".x")
    r = rc_de(FE.main, [], cen)
    ok.append(reg(S, "sem o recibo do religamento -> rc 2 e NADA gravado", r == 2 and not os.path.exists(os.path.join(D.SAIDAS_BN_DIR, "PINO_RECIBOS_B22_v415.json")), r))
    os.rename(prel + ".x", prel)
    # 2. um arquivo-irmao na pasta do servico confunde a G1 (dois recibos de parada): o fechar PARA
    irma = os.path.join(D.SERVICO_DIR, "RECIBO_PARADA_v415_copia.json")
    shutil.copyfile(os.path.join(D.SERVICO_DIR, "RECIBO_PARADA_v415.json"), irma)
    r = rc_de(FE.main, [], cen)
    ok.append(reg(S, "a funcao da G1 ve DOIS recibos de parada -> rc 1 e nada gravado", r == 1 and not os.path.exists(os.path.join(D.SAIDAS_BN_DIR, "PINO_RECIBOS_B22_v415.json")), r))
    os.remove(irma)
    # 3. um ensaio dentro de bancada_B3_ensaio_* nao entra
    jw(os.path.join(D.V415, "bancada_B3_ensaio_20261125_220000", "RECIBO_SINCRONIZACAO_v415_20261125_220000.json"), dict(rec_ap, modo="ensaio", veredito=D.VEREDITO_ENSAIO_POS_SELO))
    r = rc_de(FE.main, ["--entrega", os.path.join(M.P["CEN"], "entrega")], cen)
    pino_p = os.path.join(D.SAIDAS_BN_DIR, "PINO_RECIBOS_B22_v415.json")
    pino = json.load(open(pino_p, encoding="utf-8")) if os.path.exists(pino_p) else {}
    ok.append(reg(S, "tres recibos, um por papel pela G1 (o ensaio fica de fora): rc 0, pino com os tres, o evento e os achados da G1; entrega conferida", r == 0 and set(pino.get("recibos", {})) == {"aplicar", "parada", "religamento"} and pino.get("evento_c1", {}).get("seq") == rec_ap["evento_c1"]["evento"]
                  and set(pino.get("achados_pela_g1", {})) == {"aplicacao", "parada", "religamento"} and all(os.path.exists(os.path.join(cen, "entrega", os.path.basename(v["path"]))) for v in pino.get("recibos", {}).values()), (r, list(pino))))
    r2 = rc_de(FE.main, ["--entrega", os.path.join(M.P["CEN"], "entrega")], cen)
    ok.append(reg(S, "fechar de novo e' idempotente (rc 0)", r2 == 0, r2))
    jw(prel, dict(rec_rel, pid=5150, hora="2026-11-25T23:59:00-03:00"))
    r3 = rc_de(FE.main, [], cen)
    ok.append(reg(S, "recibo trocado depois do pino -> rc 1 (PARO, nao regrava)", r3 == 1, r3))
    jw(prel, rec_rel)
    # 4. aviso F0.6
    a1 = sem_aut(AV.main, 0, ["--entrega", os.path.join(M.P["CEN"], "entrega")])
    ok.append(reg(S, "aviso F0.6 anotado uma vez e conferido no livro", a1 in (None, 0) and len([e for e in U.livro_conferido(D.QUADRO)["eventos"].values() if e["tipo"] == AV.TIPO]) == 1, a1))
    a2 = sem_aut(AV.main, 0, ["--entrega", os.path.join(M.P["CEN"], "entrega")])
    ok.append(reg(S, "aviso de novo: idempotente (nao anota duas vezes)", a2 in (None, 0) and len([e for e in U.livro_conferido(D.QUADRO)["eventos"].values() if e["tipo"] == AV.TIPO]) == 1, a2))
    # 5. o evento c1 do ensaio: exige o stdout do ensaio e o um.py == o candidato; nunca anota duas vezes
    pre = os.path.join(M.P["V"], "pre_selo_recibo_ensaio.json")
    jw(pre, {"manifesto_anterior": {"sha256": "c" * 64, "deployment_id": "B21-v413-GPU3", "version": "v413"}})
    FRASE = "RESIDUO FORA DO MANIFESTO (R3.7): _check_damming.lean"   # [26/11] o b3_recibo confere o esboco R3.7 pinado e o residuo dito no T17
    jw(D.PINOS_BN_ARQ, {"recibo_pre_selo": {"path": pre, "sha256": shaf(pre), "bancada_pina": {"deployment_id": "B21-v413-GPU3"}}, "candidato": {"sha256": shaf(M.P["um"])},
                        "esboco_R3_7": {"path": "x", "sha256": "7" * 64}, "residuo_fora_do_manifesto": {"path": "y", "sha256": "8" * 64, "caminhos": ["_check_damming.lean"], "frase": FRASE}})
    rens = {"modo": "ensaio", "fase": "pos_selo", "versao_alvo": "v415", "veredito": D.VEREDITO_ENSAIO_POS_SELO, "script_sha256": "7" * 64,
            "bateria_resultado": {"veredito": "BATERIA_PASSA", "testes": [{"id": "T17_LEAN_KERNEL", "resultado": "PASSA", "detalhe": "...; " + FRASE, "kernel_recibo": {"contrato": "KERNEL_RECIBO_R3_7"}}]},
            "manifesto_anterior": {"version": "v413", "deployment_id": "B21-v413-GPU3", "sha256": "c" * 64},
            "manifesto_novo": {"deployment_id": "B22-v415-20261125-R1", "sha256": "e" * 64}, "recibo_pre_selo": {"sha256": shaf(pre)}, "bateria": {"pinos_da_versao": {"versao": "v415", "declarados": True, "conferidos_contra_o_nos_lido": True}}, "salto": None,
            "fim_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    pe = jw(os.path.join(D.V415, "bancada_B3_ensaio_x", "RECIBO_SINCRONIZACAO_v415_x.json"), rens)
    saida = os.path.join(D.SAIDAS_BN_DIR, "b3_ensaio_out.txt")
    time.sleep(1.2)
    e0 = sem_aut(EV.main)
    ok.append(reg(S, "evento c1 sem o stdout do ensaio -> recusa (a ordem ENSAIO -> evento)", isinstance(e0, AssertionError) and "ENSAIO" in str(e0), e0))
    w(saida, json.dumps({"veredito": rens["veredito"], "recusa": None, "recibo": pe, "recibo_sha256": shaf(pe)}) + "\n")
    n0 = len(U.livro_conferido(D.QUADRO)["eventos"])
    e1 = sem_aut(EV.main)
    e2 = sem_aut(EV.main)
    L = U.livro_conferido(D.QUADRO)["eventos"]
    sinc = [e for e in L.values() if e["tipo"] == "SINCRONIZACAO_BANCADA" and e["dados"].get("um_py") == shaf(M.P["um"]) and e["seq"] > rec_ap["evento_c1"]["evento"]]
    ok.append(reg(S, "evento c1 do ensaio: anotado UMA vez (a segunda chamada reconhece o elo), dados no conjunto fechado, F0.6", e1 in (None, 0) and e2 in (None, 0) and len(L) == n0 + 1 and len(sinc) == 1 and set(sinc[0]["dados"]) == {"versao", "acao", "bancada", "um_py", "selo", "unidade"}, (e1, e2, len(L), n0)))
    w(M.P["um"], "# outro um.py\n")
    e3 = sem_aut(EV.main)
    ok.append(reg(S, "evento c1 com o um.py do Nos != o candidato pinado -> recusa", isinstance(e3, AssertionError) and "candidato" in str(e3), e3))
    w(M.P["um"], "# um.py de mentira v415\n")
    return all(ok)


def suite_estatica(bn_dir, S="estatica"):
    ok = []
    fontes = {n: open(os.path.join(bn_dir, n), "rb").read().decode("utf-8") for n in SCRIPTS + ["bn_v415.sh", "gerar_kernel_recibo_e_criterios_v415.py", "diff_e_pinos_bn_v415.py", "p00_precondicoes_bn_v415.py"] if os.path.exists(os.path.join(bn_dir, n))}
    for n, t in fontes.items():
        if n.endswith(".py"):
            tree = ast.parse(t)
            doc = ast.get_docstring(tree, clean=False)
            consts = [x.value for x in ast.walk(tree) if isinstance(x, ast.Constant) and isinstance(x.value, str) and x.value != doc]
            ruim = [c for c in consts if re.search(r"taskkill|Stop-Process|/IM\b|-Name\b", c) or (c.startswith("http") and "api/estado" in c) or c == "--check"]
            ok.append(reg(S, "%s: nenhuma parada por nome, nenhum /api/estado nem --check no codigo (so' em comentario ou docstring)" % n, not ruim, ruim[:2]))
    ok.append(reg(S, "bn_v415.sh: sem `python -c`, sem --cadeia-de-selos, sem __SALTO_ no codigo", not any(re.search(r"(python[^\s]*|\$PY)\s+(-[A-Za-z]+\s+)*-c\s", l) or "--cadeia-de-selos" in l or "__SALTO_" in l for l in fontes["bn_v415.sh"].splitlines() if l.strip() and not l.strip().startswith("#")), None))
    pu = fontes["util_bn_v415.py"]
    ok.append(reg(S, "util: a unica parada e' Get-Process -Id N .Kill() depois de reler criacao e linha (nenhum Stop-Process, nenhum -Name)", "$g.Kill()" in pu and "Get-Process -Id" in pu and "Stop-Process" not in pu.replace("Stop-Process -Name", ""), None))
    return all(ok)


def suite_gerador(R, M_dir):
    """[REESCRITA 26/11/2026, gerencia c1 (ajudante); a de 25/11 fica no backup de bytes ao lado] o gerador do recibo do kernel, depois da instalacao da v415: a de 25/11 rodava o gerador sem
    argumentos esperando a rodada inexistente (agora C:\\t\\k415\\rodada existe: rodaria de verdade e gravaria em v415\\kernel) e usava o tgl_kernel do Nos como a v413 (agora o Nos e' a v415).
    (a) rodada inexistente (--rodada e --saida-dir no sandbox): recusa clara, nada escrito; (b) uma COPIA, no sandbox, do que o gerador le da rodada REAL da v415 (so' lida), com a base_v413 como
    anterior e a declaracao REAL do residuo: o recibo sai no contrato KERNEL_RECIBO_R3_7, com o residuo, e o verificador do esboco R3.7 o aprova; (c) negativos (sorry, fonte, Audit curto, e os do
    residuo: sem declaracao, outro conjunto, um sha afirmado que nao se recalcula). Devolve a pasta de saida de (b) (o recibo e os criterios que a suite_r3_7 usa) ou None."""
    S = "gerador"
    ok = []
    gen = os.path.join(REAL_BN, "gerar_kernel_recibo_e_criterios_v415.py")
    antes = sorted(os.listdir(os.path.join(REAL_V415, "kernel")))
    o0 = os.path.join(R, "saida_rodada_inexistente")
    r = subprocess.run([PY, "-I", "-B", "-X", "utf8", gen, "--rodada", os.path.join(R, "rodada_que_nao_existe"), "--saida-dir", o0], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    ok.append(reg(S, "rodada inexistente (no sandbox): rc 1, mensagem clara, nada escrito (nem no sandbox nem em v415\\kernel)", r.returncode == 1 and "NAO ESTA' PRONTA" in r.stdout and not os.path.exists(o0)
                  and sorted(os.listdir(os.path.join(REAL_V415, "kernel"))) == antes, (r.returncode, r.stdout[-300:], r.stderr[-300:])))
    rodada = os.path.join(os.environ["LEGACY_ROUND"])
    run = os.path.join(R, "rodada_v415_copia")
    kt = os.path.join(run, "tgl_kernel")
    for rel in ("TGL", "TGLExt"):
        shutil.copytree(os.path.join(rodada, "tgl_kernel", rel), os.path.join(kt, rel), ignore=shutil.ignore_patterns("*.bak*"))
    for f in os.listdir(os.path.join(rodada, "tgl_kernel")):
        p = os.path.join(rodada, "tgl_kernel", f)
        if os.path.isfile(p) and ".bak" not in f:
            shutil.copy2(p, os.path.join(kt, f))
    for n in ("tgl_kernel_proof_manifest.json", "um.py", "um_absoluto_selo.json", "tgl_kernel_build_capture.txt", "tgl_kernel_audit_capture.txt"):
        shutil.copyfile(os.path.join(rodada, n), os.path.join(run, n))
    out = os.path.join(R, "saida_gerador")
    t0 = time.time()
    r = subprocess.run([PY, "-I", "-B", "-X", "utf8", gen, "--rodada", run, "--saida-dir", out], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL, timeout=1500)
    kr_p = os.path.join(out, "kernel", "KERNEL_RECIBO_v415.json")
    r37 = shaf(os.path.join(REAL_CEN, "work", "bancada_vinculo_12out", "R3_7", "sincronizar_bancada.py"))
    ok.append(reg(S, "a v415 como rodada (copia; base_v413 anterior; a declaracao real do residuo): o gerador passa E o verificador do esboco R3.7 aprova o recibo (%d s)" % (time.time() - t0),
                  r.returncode == 0 and os.path.exists(kr_p) and ("verificador do esboco (sha16 %s): PASSA" % r37[:16]) in r.stdout
                  and "RESIDUO FORA DO MANIFESTO (R3.7): _check_damming.lean" in r.stdout, (r.returncode, r.stdout[-600:], r.stderr[-400:])))
    decl = os.path.join(REAL_V415, "RESIDUO_FORA_DO_MANIFESTO_v415.json")
    if os.path.exists(kr_p):
        k = json.load(open(kr_p, encoding="utf-8"))
        ff_a = json.load(open(os.path.join(REAL_V415, "base_v413", "tgl_kernel_proof_manifest.json"), encoding="utf-8"))["formal_files_sha256"]
        ff_n = json.load(open(os.path.join(run, "tgl_kernel_proof_manifest.json"), encoding="utf-8"))["formal_files_sha256"]
        esp = sorted(c for c in ff_n if c not in ("TGLExt.lean", "TGL/Audit.lean") and ff_n[c] != ff_a.get(c))
        ok.append(reg(S, "o recibo e' o KERNEL_RECIBO_R3_7 com residuo_fora_do_manifesto {declaracao: a real (sha256), arquivos: {_check_damming.lean: o sha do ANTES}}",
                      k.get("contrato") == "KERNEL_RECIBO_R3_7" and k.get("residuo_fora_do_manifesto") == {"declaracao": {"path": decl.replace(os.sep, "/"), "sha256": shaf(decl)}, "arquivos": {"_check_damming.lean": ff_a["_check_damming.lean"]}},
                      (k.get("contrato"), k.get("residuo_fora_do_manifesto"))))
        ok.append(reg(S, "as pedras do recibo == os arquivos formais novos ou mudados (v413 -> v415, fora a raiz e o Audit): %d" % len(esp), sorted(p["path"] for p in k["pedras"]) == esp, None))
        ok.append(reg(S, "formal_files_antes == o manifesto da v413 e a impressao antes == depois; a nota diz o residuo", k["formal_files_antes"] == ff_a and k["nos_kernel_impressao"]["antes"] == k["nos_kernel_impressao"]["depois"]
                      and "RESIDUO FORA DO MANIFESTO (R3.7): _check_damming.lean" in k.get("nota", ""), None))
        ok.append(reg(S, "a arvore so-fontes existe, sem .bak e sem .lake", os.path.isdir(os.path.join(out, "kernel", "arvore_so_fontes_bn", "TGLExt")) and not os.path.exists(os.path.join(out, "kernel", "arvore_so_fontes_bn", ".lake")), None))

    def variante(nome, mexe, extra=()):
        d = os.path.join(R, "rodada_" + nome)
        shutil.copytree(run, d, copy_function=os.link)   # hardlinks da COPIA do sandbox (a rodada real nao e' ligada)
        mexe(d)
        o = os.path.join(R, "saida_" + nome)
        rr = subprocess.run([PY, "-I", "-B", "-X", "utf8", gen, "--rodada", d, "--saida-dir", o] + list(extra), capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL, timeout=1500)
        return rr, o

    def troca(d, rel, novo):
        p = os.path.join(d, *rel.split("/"))
        b = open(p, "rb").read()
        os.remove(p)   # quebra o hardlink antes de escrever
        open(p, "wb").write(novo(b))
    rr, o = variante("sorry", lambda d: troca(d, "tgl_kernel_audit_capture.txt", lambda b: b + b"\nwarning: declaration uses `sorry`\n"))
    ok.append(reg(S, "captura do Audit com sorry -> RECUSADO, nenhum recibo", rr.returncode == 1 and "sorry=" in rr.stdout and not os.path.exists(os.path.join(o, "kernel", "KERNEL_RECIBO_v415.json")), (rr.returncode, rr.stdout[-300:])))
    rr, o = variante("fonte", lambda d: troca(d, "tgl_kernel/TGLExt/PonteCookLevin.lean", lambda b: b + b"\n-- alterada depois do manifesto\n"))
    ok.append(reg(S, "fonte de uma pedra diferente do manifesto -> RECUSADO (o tgl_kernel da rodada nao bate)", rr.returncode == 1 and "nao bate com o manifesto" in rr.stdout, (rr.returncode, rr.stdout[-300:])))
    rr, o = variante("curto", lambda d: troca(d, "tgl_kernel_audit_capture.txt", lambda b: b[: len(b) // 2]))
    ok.append(reg(S, "captura do Audit truncada -> RECUSADO (cobertura/proveniencia)", rr.returncode == 1, (rr.returncode, rr.stdout[-300:])))
    # o residuo (26/11): as declaracoes de ensaio ficam no sandbox
    dj = json.load(open(decl, encoding="utf-8"))
    sem = os.path.join(R, "declaracao_que_nao_existe.json")
    rr, o = variante("sem_declaracao", lambda d: None, ["--residuo", sem])
    ok.append(reg(S, "residuo sem a declaracao -> RECUSADO (remocao nao e' pedra), nenhum recibo", rr.returncode == 1 and "sem a declaracao do residuo" in rr.stdout and not os.path.exists(os.path.join(o, "kernel")), (rr.returncode, rr.stdout[-300:])))
    d2 = json.loads(json.dumps(dj))
    d2["sairam_do_manifesto"].append(dict(d2["sairam_do_manifesto"][0], caminho="_outro.lean"))
    rr, o = variante("outro_conjunto", lambda d: None, ["--residuo", jw(os.path.join(R, "decl_outro_conjunto.json"), d2)])
    ok.append(reg(S, "declaracao com outro conjunto de caminhos -> RECUSADO", rr.returncode == 1 and "os removidos medidos aqui" in rr.stdout, (rr.returncode, rr.stdout[-300:])))
    d3 = json.loads(json.dumps(dj))
    d3["novo"]["um_py_sha256"] = "0" * 64
    rr, o = variante("fato_divergente", lambda d: None, ["--residuo", jw(os.path.join(R, "decl_fato_divergente.json"), d3)])
    ok.append(reg(S, "declaracao que afirma um sha256 que o gerador nao recalcula (novo.um_py_sha256) -> RECUSADO", rr.returncode == 1 and "nao recalcula" in rr.stdout and "novo.um_py_sha256" in rr.stdout, (rr.returncode, rr.stdout[-300:])))
    return out if os.path.exists(kr_p) else None


R37_CASOS = ("positivo", "r3_4_com_removido", "segundo_removido", "sob_tglext", "sha_divergente", "importado", "importado_guillemets", "selo_sem_regra", "disco_diverge", "r3_7_sem_removido",
             "declaracao_sha", "chave_no_r3_4", "chave_no_r3_2", "r3_7_sem_chave", "declaracao_embutido", "declaracao_outro_um_py", "controle_r3_4_sem_removido")
# (caso, o trecho que o detalhe da recusa tem de trazer: a guarda que tem de recusar; None = tem de passar)
R37_ESPERADO = {"positivo": None, "r3_4_com_removido": "remocao nao e pedra (N1l)", "segundo_removido": "RESIDUO_NAO_E_O_REMOVIDO", "sob_tglext": "RESIDUO_NA_BIBLIOTECA", "sha_divergente": "RESIDUO_SHA_DIVERGE",
                "importado": "RESIDUO_IMPORTADO", "importado_guillemets": "RESIDUO_IMPORTADO", "selo_sem_regra": "RESIDUO_SEM_A_REGRA_SELADA", "disco_diverge": "RESIDUO_NO_DISCO_DIVERGE",
                "r3_7_sem_removido": "RESIDUO_SEM_REMOVIDO", "declaracao_sha": "RESIDUO_DECLARACAO_SHA_DIVERGE", "chave_no_r3_4": "a chave residuo_fora_do_manifesto so existe no contrato KERNEL_RECIBO_R3_7",
                "chave_no_r3_2": "a chave residuo_fora_do_manifesto so existe no contrato KERNEL_RECIBO_R3_7", "r3_7_sem_chave": "exige a chave residuo_fora_do_manifesto",
                "declaracao_embutido": "RESIDUO_DECLARACAO_EMBUTIDO_OU_IMPORTADO", "declaracao_outro_um_py": "RESIDUO_DECLARACAO_DE_OUTRO_UM_PY", "controle_r3_4_sem_removido": None}
# controle negativo da R3.7: cada guarda desligada (trecho casado UMA vez no R3.7) tem de fazer o caso que a cobre deixar de ser recusado por ela
R37_MUTACOES = [
    ("    if removidos and not residuo:\n", "    if False:\n", "r3_4_com_removido"),
    ("    if sorted(arq) != removidos:\n", "    if False:\n", "segundo_removido"),
    ('        if n_.casefold().startswith(("tgl/", "tglext/")) or n_.casefold() in nunca:\n', "        if False:\n", "sob_tglext"),
    ('        if str(fa.get(c) or "").lower() != arq[c].lower():\n', "        if False:\n", "sha_divergente"),
    ("        if mod is not None and importadores.get(mod):\n", "        if False:\n", "importado"),
    ("    if not isinstance(verdict, str) or RESIDUO_REGRA_SELADA not in verdict:\n", "    if False:\n", "selo_sem_regra"),
    ("            if h_ != str(fa[c]).lower():\n", "            if False:\n", "disco_diverge"),
    ("    if not removidos:\n        raise Recusa(\"RESIDUO_SEM_REMOVIDO", "    if False:\n        raise Recusa(\"RESIDUO_SEM_REMOVIDO", "r3_7_sem_removido"),
    ('    if sha256(db) != dec["sha256"].lower():\n', "    if False:\n", "declaracao_sha"),
    ('    if not residuo and "residuo_fora_do_manifesto" in k:\n', "    if False:\n", "chave_no_r3_4"),
    ('        if i.get("embutido_no_um_py_v413") is not False or i.get("embutido_no_um_py_v415") is not False or i.get("arquivos_embutidos_na_v415_que_o_importam") != []:\n', "        if False:\n", "declaracao_embutido"),
]


def suite_r3_7(R, out):
    """[26/11/2026] o contrato KERNEL_RECIBO_R3_7 do esboco R3.7 (o REAL, so' lido), EM PROCESSO: verificar_kernel_recibo sobre o recibo que o gerador gravou no sandbox (out; se None, o gerador
    roda aqui), com o Nos REAL lido por ler_nos (so' leitura) e o kernel ANTERIOR do recibo pre-selo REAL (o gerado pela R3.6, nos.kernel). Positivo, os negativos do pedido da gerencia (cada um
    RECUSADO pela guarda que o cobre, dita no detalhe) e um controle positivo (o R3_4 sem removido segue passando). Depois, o controle negativo: cada guarda desligada num R3.7 MUTADO (copia no
    sandbox) faz o caso que a cobre deixar de ser recusado por ela. Variantes de recibo, arvore, selo, Nos e declaracao: so' no sandbox."""
    S_ = "r3_7"
    ok = []
    W = os.path.join(R, "r37")
    os.makedirs(W)
    if out is None:
        out = os.path.join(W, "saida_gerador")
        rodada = os.path.join(W, "rodada_v415_copia")
        os.makedirs(rodada)
        for n in ("tgl_kernel_proof_manifest.json", "um.py", "um_absoluto_selo.json", "tgl_kernel_build_capture.txt", "tgl_kernel_audit_capture.txt"):
            shutil.copyfile(os.path.join(os.environ["LEGACY_ROUND"], n), os.path.join(rodada, n))
        shutil.copytree(os.path.join(os.environ["LEGACY_ROUND"], "tgl_kernel"), os.path.join(rodada, "tgl_kernel"), ignore=shutil.ignore_patterns("*.bak*", ".lake"))
        r = subprocess.run([PY, "-I", "-B", "-X", "utf8", os.path.join(REAL_BN, "gerar_kernel_recibo_e_criterios_v415.py"), "--rodada", rodada, "--saida-dir", out], capture_output=True, text=True,
                           encoding="utf-8", stdin=subprocess.DEVNULL, timeout=1500)
        ok.append(reg(S_, "o gerador (no sandbox) gravou o recibo R3_7 que esta suite usa", r.returncode == 0, (r.returncode, r.stdout[-300:])))
    kr0 = os.path.join(out, "kernel", "KERNEL_RECIBO_v415.json")
    cp = os.path.join(out, "vinculo", "CRITERIOS_v415.json")
    esb_p = os.path.join(REAL_CEN, "work", "bancada_vinculo_12out", "R3_7", "sincronizar_bancada.py")
    fonte_r37 = open(esb_p, "rb").read().decode("utf-8")

    def carregar(texto, nome):
        p = os.path.join(W, nome, "sincronizar_bancada.py")
        w(p, texto)
        spec = importlib.util.spec_from_file_location("r37_ensaio_" + nome, p)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = mod
        spec.loader.exec_module(mod)
        return mod
    S = carregar(fonte_r37, "r37_real_copia")
    ok.append(reg(S_, "a copia carregada confere byte a byte com o alvo (%s)" % shaf(esb_p)[:16], fonte_r37.encode("utf-8") == open(esb_p, "rb").read() and S.REVISAO.startswith(os.environ["LEGACY_REVISION"]), None))
    nos_real = os.environ["LEGACY_NOS"]
    nos_info = S.ler_nos(nos_real, "v415")
    crit = S.carregar_criterios(cp, shaf(cp), "v415")
    pin_pre = json.load(open(os.path.join(REAL_V415, "PINO_RECIBO_PRE_SELO_v415.json"), encoding="utf-8"))
    assert shaf(pin_pre["path"]) == pin_pre["sha256"], "o recibo pre-selo mudou desde o pino"
    rps = json.load(open(pin_pre["path"], encoding="utf-8"))
    ka = (rps.get("nos") or {}).get("kernel") or {}
    pre = {"kernel_anterior": {"raiz_sha256": ka.get("raiz_sha256"), "audit_sha256": ka.get("audit_sha256"), "impressao_formal": ka.get("impressao_formal")}}
    ok.append(reg(S_, "o recibo pre-selo REAL (feito pela R3.6, script %s) traz o kernel anterior que o T17 do R3.7 cruza" % str(rps.get("script_sha256"))[:16], all(pre["kernel_anterior"].values()), ka))
    k0 = json.load(open(kr0, encoding="utf-8"))
    fa0 = dict(k0["formal_files_antes"])
    decl_real = k0["residuo_fora_do_manifesto"]["declaracao"]["path"]
    dj = json.load(open(decl_real, encoding="utf-8"))

    def com_fa(k, fa):
        imp = S.impressao_formal(fa)
        k["formal_files_antes"] = fa
        k["nos_kernel_impressao"] = dict(k["nos_kernel_impressao"], antes=imp, depois=imp)
        return {"kernel_anterior": dict(pre["kernel_anterior"], impressao_formal=imp)}

    def com_decl(k, dd, nome):
        p = jw(os.path.join(W, "decl_" + nome + ".json"), dd)
        k["residuo_fora_do_manifesto"]["declaracao"] = {"path": p.replace(os.sep, "/"), "sha256": shaf(p)}

    def caso(nome):
        """devolve (recibo, nos_info, pre) do caso"""
        k = json.loads(json.dumps(k0))
        ni, pr = nos_info, pre
        if nome == "r3_4_com_removido":
            k["contrato"] = "KERNEL_RECIBO_R3_4"
            del k["residuo_fora_do_manifesto"]
        elif nome == "segundo_removido":
            fa = dict(fa0, **{"_outro_residuo.lean": "1" * 64})
            pr = com_fa(k, fa)
        elif nome == "sob_tglext":
            fa = dict(fa0, **{"TGLExt/Fantasma.lean": "2" * 64})
            pr = com_fa(k, fa)
            k["residuo_fora_do_manifesto"]["arquivos"]["TGLExt/Fantasma.lean"] = "2" * 64
        elif nome == "sha_divergente":
            k["residuo_fora_do_manifesto"]["arquivos"]["_check_damming.lean"] = "0" * 64
        elif nome in ("importado", "importado_guillemets"):
            arv = os.path.join(W, "arvore_" + nome)
            shutil.copytree(k0["arvore"], arv, copy_function=os.link)   # hardlinks da arvore do SANDBOX
            ff = nos_info["_kernel_man"]["formal_files_sha256"]
            alvo = sorted(c for c in ff if c.startswith("TGLExt/") and c.endswith(".lean") and fa0.get(c) == ff[c])[0]   # um .lean antigo, que nao e' pedra
            p = os.path.join(arv, *alvo.split("/"))
            b = open(p, "rb").read()
            os.remove(p)
            open(p, "wb").write(b + (b"\nimport _check_damming\n" if nome == "importado" else "\nimport TGLExt.Algo \u00ab_check_damming\u00bb\n".encode("utf-8")))
            k["arvore"] = arv.replace(os.sep, "/")
        elif nome == "selo_sem_regra":
            selo = json.loads(nos_info["_selo_raw"])
            au = selo["registros_v414"]["arquivo_unico_v414"]
            au["verdict"] = au["verdict"].replace("FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED", "FORMAL_HASH_COUNTS_EVERY_FILE")
            ni = dict(nos_info, _selo_raw=json.dumps(selo, ensure_ascii=False).encode("utf-8"))
        elif nome == "disco_diverge":
            nf = os.path.join(W, "nos_falso")
            w(os.path.join(nf, "tgl_kernel", "_check_damming.lean"), open(os.path.join(nos_real, "tgl_kernel", "_check_damming.lean"), "rb").read() + b"-- outro byte\n")
            ni = dict(nos_info, dir=nf)
        elif nome == "r3_7_sem_removido":
            fa = {c: h for c, h in fa0.items() if c != "_check_damming.lean"}
            pr = com_fa(k, fa)
        elif nome == "declaracao_sha":
            k["residuo_fora_do_manifesto"]["declaracao"]["sha256"] = "f" * 64
        elif nome == "chave_no_r3_4":
            k["contrato"] = "KERNEL_RECIBO_R3_4"
        elif nome == "chave_no_r3_2":
            k["contrato"] = "KERNEL_RECIBO_R3_2"
            k.pop("modulos_de_auditoria", None)
        elif nome == "r3_7_sem_chave":
            del k["residuo_fora_do_manifesto"]
        elif nome == "declaracao_embutido":
            dd = json.loads(json.dumps(dj))
            dd["sairam_do_manifesto"][0]["embutido_no_um_py_v415"] = True
            com_decl(k, dd, nome)
        elif nome == "declaracao_outro_um_py":
            dd = json.loads(json.dumps(dj))
            dd["novo"]["um_py_sha256"] = "3" * 64
            com_decl(k, dd, nome)
        elif nome == "controle_r3_4_sem_removido":
            fa = {c: h for c, h in fa0.items() if c != "_check_damming.lean"}
            pr = com_fa(k, fa)
            k["contrato"] = "KERNEL_RECIBO_R3_4"
            del k["residuo_fora_do_manifesto"]
        return k, ni, pr

    preparados = {}

    def rodar(mod, nome):
        if nome not in preparados:
            k, ni, pr = caso(nome)
            preparados[nome] = (jw(os.path.join(W, "recibo_%s.json" % nome), k), ni, pr)
        kp, ni, pr = preparados[nome]
        try:
            return mod.verificar_kernel_recibo(kp, "v415", ni, shaf(kp), pr, False, crit)
        except Exception as e:   # noqa: BLE001  -- uma excecao e' resultado (nunca PASSA nem a recusa esperada)
            return None, "EXCECAO %s: %s" % (type(e).__name__, e), {}
    t0 = time.time()
    for nome in R37_CASOS:
        passa, det, pino = rodar(S, nome)
        esp = R37_ESPERADO[nome]
        if esp is None:
            extra = True
            if nome == "positivo":
                extra = ("RESIDUO FORA DO MANIFESTO (R3.7): _check_damming.lean" in det and (pino.get("residuo_fora_do_manifesto") or {}).get("no_disco_do_nos") == {"_check_damming.lean": "presente_com_o_sha_do_antes"}
                         and pino.get("contrato") == "KERNEL_RECIBO_R3_7" and not S.contem_palavra(json.dumps(pino, ensure_ascii=False, default=str)))
            else:
                extra = "residuo_fora_do_manifesto" not in pino and "RESIDUO" not in det
            ok.append(reg(S_, "%s -> PASSA%s" % (nome, " e o detalhe diz RESIDUO FORA DO MANIFESTO (R3.7): _check_damming.lean" if nome == "positivo" else " (sem residuo no detalhe nem no pino)"), passa is True and extra, det[-400:]))
        else:
            ok.append(reg(S_, "%s -> RECUSADO por '%s'" % (nome, esp), passa is False and esp in det, det[-400:]))
    print("   [r3_7] %d casos em %d s" % (len(R37_CASOS), time.time() - t0))
    # controle negativo da R3.7
    for i, (trecho, troca_, alvo) in enumerate(R37_MUTACOES, 1):
        n = fonte_r37.count(trecho)
        if n != 1:
            ok.append(reg("controle_negativo_r3_7", "mutacao R3.7 %02d: o trecho casa UMA vez" % i, False, "casou %d vezes" % n))
            continue
        mod = carregar(fonte_r37.replace(trecho, troca_), "mut_r37_%02d" % i)
        passa, det, _ = rodar(mod, alvo)
        ok.append(reg("controle_negativo_r3_7", "mutacao R3.7 %02d (%s desligada) faz o caso %s deixar de ser recusado por ela" % (i, R37_ESPERADO[alvo], alvo), not (passa is False and R37_ESPERADO[alvo] in det), det[-300:]))
        # Preserve the original mutation criterion. Record any exception separately.
        if passa is None:
            HIST[-1]["mutant_exception"] = det[:300]
    return all(ok)


def suites_do_mundo(R, bn_origem, rotulo):
    M = Mundo(R, bn_origem)
    try:
        r = []
        for fn in (suite_autorizacao, suite_parada, suite_religamento, suite_b3_recibo, suite_fechar_evento_aviso):
            try:
                r.append(fn(M))
            except Exception as e:   # noqa: BLE001
                import traceback
                reg(fn.__name__, "EXCECAO NA SUITE (conta como falha)", False, traceback.format_exc()[-300:])
                r.append(False)
    finally:
        M.fechar()
    return r


MUTACOES = [  # (script, trecho exato que aparece UMA vez, troca, suite que tem de falhar)
    ("recibo_parada_v415.py", "        aut = AU.ler(env)                                              # ANTES de qualquer leitura do sistema", "        aut = {'fala': {'texto': 'x'}}", "sem autorizacao"),
    ("recibo_parada_v415.py", "        if not _identidade_um_bancada(proc):", "        if False:", "quem escuta na porta NAO e'"),
    ("recibo_parada_v415.py", "        if esp_pid and esp_pid != str(pid):", "        if False:", "V415_PID_ESPERADO"),
    ("recibo_parada_v415.py", "    if U.porta_aberta(DBN.PORTA):\n        raise Recusa(\"a porta %d continua aberta", "    if False:\n        raise Recusa(\"a porta %d continua aberta", "porta segue aberta"),
    ("recibo_parada_v415.py", "        r = U.parar_pelo_pid(pid, proc[\"criado\"], \"um_bancada.py\")", "        r = U.parar_pelo_pid(pid + 1, proc[\"criado\"], \"um_bancada.py\")", "parou UMA vez, SO' o PID"),
    ("recibo_parada_v415.py", "        extra[\"drenagem\"] = _drenar(pid, proc[\"criado\"])", "        extra[\"drenagem\"] = {}", "a drenagem veio antes da parada"),
    ("recibo_religamento_v415.py", "(\"deployment_id\", dep_esp), ", "", "identidade servida diferente"),
    ("recibo_religamento_v415.py", "    if U.porta_aberta(DBN.PORTA):\n        raise Recusa(\"a porta %d ja responde", "    if False:\n        raise Recusa(\"a porta %d ja responde", "porta ja aberta"),
    ("autorizacao_bn_v415.py", "    if _sha(raw) != sha_pino:", "    if False:", "sha256 pinado errado"),
    ("autorizacao_bn_v415.py", "    if tuple(d.get(\"atos\") or ()) != DBN.ATOS_AUTORIZADOS:", "    if False:", "atos fora do conjunto"),
    ("fechar_bn_v415.py", "    if pg or dif:", "    if False:", "DOIS recibos de parada"),
    ("b3_recibo_v415.py", "    if r.get(\"salto\") or r.get(\"cadeia_de_selos\"):", "    if False:", "declara salto"),
    ("b3_recibo_v415.py", "    if ver != esperado:", "    if False:", "veredito de SALTO"),
    ("b3_recibo_v415.py", '        if not e7 or r.get("script_sha256") != e7:', "        if False:", "esboco R3.6"),                        # [26/11]
    ("b3_recibo_v415.py", '        if not (frase and len(t17) == 1 and t17[0].get("resultado") == "PASSA" and frase in str(t17[0].get("detalhe") or "")',
     '        if False and (frase and len(t17) == 1 and t17[0].get("resultado") == "PASSA" and frase in str(t17[0].get("detalhe") or "")', "T17 sem a frase"),   # [26/11]
]


def controle_negativo(R):
    nomes = []
    for i, (script, trecho, troca, alvo) in enumerate(MUTACOES, 1):
        d = os.path.join(R, "mut_%02d" % i, "bn_origem")
        os.makedirs(d)
        for n in SCRIPTS:
            shutil.copyfile(os.path.join(REAL_BN, n), os.path.join(d, n))
        p = os.path.join(d, script)
        t = open(p, "rb").read().decode("utf-8")
        casou = t.count(trecho)
        if casou != 1:
            reg("controle_negativo", "mutacao %02d (%s): o trecho casa UMA vez" % (i, script), False, "casou %d vezes" % casou)
            continue
        w(p, t.replace(trecho, troca))
        n0 = len(HIST)
        suites_do_mundo(os.path.join(R, "mut_%02d" % i, "mundo"), d, "mut")
        falhou = [h for h in HIST[n0:] if not h["ok"]]
        del HIST[n0:]
        reg("controle_negativo", "mutacao %02d (%s: %s) FAZ FALHAR o teste que a cobre ('%s'); %d teste(s) reprovaram" % (i, script, troca.strip()[:40].replace("\n", " "), alvo, len(falhou)), any(alvo in h["teste"] for h in falhou), [h["teste"][:70] for h in falhou][:4])
        nomes.append(i)
    return nomes


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    R = os.path.abspath(sys.argv[1])
    assert not os.path.exists(R), "a pasta de ensaio tem de ser NOVA (inexistente): %s" % R
    os.makedirs(R)
    t0 = time.time()
    try:
        suites_do_mundo(os.path.join(R, "mundo"), REAL_BN, "real")
        suite_estatica(REAL_BN)
        out = None
        if "--sem-gerador" not in sys.argv:
            out = suite_gerador(R, REAL_BN)
        try:   # [26/11] o contrato KERNEL_RECIBO_R3_7 do esboco R3.7 (em processo; o Nos real so' lido)
            suite_r3_7(R, out)
        except Exception:   # noqa: BLE001
            import traceback
            reg("r3_7", "EXCECAO NA SUITE (conta como falha)", False, traceback.format_exc()[-300:])
        controle_negativo(R)
    finally:
        res = {"contrato": "ENSAIO_HERMETICO_BN_v415", "quando": datetime.datetime.now().isoformat(timespec="seconds"), "segundos": round(time.time() - t0), "n": len(HIST), "passa": sum(1 for h in HIST if h["ok"]), "falha": sum(1 for h in HIST if not h["ok"]),
               "testes": HIST, "escopo": "hermetico: nada real e' parado, lancado, sondado ou gravado; NOT_FALSIFIED nao e' creditacao"}
        jw(os.path.join(AQUI, "RESULTADO_ENSAIO_HERMETICO_BN_v415_%s.json" % time.strftime("%Y%m%d_%H%M%S")), res)
        shutil.rmtree(R, ignore_errors=True)
    for h in HIST:
        if not h["ok"]:
            print("FALHA", h["suite"], "|", h["teste"], "|", h["obs"])
    print("RESULTADO: %d/%d passam em %d s" % (res["passa"], res["n"], res["segundos"]))
    return 0 if res["falha"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
