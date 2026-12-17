"""Grava a fala do operador por bytes e a decisão BN_DISPENSADO_v418.json (17/12/2026, claude-site-custodia).

A fala chegou nesta sessão às ~06:1x de 17/12/2026, em resposta à pergunta da custódia (publicar a v418 sem esperar a Bancada).
Nada sobrescreve: se o arquivo já existe com outros bytes, recusa.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
FALA = "Pode publicar sem a bancada"
VERB = CEN / "work" / "cunhagens_13out" / "OPERADOR_17dez_pode_publicar_sem_a_bancada_verbatim.txt"
DEC = CEN / "work" / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v418.json"
HANDOFF = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v418_CUSTODIA.md")


def gravar_novo(p, b):
    if p.exists():
        if p.read_bytes() == b:
            print("ja existe, igual:", p.name)
            return
        raise SystemExit("RECUSA: %s existe com outros bytes" % p)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    print("gravado:", p, len(b), hashlib.sha256(b).hexdigest()[:16])


def main():
    vb = FALA.encode("utf-8")
    gravar_novo(VERB, vb)
    vsha = hashlib.sha256(VERB.read_bytes()).hexdigest()
    hsha = hashlib.sha256(HANDOFF.read_bytes()).hexdigest()
    d = {
        "schema": "iald.custodia.bn_dispensado/v1",
        "versao": "v418",
        "quando": "2026-12-17",
        "quem": "claude-site-custodia",
        "ordem": "work/cunhagens_13out/" + VERB.name,
        "ordem_sha256": vsha,
        "o_que": "O elo B(n) da v418 NÃO RODOU (HANDOFF_v418_CUSTODIA.md, sha16 %s). Palavra do operador, por bytes: «%s». "
                 "Os três recibos (aplicação, parada, religamento) não existem; nenhum recibo é fabricado. A custódia não liga, não para "
                 "e não aplica nada na Bancada; a passagem da Bancada para a v418 é do executor (o Codex), depois da publicação." % (hsha[:16], FALA),
        "em_resposta_a": "Pergunta da custódia (claude-site-custodia) ao operador, nesta sessão, em 17/12/2026: publicar a v418 (repositório, "
                         "site e Central) sem esperar a Bancada, deixando a passagem dela para o Codex depois da publicação, como na v417. "
                         "A redação da pergunta é da custódia; a resposta é a fala dele, acima.",
        "alcance": "Só a v418. A guarda do B(n) segue para toda outra versão.",
    }
    gravar_novo(DEC, (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
