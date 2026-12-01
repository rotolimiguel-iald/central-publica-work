# -*- coding: utf-8 -*-
"""O canal desassistido da custódia com o Codex, pela FILA da conversa aberta no app (claude-site-custodia, 21/11/2026).
A conversa «Criar interface visual do um.py» (01a1bc71-…) está aberta no app do Codex (o `exec resume` acusou «already has an active
writer»), então a ordem entra por `codex queue --thread … --message …`; o app roda com o modelo da configuração (gpt-6.2-sol, xhigh).
Uso: fila_codex.py NNN [--horas H]  -> põe TUNEL\\NNN_CUSTODIA.md na fila (uma vez; nunca repete) e espera, só lendo o disco, pela entrega
TUNEL\\NNN_CODEX.md (ou C:\\IALD\\um_interface\\ENTREGAS\\NNN_CODEX.md, se o app não puder escrever no TUNEL), de minuto em minuto.
Sai 0 com a entrega; 5 no prazo; 1 se a fila recusar. Recibo em TUNEL\\NNN_RECIBO_FILA.json."""
import hashlib
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

THREAD = "01a1bc71-8e4d-7083-87a0-a010e0c3bc15"
CODEX = Path.home() / ".codex" / "plugins" / ".plugin-appserver" / "codex.exe"
W = Path(r"C:\IALD\Central de Patentes\work\um_interface_21nov")
T = W / "TUNEL"
ALT = Path(r"C:\IALD\um_interface\ENTREGAS")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


n = "%03d" % int(sys.argv[1])
horas = float(sys.argv[sys.argv.index("--horas") + 1]) if "--horas" in sys.argv else 12.0
ordem = T / ("%s_CUSTODIA.md" % n)
rec_p = T / ("%s_RECIBO_FILA.json" % n)
entregas = [T / ("%s_CODEX.md" % n), ALT / ("%s_CODEX.md" % n)]
if rec_p.is_file() and json.loads(rec_p.read_text(encoding="utf-8")).get("enfileirada"):
    print("a ordem %s já foi posta na fila (não se repete); só espero a entrega" % n)
    rec = json.loads(rec_p.read_text(encoding="utf-8"))
else:
    texto = ordem.read_text(encoding="utf-8")
    msg = ("ORDEM %s da custódia da Central (claude-site-custodia), gravada em %s (sha256 %s). Modelo: gpt-6.2-sol, modo máximo (xhigh). "
           "Cumpra-a e grave a entrega em %s; se não puder escrever lá, em %s.\n\n%s") % (n, ordem, sha(ordem), entregas[0], entregas[1], texto)
    if len(msg) > 30000:
        sys.exit("a mensagem passa de 30.000 caracteres: encurtar a ordem")
    r = subprocess.run([str(CODEX), "queue", "--thread", THREAD, "--message", msg], capture_output=True, timeout=300)
    rec = {"esquema": "iald.fila_codex/1", "ordem": str(ordem), "ordem_sha256": sha(ordem), "thread": THREAD,
           "enfileirada_em": datetime.now().astimezone().isoformat(timespec="seconds"), "rc": r.returncode, "enfileirada": r.returncode == 0,
           "saida": (r.stdout + r.stderr).decode("utf-8", "replace")[-1500:]}
    rec_p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print("fila: rc %d | %s" % (r.returncode, rec["saida"].strip()[-400:]))
    if r.returncode != 0:
        sys.exit(1)
t0 = time.time()
while True:
    achadas = [p for p in entregas if p.is_file()]
    if achadas:
        time.sleep(90)            # deixa o Codex terminar de gravar
        p = achadas[0]
        rec.update({"entrega": str(p), "entrega_sha256": sha(p), "entrega_em": datetime.now().astimezone().isoformat(timespec="seconds")})
        rec_p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        print("ENTREGA %s | %d B | sha16 %s" % (p, p.stat().st_size, rec["entrega_sha256"][:16]))
        sys.exit(0)
    if time.time() - t0 > horas * 3600:
        print("PRAZO: sem entrega da ordem %s em %.1f h" % (n, horas))
        sys.exit(5)
    time.sleep(60)
