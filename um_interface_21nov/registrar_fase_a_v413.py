# -*- coding: utf-8 -*-
"""Rota no Mapa e transição ACOM: a Interface do Um, fase A (Codex, revisada) e a nuvem de hashes publicada (custódia). 21/11/2026."""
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
TB = Path(r"C:\IALD\Artigo\the_boundary")
ATOR = {"id": "claude-site-custodia", "kind": "agent"}
art = lambda p: {"kind": "artifact", "ref": str(p), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()}
fala = lambda p: {"kind": "operator", "ref": str(p), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()}
V1 = W / "OPERADOR_21nov_a_interface_do_um_democratizar_a_tgl_verbatim.txt"
V2 = W / "OPERADOR_21nov_decisoes_da_interface_do_um_verbatim.txt"
MAN = TB / "MANIFESTO_DE_CONFERENCIA_v413.json"
PROD = CEN / "tools" / "custodia_g1" / "manifesto_conferencia.py"

rota = {"tipo": "ROTA", "rota_id": "interface_um.fase_a_e_nuvem_de_hashes_21nov", "dominio": "INFRAESTRUTURA",
        "titulo": "a Interface do Um: fase A pelo Codex (motor v413 pelo selo, conferência, medida da máquina, segurança) e a nuvem de hashes da custódia",
        "pergunta": "a interface pode materializar o um.py para qualquer pessoa, nos três degraus, ligada à cadeia de custódia?",
        "dados": ["C:\\IALD\\um_interface (git local, base 57cb70f)", "o selo v413", "o the_boundary", "o registro Zenodo 24417552"],
        "metodo": ("ordem 001 ao Codex pela fila da conversa 01a1bc71 (gpt-6.2-sol, xhigh); revisão independente da custódia por script (pinos do motor, "
                   "caminhos, token, sintaxe, hash do exe); produtor do manifesto de conferência na G1 (custodia_g1/manifesto_conferencia.py); "
                   "publicação do sidecar ACOM e do manifesto no the_boundary em dois commits; conferência de fora (Zenodo -> selo -> artefatos)"),
        "resultado": ("fase A aprovada (commits f1741a6..ea35cd1; verify 92/92 e baterias de sessão, fase A e nativa pelo Codex); the_boundary 40e5b888 "
                      "(sidecar) e 3fbbd2a2 (manifesto, 14 artefatos pinados); de fora: md5 do selo no Zenodo confere; selo, sidecar e pilar pelas URLs conferem"),
        "veredito": "FASE_A_APROVADA__NUVEM_DE_HASHES_NO_AR_v413", "estatuto": "REAL", "status": "EXAMINADA", "olhou_dados": False,
        "defeito": ("o um.py v413 não roda etapas separadas (proposta à gerência); a geração do manifesto ainda não está ligada à esteira para as "
                    "próximas versões; a conversa (fase C) e a versão web (fase B, ordem 002 em curso) faltam; a rodada completa por uma instalação limpa segue pendente"),
        "nao_refazer": "o manifesto se gera por custodia_g1.manifesto_conferencia (não confundir com custodia_g1/conferencia.py, o C15)",
        "proximo_passo": "ligar a geração do manifesto e a cópia do sidecar à G1; revisar a entrega 002 (web) do Codex",
        "onde": str(T), "artefatos": [str(T / "001_CUSTODIA.md"), str(T / "001_CODEX.md"), str(PROD), str(MAN)],
        "refs": ["custodia.v413"], "nota": "o código da interface é do Codex sob ordem da custódia (decisão do operador de 21/11)"}
jf = W / "rota_fase_a_v413.json"
jf.write_text(json.dumps(rota, ensure_ascii=False, indent=1), encoding="utf-8")
r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MAPA_DE_ROTAS\rotas.py", "registrar", str(jf), "--quem", "claude-site-custodia"], capture_output=True, timeout=300)
print("rota rc", r.returncode, r.stdout.decode("utf-8", "replace").strip()[-160:])


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    if r.returncode != 0:
        sys.exit("session_memory falhou: %s" % r.stdout.decode("utf-8", "replace")[-800:])
    d = json.loads(r.stdout.decode("utf-8"))
    return d.get("result", d)


g = sessao({"operation": "get", "reference": str(REF)})
mud = {"records": [{"id": "interface_um.fase_a", "kind": "fact", "statute": "REAL",
                    "text": ("21/11/2026: a Interface do Um (C:\\IALD\\um_interface) passou a ser construída pelo Codex sob ordem da custódia, na conversa "
                             "01a1bc71 pela fila do app (gpt-6.2-sol, xhigh), por decisão do operador. Ordem 001 (fase A) entregue e aprovada pela revisão "
                             "independente da custódia: motor v413 pelos pinos do selo, consumidor do manifesto de conferência, medida da máquina com quatro "
                             "estados por etapa, consertos de segurança. A custódia publicou no the_boundary a segunda testemunha ACOM (40e5b888) e o "
                             "MANIFESTO_DE_CONFERENCIA_v413.json (3fbbd2a2), conferido de fora pela âncora do Zenodo. Ordem 002 (versão web) em curso. "
                             "Pendentes: ligar o manifesto à esteira; a execução por etapa no um.py (gerência); fase C (recibo e IALD nativa); "
                             "distribuição pelo GitHub Releases; a assinatura de código (compra do operador)."),
                    "sources": [fala(V1), fala(V2), art(T / "001_CODEX.md"), art(MAN), art(PROD)]}],
       "flow": {"phase": "Interface do Um: fase A aprovada; nuvem de hashes v413 no ar; ordem 002 (web) com o Codex",
                "next_action": "Revisar a entrega 002 do Codex (TUNEL\\002_CODEX.md); ligar o manifesto de conferência e o sidecar à G1.",
                "handles": list(g["p"].get("handles", []))}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": g["revision"], "event_id": "interface-um-fase-a-21nov",
            "actor": ATOR, "changes": mud})
print("ACOM revisão %s -> %s" % (g["revision"], t.get("revision")))
