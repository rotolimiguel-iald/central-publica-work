# -*- coding: utf-8 -*-
r"""Monta TUNEL\010_CUSTODIA.md (008-R1): a minuta da gerencia + o furo da M3 achado pela custodia. Registra a transicao ACOM.
A fila recebe por fila_codex.py 10, a parte. claude-site-custodia, 22/11/2026."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
T = W / "TUNEL"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
MIN = CEN / "work" / "modo_completo_22nov" / "ORDEM_PONTE_R1_telemetria_para_o_Codex.md"
DST = T / "010_CUSTODIA.md"
m = MIN.read_bytes()
cab = r"""# ORDEM 010 da custódia ao Codex — 008-R1: a telemetria (gerência) e um furo da M3 (custódia)

De: a custódia (claude-site-custodia), 22/11/2026. Modelo: gpt-6.2-sol, modo máximo. A 008 (`c8ad2b8`) foi revista pela gerência e pela custódia:
aprovada no resto. São dois commits: **T**, a minuta da gerência, inteira no fim (`@MIN@`, sha256 `@SHA@`), e **P**, abaixo. O limite de
arquivos da minuta vale para o commit T; o commit P toca só `scripts/run-isolation.mjs`, `native/um_host.py` e o teste deles.

## P. A proteção de caminhos aceita três formas que chegam à raiz protegida [REAL, reproduzido pela custódia em c8ad2b8]

`physicalRunPath` aceitou, e as três chegam à própria pasta `C:\IALD\Site\tgl` (conferido por identidade de arquivo, só lendo):
1. `\\localhost\c$\IALD\Site\tgl`
2. `\\127.0.0.1\c$\IALD\Site\tgl`
3. `C:\IALD\Site.\tgl`: o Node não vê a pasta (ENOENT) e a aceita como saída nova; o Python, que roda o motor, resolve para `C:\IALD\Site\tgl`.

O conserto, fail-closed, igual na ponte e em `safe_work_directory` do host:
- só caminho absoluto em disco local com letra: recusar UNC, compartilhamento, caminho de dispositivo e unidade de rede;
- recusar segmento terminado em ponto ou espaço (fora `.` e `..` já resolvidos) e fluxo alternativo (`:` depois da unidade);
- comparar com as raízes protegidas também pela identidade do ancestral existente (volume e id do arquivo), não só pelo texto, para pegar
  apelido, nome curto e unidade substituída.

Testes (falham em c8ad2b8 e passam no commit P): as três formas nos dois lugares, com caixa trocada e com subpasta inexistente; e uma pasta
local comum segue aceita. Os testes só resolvem caminho: não criam, gravam nem apagam nada dentro das raízes protegidas.

## Entrega

`C:\IALD\Central de Patentes\work\um_interface_21nov\TUNEL\010_CODEX.md`, com os dois commits e os testes, gravada só depois de terminar tudo.
Não lançar o motor, não mudar piso, não parar serviço, não recompilar `dist-web` nem o executável, sem rede, sem push, sem publicar.

---

""".replace("@MIN@", str(MIN)).replace("@SHA@", hashlib.sha256(m).hexdigest())
assert not DST.exists(), "010 ja existe"
DST.write_bytes(cab.encode("utf-8") + m)
print("010 montada", DST.stat().st_size, "B")


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    if r.returncode != 0:
        sys.exit("session_memory falhou: %s" % r.stdout.decode("utf-8", "replace")[-600:])
    d = json.loads(r.stdout.decode("utf-8"))
    return d.get("result", d)


sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
g = sessao({"operation": "get", "reference": str(REF)})
handles = []
for h in g["p"].get("handles", []):
    if h["id"] == "codex-interface-ordem-008":
        h = dict(h, status="completed", no_repeat=True, resultado="c8ad2b8; revista: dois consertos na 010 (telemetria; caminhos protegidos)")
    handles.append(h)
handles.append({"id": "codex-interface-ordem-010", "status": "queued", "ordem": str(DST), "entrega_esperada": str(T / "010_CODEX.md")})
txt = ("22/11/2026: a 008 (c8ad2b8) revista pela custodia: 30 de 33 testes proprios passam; a protecao de caminhos aceita tres formas que chegam a "
       "C:\\IALD\\Site (dois compartilhamentos administrativos e o ponto no fim do nome). A gerencia achou que a telemetria pode trocar o rc do motor. "
       "Os dois vao na ordem 010 (008-R1). A rodada B nao larga antes; nada foi publicado.")
mud = {"records": [{"id": "interface_um.revisao_008", "kind": "fact", "statute": "REAL", "text": txt,
                    "sources": [{"kind": "artifact", "ref": str(p), "sha256": sha(p)} for p in (T / "008_CODEX.md", DST)]}],
       "flow": {"phase": "Interface do Um: P = nP no ar; 008 revista; 008-R1 (ordem 010) com o Codex",
                "next_action": ("Revisar 010 e passar o HEAD a gerencia (rodada B); a 009 depois; perguntas ao operador: creditacao no site, notas do "
                                "release, arabe, instalador novo."),
                "handles": handles}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-revisao-008-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes": mud})
print("ACOM revisao %s -> %s" % (g["revision"], t.get("revision")))
