# -*- coding: utf-8 -*-
"""Transicao ACOM: o texto vigente do ponto 2, a espera do operador. Nada publico. claude-site-custodia, 22/11/2026."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
REF = CEN / "work" / "custodia_v413_preparo_20nov" / "SESSION_REFERENCE_claude-site-custodia.json"
T2 = CEN / "work" / "um_interface_21nov" / "TEXTOS_DO_PONTO_2_aguardam_o_operador_22nov.md"
R1 = CEN / "work" / "modo_completo_22nov" / "PROPOSTA_FRASE_PUBLICA_REPRODUCAO_R1.md"


def sessao(req):
    r = subprocess.run([r"C:\Python314\python.exe", "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"],
                       input=json.dumps(req, ensure_ascii=False).encode("utf-8"), capture_output=True, timeout=300)
    if r.returncode != 0:
        sys.exit("session_memory falhou: %s" % r.stdout.decode("utf-8", "replace")[-600:])
    d = json.loads(r.stdout.decode("utf-8"))
    return d.get("result", d)


sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(R1).startswith("1e768c624dbd5069"), "R1 mudou"
g = sessao({"operation": "get", "reference": str(REF)})
assert g["revision"] == 15, "revisao inesperada: conciliar"
mud = {"records": [{"id": "publico.textos_do_ponto_2_em_espera", "kind": "fact", "statute": "REAL",
                    "text": ("O texto vigente do ponto 2 (R1 da gerencia, frase do release e a escolha 2a/2b/2c sobre «e verificável») esta gravado e espera "
                             "a palavra do operador nesta sessao. Nada foi publicado."),
                    "sources": [{"kind": "artifact", "ref": str(p), "sha256": sha(p)} for p in (T2, R1)]}],
       "flow": {"phase": g["p"]["phase"], "handles": g["p"].get("handles", []),
                "next_action": ("Aguardar o operador nesta sessao: 1 creditacao; 2a/2b/2c pelos TEXTOS_DO_PONTO_2; 3 arabe; 4 instalador. "
                                "Nada enfileirar, subir nem editar antes.")}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": 15, "event_id": "publico-textos-ponto-2-22nov",
            "actor": {"id": "claude-site-custodia", "kind": "agent"}, "changes": mud})
print("ACOM 15 ->", t.get("revision"), "| textos", sha(T2)[:16])
