# -*- coding: utf-8 -*-
"""O canal desassistido da custódia com o Codex para a Interface do Um (claude-site-custodia, 21/11/2026), por ordem do operador:
«vamos deixar o codex construir mas sob sua ordem, vc pode criar uma comunicação desassistida com o orquestrador de IA do codex e pedir
sempre para o modelo gpt 6.2 sol modo máximo» e «vamos usar essa sessão que já estava mexendo na interface do um.py … 01a1bc71-…».

Uso: canal_codex.py NNN  -> lê TUNEL\\NNN_CUSTODIA.md e o entrega à conversa 01a1bc71 pelo `codex exec resume`, sempre com o modelo
gpt-6.2-sol em raciocínio xhigh, sandbox de escrita restrita à pasta da interface e ao TUNEL. Grava: TUNEL\\NNN_codex_eventos.jsonl (os
eventos), TUNEL\\NNN_codex_ultima_mensagem.md (a última mensagem) e TUNEL\\NNN_RECIBO_CANAL.json (sha256 da ordem, código, tempos).
A entrega propriamente dita é o TUNEL\\NNN_CODEX.md que o Codex grava. Nada de credencial é lido; o canal não decide nada."""
import hashlib
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

THREAD = "01a1bc71-8e4d-7083-87a0-a010e0c3bc15"
MODELO, ESFORCO = "gpt-6.2-sol", "xhigh"
CODEX = Path.home() / ".codex" / "plugins" / ".plugin-appserver" / "codex.exe"
W = Path(r"C:\IALD\Central de Patentes\work\um_interface_21nov")
T = W / "TUNEL"
UI = Path(r"C:\IALD\um_interface")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


n = "%03d" % int(sys.argv[1])
ordem = T / ("%s_CUSTODIA.md" % n)
if not ordem.is_file():
    sys.exit("sem a ordem %s" % ordem)
if not CODEX.is_file():
    sys.exit("sem o executável do Codex em %s" % CODEX)
texto = ordem.read_text(encoding="utf-8")
prompt = ("A custódia da Central (claude-site-custodia) envia a ORDEM %s, gravada em %s (sha256 %s). O texto inteiro segue abaixo; cumpra-a "
          "e grave a entrega em %s.\n\n%s") % (n, ordem, sha(ordem), T / ("%s_CODEX.md" % n), texto)
raizes = json.dumps([str(UI), str(T)])
cmd = [str(CODEX), "exec", "resume", THREAD, "-m", MODELO, "-c", "model_reasoning_effort=\"%s\"" % ESFORCO,
       "-c", "sandbox_mode=\"workspace-write\"", "-c", "sandbox_workspace_write.writable_roots=%s" % raizes,
       "-c", "sandbox_workspace_write.network_access=false", "--json", "-o", str(T / ("%s_codex_ultima_mensagem.md" % n)), prompt]
if len(prompt) > 30000:
    sys.exit("a ordem passa de 30.000 caracteres (limite da linha de comando do Windows): encurtar")
rec = {"esquema": "iald.canal_codex/1", "ordem": str(ordem), "ordem_sha256": sha(ordem), "thread": THREAD, "modelo": MODELO, "esforco": ESFORCO,
       "inicio": datetime.now().astimezone().isoformat(timespec="seconds"), "cmd": cmd[:-1] + ["<prompt pelo stdin>"]}
(T / ("%s_RECIBO_CANAL.json" % n)).write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
t0 = time.time()
with open(T / ("%s_codex_eventos.jsonl" % n), "wb") as ev:
    r = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=ev, stderr=subprocess.PIPE, cwd=str(UI), timeout=6 * 3600)
rec.update({"fim": datetime.now().astimezone().isoformat(timespec="seconds"), "segundos": round(time.time() - t0), "rc": r.returncode,
            "stderr_fim": r.stderr.decode("utf-8", "replace")[-1500:],
            "entrega": str(T / ("%s_CODEX.md" % n)), "entrega_existe": (T / ("%s_CODEX.md" % n)).is_file()})
(T / ("%s_RECIBO_CANAL.json" % n)).write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
print("ORDEM %s | rc %d | %d s | entrega %s" % (n, r.returncode, rec["segundos"], "SIM" if rec["entrega_existe"] else "NÃO"))
um = T / ("%s_codex_ultima_mensagem.md" % n)
if um.is_file():
    print(um.read_text(encoding="utf-8", errors="replace")[-3000:])
else:
    print("stderr:", rec["stderr_fim"])
