# -*- coding: utf-8 -*-
r"""Registra na memória ACOM da custódia a ordem do operador de 16/12/2026 (v418 rodando; ao chegar o handoff, atualizar tudo) e a vigia
armada. Só acréscimo; a revisão esperada é lida; os handles são preservados."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PY = r"C:\Python314\python.exe"
REF = Path(r"C:\IALD\MEMORIA_IALD\sessions\custodia_v417_702baa7a.json")
ORDEM = Path(r"C:\IALD\Central de Patentes\work\cunhagens_13out\OPERADOR_16dez_estamos_rodando_a_v418_assim_que_o_handoff_chegar_atualize_tudo_curta_depois_completa_verbatim.txt")
ATOR = {"id": "claude-site-custodia", "kind": "agent"}


def sessao(req):
    r = subprocess.run([PY, "-X", "utf8", r"C:\IALD\MEMORIA_IALD\session_memory.py"], input=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                       capture_output=True, timeout=300)
    out = r.stdout.decode("utf-8", "replace")
    if r.returncode != 0:
        sys.exit("session_memory %s falhou (rc %d): %s" % (req["operation"], r.returncode, out[-1500:]))
    d = json.loads(out)
    if d.get("ok") is False:
        sys.exit("session_memory %s recusou: %s" % (req["operation"], out[-1500:]))
    return d.get("result", d)


h = hashlib.sha256(ORDEM.read_bytes()).hexdigest()
g = sessao({"operation": "get", "reference": str(REF)})
rev, p = g["revision"], (g.get("p") or {})
na = p.get("next_action", "")
assert "FILMES DO UM" in na
novo = ("V418 (ordem do operador de 16/12/2026, por bytes: %s, sha16 %s): a v418 está rodando (a curta, depois a completa); ao chegar o handoff, "
        "atualizar tudo. A custódia começa sozinha quando o Nós tiver as três marcas (selo v418 com o um.py batendo, bloco «v418 SELADA» no diário da "
        "linhagem, HANDOFF_v418_CUSTODIA.md e rodada_v418_stdout.txt): custodiar.py planejar --versao v418 --seco, executar supervisionado, depois "
        "--publicar; no caminho, os itens da v418 abaixo (avisar o Codex depois do E12B com o DOI; o quadro.py remendado no commit de ferramentas; "
        "com a gerência, a /um/ e o serviço da Bancada). Vigia das três marcas e do canal: laço de 2 min nesta sessão (refazer se a sessão "
        "reiniciar). Os filmes do Um NÃO entram nessa ordem: seguem esperando a palavra do operador. " % (ORDEM, h[:16])) + na
mud = {"records": [{"id": "custodia.ordem_v418_handoff_16dez", "kind": "decision", "statute": "INPUT",
                    "text": ("16/12/2026: o operador escreveu a esta sessão «Estamos rodando a v418 / Assim que o Handoff chegar pra vc atualize tudo; deve chegar "
                             "daqui umas 5 horas porque vai rodar a curta depois a completa». A custódia armou a vigia das três marcas da v418 e do canal com o "
                             "Codex. A ordem cobre a custódia da v418; não é a palavra pedida para subir os filmes do Um."),
                    "sources": [{"kind": "artifact", "ref": str(ORDEM), "sha256": h}]}],
       "flow": {"phase": "v418 em obra no Nós (rodada lançada em 16/12); custódia da v417 fechada (C17C)", "next_action": novo,
                "handles": list(p.get("handles", []))}}
t = sessao({"operation": "transition", "reference": str(REF), "expected_revision": rev, "event_id": "custodia-ordem-v418-handoff-16dez", "actor": ATOR, "changes": mud})
print("ACOM revisão %s -> %s | event_hash %s" % (rev, t.get("revision"), str(t.get("event_hash"))[:16]))
