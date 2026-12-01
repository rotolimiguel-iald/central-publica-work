# -*- coding: utf-8 -*-
"""A revisao da 010 (HEAD 2256cf2): testes guardados, rota no Mapa e transicao ACOM. claude-site-custodia, 22/11/2026."""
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
SCR = Path(r"C:\Users\rotol\AppData\Local\Temp\claude\b4ca26c934d2167f\f50b1d05-8292-4283-87ca-6534734053b5\scratchpad")
testes = []
for n in ("teste_008.mjs", "teste_010.py"):
    d = W / ("custodia_" + n)
    d.write_bytes((SCR / n).read_bytes())
    testes.append(d)
RES = ("A ponte do modo completo da Interface do Um (ordens 008 e 010, HEAD 2256cf2) passou na revisao independente da custodia: 33 de 33 e 22 de 22 "
       "testes proprios (caminhos protegidos na ponte e no host, copia fisica, limpeza que nao atravessa juncao, identidade campo a campo, ambiente "
       "fechado, cancelamento, rc do filho preservado com a telemetria travada; controle em c8ad2b8 reproduz o rc trocado). Nenhum motor lancado, "
       "nada publicado, edicao web no ar inalterada.")
PEND = ("Antes de qualquer instalador: o espaco em disco das copias contado antes de copiar; a retencao de 7 dias das copias; o prazo que inclui a "
        "copia; os caminhos internos em protected-run-roots.json; rotulos arabes novos em EN; o custo e o prazo de 5 s do PowerShell por conferencia "
        "de caminho (medido: cerca de 200 ms por chamada). Nao prova que a rodada completa funciona: isso e a rodada B, da gerencia.")
FONTES = [T / "008_CODEX.md", T / "010_CODEX.md"] + testes
rota = {"tipo": "ROTA", "rota_id": "interface_um.ponte_modo_completo_22nov", "dominio": "INFRAESTRUTURA",
        "titulo": "a ponte do modo completo da Interface do Um revista (008 e 010)",
        "pergunta": "a ponte pode lancar a rodada inteira sem escrever em raiz protegida, sem perder o rc e sem aceitar identidade divergente?",
        "dados": ["interface 182fbc4..2256cf2"], "metodo": "diff lido inteiro; testes proprios com controle no commit anterior; guarda privada",
        "resultado": RES, "veredito": "PONTE_REVISTA__PRONTA_PARA_A_RODADA_B__RODADA_NAO_EXECUTADA", "estatuto": "REAL", "status": "EXAMINADA",
        "olhou_dados": False, "defeito": PEND, "nao_refazer": "os testes estao em work\\um_interface_21nov\\custodia_teste_008.mjs e custodia_teste_010.py",
        "proximo_passo": "rodada B pela gerencia; depois a 009", "onde": str(T), "artefatos": [str(p) for p in FONTES],
        "refs": ["interface_um.pnp_no_ar_22nov"], "nota": "teste de engenharia; nao e teste da natureza"}
jf = W / "rota_ponte_modo_completo_22nov.json"
jf.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
print("rota rc", r.returncode, r.stdout.decode("utf-8", "replace")[:200].replace("\n", " "))


def sessao(req):
    p = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    if p.returncode != 0:
        sys.exit("session_memory falhou: %s" % p.stdout.decode("utf-8", "replace")[-600:])
    d = json.loads(p.stdout.decode("utf-8"))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
handles = []
for h in g["p"].get("handles", []):
    if h["id"] == "codex-interface-ordem-010":
        h = dict(h, status="completed", no_repeat=True, resultado="b90d576 e 2256cf2, revistos")
    handles.append(h)
mud = {"records": [{"id": "interface_um.revisao_010", "kind": "fact", "statute": "REAL", "text": RES + " " + PEND,
                    "sources": [{"kind": "artifact", "ref": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in FONTES]}],
       "flow": {"phase": "Interface do Um: P = nP no ar; ponte do modo completo revista (2256cf2)",
                "next_action": ("A largada da rodada B e da gerencia. Perguntas abertas ao operador: creditacao no site, notas do release, publicar o "
                                "arabe, instalador novo. A 009 depois da rodada, ou antes se a gerencia liberar a arvore."),
                "handles": handles}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-revisao-010-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes": mud})
print("ACOM revisao %s -> %s" % (g["revision"], t.get("revision")))
