# -*- coding: utf-8 -*-
"""Transicao ACOM: o operador autorizou publicar a edicao 005; a subida espera a ordem 006 e o acordo da gerencia. claude-site-custodia, 22/11/2026."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "um_interface_21nov"
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
VERB = W / "OPERADOR_22nov_publicar_agora_o_campo_p_np_e_o_seletor_verbatim.txt"
ORD = W / "TUNEL" / "006_CUSTODIA.md"
SITE = CEN / "tools" / "custodia_g1" / "site.py"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def sessao(req):
    r = subprocess.run([sys.executable, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"],
                       input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    if r.returncode != 0:
        sys.exit("session_memory falhou: %s" % r.stdout.decode("utf-8", "replace")[-600:])
    d = json.loads(r.stdout.decode("utf-8"))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
handles = list(g["p"].get("handles", []))
handles.append({"id": "codex-interface-ordem-006", "status": "queued", "ordem": str(ORD), "entrega_esperada": str(ORD.parent / "006_CODEX.md")})
txt = ("22/11/2026: o operador respondeu «Publicar agora» para a edicao web da ordem 005 (campo P = nP e seletor). NADA SUBIU ainda: a conferencia de "
       "antes da subida achou (C1) o marcador privado n. 28 num comentario de src\\pnp\\pnp-nucleo.js, fora das formas liberadas; (C2) pnp.html sem a "
       "ressalva quando lido sem JavaScript; (C3) os seis blocos dizendo conferido do que foi so relido. Ordem 006 ao Codex e acordo pedido a gerencia "
       "(central-de-patentes-45). Isencao nao ampliada. A G1 passou a rodar a guarda privada em site\\um no E17 e no E18, testada dos dois lados. "
       "Instalador 0.4.0 varrido depois de publicado: so dois falsos positivos (process.env; a senha errada do autoteste).")
mud = {"records": [{"id": "interface_um.publicacao_005_em_espera", "kind": "pending", "statute": "REAL", "text": txt,
                    "sources": [{"kind": "operator", "ref": str(VERB), "sha256": sha(VERB)}, {"kind": "artifact", "ref": str(ORD), "sha256": sha(ORD)},
                                {"kind": "tool", "ref": str(SITE), "sha256": sha(SITE)}]}],
       "flow": {"phase": "Interface do Um: publicacao da edicao 005 autorizada; espera ordem 006 e acordo da gerencia",
                "next_action": ("Com a entrega 006 e o de acordo: guarda privada, conferencia real e de navegador em dist-web; copiar para site\\um; "
                                "custodiar.py executar --versao v413 --publicar; conferir no ar; rota e deposito."),
                "handles": handles}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-publicacao-005-espera-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes": mud})
print("ACOM revisao %s -> %s" % (g["revision"], t.get("revision")))
