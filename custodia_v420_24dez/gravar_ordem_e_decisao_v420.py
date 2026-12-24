# -*- coding: utf-8 -*-
"""Grava, por bytes, a ordem do operador para a custódia da v420 e a decisão do B(n) que dela decorre.

A ordem sai do registro humano da transcrição desta sessão, byte a byte (nada é digitado). Os dois arquivos são novos:
se já existirem, o script recusa. Escrita por temporário e troca; depois, a conferência que o G1 faz (_bn_dispensado).
Uso: python gravar_ordem_e_decisao_v420.py <transcrição.jsonl> <linha>"""
import hashlib
import json
import os
import sys
from pathlib import Path

CEN = Path("C:/IALD/Central de Patentes")
NOME_ORDEM = ("OPERADOR_24dez_logo_logo_chegara_a_versao_completa_420_publique_tudo_atualize_tudo_"
              "depois_eu_mando_o_zenodo_e_a_bancada_e_o_app_ficam_com_o_chatgpt_codex_verbatim.txt")
ORDEM_REL = "work/cunhagens_13out/" + NOME_ORDEM
DECISAO = CEN / "work" / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v420.json"
ALVO = "Logo, logo, chegar"


def fala(transcricao, linha):
    with open(transcricao, "rb") as f:
        for n, bruto in enumerate(f, 1):
            if n != linha:
                continue
            d = json.loads(bruto)
            if d.get("type") != "user" or (d.get("origin") or {}).get("kind") != "human":
                raise SystemExit("a linha %d não é registro humano" % linha)
            c = (d.get("message") or {}).get("content")
            textos = [c] if isinstance(c, str) else [b.get("text") for b in (c or []) if isinstance(b, dict) and b.get("type") == "text"]
            ts = [t for t in textos if isinstance(t, str) and t.startswith(ALVO)]
            if len(ts) != 1:
                raise SystemExit("a linha %d não traz um texto único da ordem (%d)" % (linha, len(ts)))
            return ts[0], d.get("timestamp")
    raise SystemExit("linha %d não encontrada" % linha)


def gravar_novo(p, dados):
    if p.exists():
        raise SystemExit("recusado: %s já existe" % p)
    tmp = p.with_name(p.name + ".tmp_gravacao")
    with open(tmp, "wb") as f:
        f.write(dados)
    if tmp.stat().st_size != len(dados):
        raise SystemExit("o temporário de %s não tem o tamanho esperado" % p.name)
    os.replace(tmp, p)


def main():
    texto, carimbo = fala(sys.argv[1], int(sys.argv[2]))
    b = texto.encode("utf-8")
    h = hashlib.sha256(b).hexdigest()
    po = CEN / ORDEM_REL
    gravar_novo(po, b)
    if hashlib.sha256(po.read_bytes()).hexdigest() != h:
        raise SystemExit("o arquivo da ordem não confere com a fala")
    d = {
        "schema": "iald.custodia.bn_dispensado/v1",
        "versao": "v420",
        "quando": "2026-12-24",
        "quem": "claude-site-custodia",
        "ordem": ORDEM_REL,
        "ordem_sha256": h,
        "o_que": ("Palavra do operador, por bytes: «%s». Pela fala, a custódia publica a v420 inteira sem esperar o elo B(n): a passagem "
                  "da Bancada e a do app para a v420 ficam com o Codex (o ChatGPT), e o depósito no Zenodo vem depois, enviado por ele. "
                  "A custódia não liga, não para e não aplica nada na Bancada nem no app, nem aciona o Codex para isso fora do aviso do "
                  "canal; nenhum recibo do B(n) é fabricado." % texto),
        "em_resposta_a": ("Mensagem do operador na sessão da custódia (claude-site-custodia), em 24/12/2026, às 06h50 de Brasília, "
                          "antes do selo da v420 (a rodada completa começou à 01h13). Não respondeu a uma pergunta da custódia: veio "
                          "depois do aviso dela sobre a correção do passo C19, que listava o que depende dele."),
        "conferencia_da_fala": ("Registro humano (type user, origin human) na transcrição da sessão da custódia "
                                "(f50b1d05-8292-4283-87ca-6534734053b5.jsonl), linha %s, carimbo %s; o arquivo da ordem foi gravado "
                                "pela custódia a partir desse registro, byte a byte, e conferido por script." % (sys.argv[2], carimbo)),
        "alcance": "Só a v420. A guarda do B(n) segue para toda outra versão.",
    }
    gravar_novo(DECISAO, (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    # a mesma conferência do G1 (espelho_pares._bn_dispensado)
    dd = json.loads(DECISAO.read_text(encoding="utf-8"))
    o = CEN / dd["ordem"]
    ok = dd.get("versao") == "v420" and o.is_file() and hashlib.sha256(o.read_bytes()).hexdigest() == dd.get("ordem_sha256")
    print(json.dumps({"ordem": str(po), "ordem_bytes": len(b), "ordem_sha256": h,
                      "decisao": str(DECISAO), "decisao_bytes": DECISAO.stat().st_size,
                      "decisao_sha256": hashlib.sha256(DECISAO.read_bytes()).hexdigest(),
                      "conferencia_do_g1": ok}, ensure_ascii=False, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
