# -*- coding: utf-8 -*-
"""O fecho da custódia da v413 (claude-site-custodia, 21/11/2026): a transição ACOM na referência de preparo e o depósito de lições na fila."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "custodia_v413_preparo_20nov"
REF = W / "SESSION_REFERENCE_claude-site-custodia.json"
RUNS = CEN / "work" / "custodia_G1" / "runs"
FIM = RUNS / "v413_20261121_100017" / "RELATORIO.json"
SITE = RUNS / "v413_20261121_092142" / "RELATORIO.json"
DEC = CEN / "work" / "custodia_G1" / "decisoes"
DEP = Path(r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\depositos\claude-site")
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
agora = datetime.now().astimezone()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def art(p):
    return {"kind": "artifact", "ref": str(p), "sha256": sha(p)}


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace")
    if r.returncode != 0:
        sys.exit("session_memory %s falhou (rc %d): %s" % (req["operation"], r.returncode, out[-1500:]))
    d = json.loads(out)
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
rev = g["revision"]
handles = list(g["p"].get("handles", []))
for k, res in (("20261121_092142", "E16 a E19 (o site com o L02, a368c63c); parou no C19 só na Torre (contrato do JEV defasado na medida das 09:00)"),
               ("20261121_100017", "C19, C20, C21 e C17C aplicados: a custódia da v413 fechou (código 5: só decisões do operador)")):
    rp = RUNS / ("v413_" + k) / "RELATORIO.json"
    handles.append({"id": "g1-executar-v413-" + k, "status": "completed" if k.endswith("100017") else "returned", "no_repeat": True,
                    "resultado": res, "recibo": str(rp), "recibo_sha256": sha(rp)})
mud = {"records": [
    {"id": "v413.custodia.fechada", "kind": "fact", "statute": "REAL",
     "text": ("21/11/2026 10:01: a G1 terminou a custódia da v413 (código 5). C19 (o Nós vivo e o quadro do organismo) passou depois que o app chegou à v413 "
              "(C20 e C21 APLICADO; jev_control_v413.json em canonical_releases\\v413_86f37dbfebd2c9ea) e que a gerência regerou a Torre IALD (09:48; a "
              "custódia só rodou torre.py medir às 09:43); ACOM t3 na referência custodia_v413_c2e67bf2.json. Ao lado: o L02 publicado no the_boundary "
              "(a368c63c; a fala do operador por bytes, sha256 e9f0db8f…, rota 2224) e o site subido de novo. Decisões abertas do operador: a Bancada "
              "fora do ar às 10:01 (URLError na porta 18777; às 04:15 servia a v413 em modo normal) — ligar e religar é da gerência; as pendências do "
              "handoff (ratificação; os [OPEN]); três itens antigos de iald.ia.br (llms, sitemap, robots com 404)."),
     "sources": [art(FIM), art(SITE)]}],
    "flow": {"phase": "v413: custódia FECHADA (código 5: só decisões do operador)",
             "next_action": "Nenhuma da custódia na v413. A próxima versão segue o mesmo handoff de entrega (work\\custodia_v413_preparo_20nov).",
             "handles": handles}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev, "event_id": "custodia-v413-fechada-21nov", "actor": ATOR, "changes": mud})
print("ACOM revisão %s -> %s | event_hash %s" % (rev, t.get("revision"), str(t.get("event_hash"))[:16]))

fontes = [FIM, SITE, DEC / "TERMO_PRIVADO_ISENTO_v413.json", DEC / "FONTES_NAO_PUBLICADAS_v413.json", W / "vigia_entrega_v413.py", W / "vigia_app_v413.py",
          W / "vigia_torre_v413.py"]
cab = ("---\nquem: claude-site\ncasa: Central de Patentes\ntipo: project\nestatuto: REAL\nalvo_sugerido: novo:licoes-custodia-v413-21nov (e a linha das "
       "lições no MEMORY.md, ao lado das da v411)\ndepositado_em: %s\nfontes:\n%s\n---\n") % (agora.isoformat(timespec="seconds"),
                                                                                         "\n".join("  - %s  sha256:%s" % (p, sha(p)) for p in fontes))
corpo = """## Custódia v413 (21/11/2026): FECHADA às 10:01 (código 5), na ordem do operador de 20/11

**O caminho:** a gerência gravou a ENTREGA às 04:07; a custódia começou às 04:12. Seis rodadas da G1: E03 parou (guarda privada); C13 esperou o snapshot do C5 (29 min); C19 esperou a release do app; o DOI do Zenodo (33d68ee8) e o L02 (a368c63c) subiram o site de novo; C19 esperou a Torre; às 10:01, C19, C20, C21 e C17C passaram. Espelho ca295d55 → 33d68ee8 → a368c63c; Central a8c333f2; conferência final 13/13; Central pública com 22 itens, nenhum defasado.

**Lições [REAL]:**
1. **A guarda privada da cadeia tem de correr sobre os mesmos pares que a G1 publica.** A conferência da gerência cobriu os 56 pares da fase pós e deixou fora os documentos DECLARADOS (a árvore da prova); a E03 achou o nome liberado num literal fora da lista. Resolvido com um adendo de um literal exato (com o sha16 do módulo) e registrado pela gerência para a v414.
2. **O insumo h0dn da v410 para a E03 em toda versão** (v410–v413): fica fora do espelho por decisão gravada a cada versão (régua, item 8). Sugestão à gerência para a v414: deixar de pinar o insumo, ou pinar uma cópia sem a linha 997.
3. **Esperar sem gastar modelo funciona:** três vigias só de leitura (a entrega, o app, a Torre) acordaram a sessão só quando havia o que fazer; a trava por versão da G1 barrou o vigia do app quando outra rodada estava em curso (código 10), como devia.
4. **A medida da Torre é um instantâneo:** o quadro do organismo lê a MEDIDA_ULTIMA da Torre, não as fontes; depois que o app gera o contrato do JEV, a Torre precisa de `torre.py gerar` (contrato pinado) — ato da gerência; `medir` só refaz a medida.
5. **Os vigias vivem na sessão:** o do app parou quando a sessão anterior fechou e teve de ser rearmado.
6. **Atribuição só por bytes:** a mensagem do commit a368c63c diz que a fala do L02 não estava em bytes; a gerência a gravou depois (sha256 e9f0db8f…); a correção foi ao lado, no Mapa (seq 2224), sem reescrever o histórico.

**Aberto, fora da custódia:** a Bancada fora do ar às 10:01 (porta 18777 recusa; às 04:15 servia a v413 em modo normal) — da gerência; três itens antigos de iald.ia.br (llms, sitemap, robots com 404) — do operador.
<!-- custodia:v413:licoes -->
"""
p = DEP / ("%s_licoes_custodia_v413.md" % agora.strftime("%Y%m%d_%H%M%S"))
b = (cab + "\n" + corpo).encode("utf-8")
tmp = p.with_suffix(".md.tmp")
tmp.write_bytes(b)
assert tmp.stat().st_size == len(b)
tmp.replace(p)
print("depositado", p.name, len(b), "B, sha16", sha(p)[:16])
