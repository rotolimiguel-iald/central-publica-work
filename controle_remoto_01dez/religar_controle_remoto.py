# -*- coding: utf-8 -*-
"""Religa o Controle Remoto das abas do Claude Code (extensao do VS Code) que ficaram desconectadas.

Metodo (verificado ao vivo em 01/12/2026, extensao 2.1.332): retirar a chave remoteControlAtStartup de
~/.claude/settings.json, esperar, e recoloca-la com true. A extensao vigia o arquivo e manda ligar so' as abas
desconectadas ou em erro; as conectadas nao sao tocadas. Nada e' fechado nem reiniciado.

Antes de executar:
  1. o login precisa estar valido (se o aviso foi "run /login", faca o login);
  2. cada aba parada desde antes do login precisa rodar um turno depois dele (uma mensagem curta), senao
     recusa com "Remote Control requires a claude.ai subscription" (guarda o login velho em memoria).
Nao alcanca as sessoes do app de desktop.

Uso:
  python religar_controle_remoto.py              so' mostra o que os logs registraram na ultima hora
  python religar_controle_remoto.py --executar   faz o desliga/liga da chave, com backup de bytes
"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys
import time

HOME = os.path.expanduser("~")
P = os.path.join(HOME, ".claude", "settings.json")
CHAVE = "remoteControlAtStartup"
LOGS = os.path.join(HOME, "AppData", "Roaming", "Code", "logs", "*", "window*", "exthost", "Anthropic.claude-code", "*.log")
MARCAS = re.compile(r"State change|Skipping: |Reattaching to persisted|could not be turned|run /login|signed-out|time limit")


def registros(desde):
    corte = desde.strftime("%Y-%m-%d %H:%M:%S")
    achados = []
    for p in sorted(glob.glob(LOGS)):
        if os.path.getmtime(p) < desde.timestamp():
            continue
        janela = re.search(r"(window\d+)", p).group(1)
        with open(p, "r", encoding="utf-8", errors="replace") as f:
            for ln in f:
                m = re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)", ln)
                if not m or m.group(1) < corte or not MARCAS.search(ln):
                    continue
                s = re.sub(r"(sk-ant-[\w\-]+|eyJ[\w\-]{20,}\.[\w\-]+\.[\w\-]+)", "[REDIGIDO]", ln.rstrip())
                s = re.sub(r"^\S+ \S+ \[\w+\] (From claude: )?(\S+Z )?", "", s)
                achados.append((m.group(1)[11:], janela, s[:200]))
    return sorted(achados)


def grava(dados):
    tmp = P + ".tmp_religar_rc"
    with open(tmp, "wb") as f:
        f.write(dados)
        f.flush()
        os.fsync(f.fileno())
    if os.path.getsize(tmp) != len(dados):
        raise SystemExit("temporario com tamanho errado; nada substituido")
    for _ in range(20):
        try:
            os.replace(tmp, P)
            return
        except PermissionError:
            time.sleep(0.25)
    raise SystemExit("nao consegui substituir o arquivo; temporario em " + tmp)


def sem_a_chave(raw):
    linhas = raw.split(b"\n")
    alvo = [i for i, l in enumerate(linhas) if l.lstrip().startswith(b'"' + CHAVE.encode() + b'"')]
    if len(alvo) != 1:
        raise SystemExit("a chave nao esta' em uma unica linha; nada feito")
    i = alvo[0]
    novas = linhas[:i] + linhas[i + 1:]
    if not linhas[i].rstrip().endswith(b","):  # ultima chave: tira a virgula da linha anterior
        ant = novas[i - 1].rstrip()
        if ant.endswith(b","):
            novas[i - 1] = ant[:-1]
    sem = b"\n".join(novas)
    esperado = {k: v for k, v in json.loads(raw.decode("utf-8")).items() if k != CHAVE}
    if json.loads(sem.decode("utf-8")) != esperado:
        raise SystemExit("a versao sem a chave nao confere; nada feito")
    return sem


def executar():
    raw = open(P, "rb").read()
    if json.loads(raw.decode("utf-8")).get(CHAVE) is not True:
        raise SystemExit("remoteControlAtStartup nao esta' true; nada feito")
    sem = sem_a_chave(raw)
    bak = P + ".bak_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S") + "_religar_rc"
    with open(bak, "xb") as f:
        f.write(raw)
    if open(bak, "rb").read() != raw:
        raise SystemExit("backup nao confere; nada feito")
    print("backup:", bak)
    inicio = datetime.datetime.now() - datetime.timedelta(seconds=2)
    try:
        grava(sem)
        time.sleep(8)
    finally:
        atual = open(P, "rb").read()
        if atual == sem:
            grava(raw)
        elif json.loads(atual.decode("utf-8")).get(CHAVE) is not True:
            L = atual.split(b"\n")
            if L[0].strip() != b"{" or CHAVE.encode() in atual:
                raise SystemExit("o arquivo mudou no intervalo; confira a chave e o backup " + bak)
            L.insert(1, b'  "' + CHAVE.encode() + b'": true,')
            grava(b"\n".join(L))
            print("AVISO: outro processo gravou no intervalo; so' a chave foi recolocada")
        final = open(P, "rb").read()
        print("chave recolocada:", json.loads(final.decode("utf-8")).get(CHAVE),
              "| arquivo identico ao anterior:", final == raw, "| sha256:", hashlib.sha256(final).hexdigest()[:16])
    time.sleep(20)
    return inicio


if __name__ == "__main__":
    if "--executar" in sys.argv[1:]:
        desde = executar()
    else:
        desde = datetime.datetime.now() - datetime.timedelta(hours=1)
        print("ensaio: nada sera' alterado")
    achados = registros(desde)
    print("registros desde", desde.strftime("%H:%M:%S"), "->", len(achados))
    for a in achados[-60:]:
        print(*a)
