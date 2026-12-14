# -*- coding: utf-8 -*-
"""vigia_da_gpu_v417.py -- launches the complete run of the v417 at the first moment the GPU is free of the native-model training
windows (C:\\IALD\\Artigo\\Treinamento_IALD_Nativa\\piloto\\*\\window.py, run by another front of the house, one after the other).

The two tools already exclude each other by the native model server on port 8081: a training window opens only when it finds that
server up and idle, ends it, and brings it back at its end; the launcher of the complete run goes on only when it finds that server up
with a known identity, and then keeps it stopped until the run ends. So this watcher only chooses WHEN to call the launcher: at the
moment a window says its pilot has ended («piloto_terminou» in the window's own log), or when no window is alive and the server is up.
The launcher takes about a minute of checks before it takes the server; if the next window opens first, the launcher refuses by
itself, touching nothing, and the watcher waits for the next end. It touches no process and writes nothing outside this folder: it
reads the windows' logs, the list of processes and the port, and starts rodada_completa_v417.py.
usage: python -B -X utf8 vigia_da_gpu_v417.py [--horas N]
exit: 0 the run started; 3 the launcher refused for another reason (read VIGIA_DA_GPU_v417.log); 4 the time ran out."""
import datetime
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import psutil

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
PIL = Path(r"C:\IALD\Artigo\Treinamento_IALD_Nativa\piloto")
LANC = HERE / "rodada_completa_v417.py"
REV = HERE / "REVISAO_APROVADA_v417.json"
LOGL = HERE / "rodada_v417_lancador.log"
LOGV = HERE / "VIGIA_DA_GPU_v417.log"
HORAS = float(sys.argv[sys.argv.index("--horas") + 1]) if "--horas" in sys.argv else 10.0
PASSAGEIRAS = ("could not observe its identity at the port", "port 8081 is unreadable", "server state unreadable",
               "the native server could not be stopped by the identity observed", "the server did not stop")


def diz(evento, **campos):
    linha = json.dumps(dict({"quando": datetime.datetime.now().isoformat(timespec="seconds"), "evento": evento}, **campos), ensure_ascii=False)
    with open(LOGV, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(linha + "\n")
    print(linha, flush=True)


def janela_mais_nova():
    xs = [p for p in PIL.glob("*/janela_*.log")]
    return max(xs, key=lambda p: p.stat().st_mtime) if xs else None


def eventos(p):
    try:
        return re.findall(r'"event": "([a-z_]+)"', p.read_bytes().decode("utf-8", "replace"))
    except OSError:
        return []


def piloto_vivo():
    for pr in psutil.process_iter(["cmdline"]):
        c = " ".join(pr.info.get("cmdline") or [])
        if "Treinamento_IALD_Nativa" in c and ("window.py" in c or "train.py" in c):
            return True
    return False


def nativa_no_ar():
    try:
        return any(c.laddr and c.laddr.port == 8081 and c.status == psutil.CONN_LISTEN for c in psutil.net_connections(kind="tcp"))
    except Exception:   # noqa: BLE001
        return False


def tenta(motivo):
    """One call of the launcher (the caller exits with 30 once it has detached); then its own log says what happened."""
    antes = LOGL.stat().st_size if LOGL.is_file() else 0
    r = subprocess.run([sys.executable, "-X", "utf8", str(LANC), "--revisao", str(REV)], cwd=str(HERE), stdin=subprocess.DEVNULL,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    diz("lancador_chamado", motivo=motivo, rc_do_chamador=r.returncode)
    fim = time.monotonic() + 600
    while time.monotonic() < fim:
        novo = LOGL.read_bytes()[antes:].decode("utf-8", "replace") if LOGL.is_file() else ""
        m = re.search(r"run ([0-9a-f]{32}) started pid=(\d+)[^\n]*", novo)
        if m:
            diz("RODADA_INICIADA", linha=m.group(0)[:200])
            return "INICIADA", m.group(0)
        m = re.search(r"REFUSED: ([^\n]*)", novo)
        if m:
            diz("lancador_recusou", porque=m.group(1)[:300])
            return "RECUSOU", m.group(1)
        time.sleep(1)
    diz("lancador_sem_resposta_em_600_s")
    return "SEM_RESPOSTA", ""


assert LANC.is_file() and REV.is_file()
diz("vigia_iniciado", horas=HORAS, janela=str(janela_mais_nova()))
limite = time.monotonic() + HORAS * 3600
tentadas, ultima_livre = set(), 0.0
while time.monotonic() < limite:
    j = janela_mais_nova()
    ev = eventos(j) if j else []
    chave = str(j) if j else ""
    motivo = None
    if j and "piloto_terminou" in ev and chave not in tentadas:
        tentadas.add(chave)
        motivo = "a janela %s\\%s disse que o piloto terminou" % (j.parent.name, j.name)
    elif not piloto_vivo() and nativa_no_ar() and time.monotonic() - ultima_livre > 300:
        ultima_livre = time.monotonic()
        motivo = "nenhuma janela de treino viva e a nativa no ar"
    if motivo:
        res, txt = tenta(motivo)
        if res == "INICIADA":
            sys.exit(0)
        if res == "RECUSOU" and not any(s in txt for s in PASSAGEIRAS):
            diz("recusa_de_outro_tipo__o_vigia_para", porque=txt[:300])
            sys.exit(3)
        if res == "SEM_RESPOSTA":
            sys.exit(3)
    time.sleep(0.5)
diz("tempo_esgotado")
sys.exit(4)
