# -*- coding: utf-8 -*-
"""Errata da atribuicao da definicao de prova: Mapa, ACOM e fila. Nada publico. claude-site-custodia, 22/11/2026."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PY = r"C:\Python314\python.exe"
CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
FILA = r"C:\Users\rotol\.claude\projects\c--IALD-Central-de-Patentes\memory\fila\memoria.py"
AD = W / "PARECER_IDENTIDADE_v413_22nov_ADENDO_01_atribuicao.md"


def roda(args, entrada=None):
    r = subprocess.run(args, input=entrada, capture_output=True, timeout=600)
    if r.returncode != 0:
        sys.exit("falhou (%d): %s" % (r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace")[-900:]))
    return r.stdout.decode("utf-8", "replace")


def sessao(req):
    d = json.loads(roda([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], json.dumps(req, ensure_ascii=False).encode("utf-8")))
    return d.get("result", d)


def novo(nome, texto):
    p = W / nome
    b = texto.encode("utf-8")
    if p.exists() and p.read_bytes() != b:
        sys.exit("ja existe com outros bytes: %s" % p)
    p.write_bytes(b)
    return p


g = sessao({"operation": "get", "reference": str(REF)})
if g["revision"] != 14:
    sys.exit("revisao inesperada %s: conciliar antes" % g["revision"])
TXT = ("Errata da custodia, em nome proprio: a fala do operador de 09/09/2026 e «lastro de suficiência». Os acrescimos «e verificável», «obtém o mesmo lastro» "
       "e, em 07/10, «roda em qualquer máquina» sao redacao desta sessao; os dois primeiros foram as superficies publicas como definicao dele. "
       "Nao ha ocorrencia no um.py selado. A correcao publica espera a palavra dele.")
jf = novo("rota_errata_atribuicao_22nov.json", json.dumps(
    {"tipo": "ERRATA", "rota_id": "interface_um.ponte_modo_completo_22nov", "corrige": 2257, "estatuto": "REAL",
     "titulo": "a definicao de prova: o que e da fala e o que a custodia acrescentou", "nota": TXT, "artefatos": [str(AD)]}, ensure_ascii=False, indent=1))
print("mapa:", " ".join(roda([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"]).split())[:200])
mud = {"records": [{"id": "publico.errata_atribuicao_definicao_de_prova", "kind": "fact", "statute": "REAL", "text": TXT,
                    "sources": [{"kind": "artifact", "ref": str(AD), "sha256": hashlib.sha256(AD.read_bytes()).hexdigest()}]}],
       "flow": {"phase": g["p"]["phase"], "handles": g["p"].get("handles", []),
                "next_action": ("Aguardar o operador nesta sessao: creditacao no site; frases de reproducao com a atribuicao corrigida (adendo 01); arabe; "
                                "instalador novo. Nada enfileirar, subir nem editar antes.")}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "publico-errata-atribuicao-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes": mud})
print("ACOM: %s -> %s" % (g["revision"], t.get("revision")))
d = novo("texto_deposito_atribuicao_22nov.md", "A definicao de prova do operador e o acrescimo da custodia (errata, 22/11/2026)\n\n" + TXT + "\n")
print("fila:", " ".join(roda([PY, "-B", "-X", "utf8", FILA, "depositar", "--quem", "claude-site", "--tipo", "feedback", "--estatuto", "REAL",
                              "--alvo", "regua-prova-vs-juizo.md", "--texto-arquivo", str(d), "--slug", "errata-atribuicao-definicao-de-prova",
                              "--fonte", str(AD)]).split())[:200])
print("adendo", hashlib.sha256(AD.read_bytes()).hexdigest()[:16])
