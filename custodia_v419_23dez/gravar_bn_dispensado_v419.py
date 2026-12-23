# -*- coding: utf-8 -*-
r"""Grava a fala do operador por bytes e a decisão BN_DISPENSADO_v419.json (claude-site-custodia; molde: work\custodia_v418_17dez\gravar_bn_dispensado_v418.py).

Uso, só depois que a resposta dele chegar a esta sessão:
    python gravar_bn_dispensado_v419.py --fala-arquivo <arquivo com a fala dele, exatamente como chegou> --slug <slug curto da fala> --alcance so_v419|proximas
    (sem --gravar: só mostra; com --gravar: escreve a fala em work\cunhagens_13out\OPERADOR_23dez_<slug>_verbatim.txt e a decisão)
O alcance é o que a fala dele disser: «so_v419» (como na v418) ou «proximas» (a v419 e as seguintes, até outra decisão dele). Nada sobrescreve."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
DEC = CEN / "work" / "custodia_G1" / "decisoes" / "BN_DISPENSADO_v419.json"
HANDOFF = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v419_CUSTODIA.md")
PERGUNTA_ORIGINAL_NAO_USADA = ("Pergunta da custódia (claude-site-custodia) ao operador, nesta sessão, em 23/12/2026, duas vezes (11h16 e 12h50, hora de Brasília, "
            "lidas da transcrição): “Posso publicar a v419 sem esperar a Bancada, como nas três anteriores? Se quiser, diga que vale também para as "
            "próximas versões, e eu deixo de perguntar.” e “Posso publicar a v419 sem esperar a Bancada, como nas três versões anteriores? Se quiser, a "
            "resposta vale também para as próximas versões, e eu deixo de perguntar.” A redação da pergunta é da custódia; a resposta é a fala dele, acima.")
# AO LADO (23/12/2026 14h45, claude-site-custodia): a resposta não chegou a esta sessão; chegou à da gerência c1, que leu a partitura
# ao operador. A ordem dos fatos, com as horas lidas das duas transcrições por script (scratchpad horas_da_pergunta_bn.py e
# conferir_fala_na_c1.py): a custódia perguntou aqui quatro vezes; a c1 leu a partitura lá; ele respondeu lá, num registro humano.
PERGUNTA = ("Pergunta da custódia (claude-site-custodia) ao operador, na sessão dela, em 23/12/2026, quatro vezes (11h16, 12h50, 13h13 e 13h25, hora "
            "de Brasília, lidas da transcrição): publicar a v419 (o repositório the_boundary, o site e a Central) sem esperar a Bancada, como nas versões "
            "anteriores, com a opção de a resposta valer também para as próximas. A gerência c1 leu-lhe a partitura na sessão dela às 13h26 (o que é o "
            "B(n), por que não rodou na v419, o que a decisão muda, o precedente das cinco versões; relato por bytes em "
            "work/cadeia_de_selo/v419/RELATO_DA_GERENCIA_AO_OPERADOR_SOBRE_O_BN_23dez.txt, sha256 "
            "96c2ffbf2a8811f2f4c6e6ff2d769688d5af889e557c59d0a71e4e58846e20c8), e ele respondeu lá, às 14h37, com a fala acima. A redação da "
            "pergunta é da custódia e a do relato é da c1; a resposta é a fala dele.")
CONFERENCIA = ("Registro humano (type user, origin human) na transcrição da sessão da gerência c1 (6da8f00d-d44f-4888-a88d-fc9f73eead3d.jsonl), "
               "linha 315731, carimbo 2026-12-23T17:37:02.161Z (14h37 de Brasília), logo depois do relato da c1 (linha 315728, carimbo "
               "2026-12-23T16:26:03.448Z); conferido pela custódia por script. O texto do registro é igual, byte a byte, ao arquivo da ordem, "
               "que a c1 gravou na sessão dela; a custódia não o regravou.")
BANCADA = ("Pela fala, a passagem da Bancada para a v419 vem depois da publicação, e é ele quem a envia; a custódia não liga, não para e não "
           "aplica nada na Bancada, nem aciona o Codex.")
ALCANCE = {"so_v419": "Só a v419. A guarda do B(n) segue para toda outra versão.",
           "proximas": ("A v419 e as versões seguintes, até outra decisão dele: em cada versão sem B(n), a custódia grava BN_DISPENSADO_vNNN.json citando "
                        "esta fala por sha256, e a guarda do B(n) (espelho_pares._bn_dispensado) segue conferindo o arquivo e a ordem.")}


def gravar_novo(p, b):
    if p.exists():
        if p.read_bytes() == b:
            print("já existe, igual:", p.name)
            return
        raise SystemExit("RECUSA: %s existe com outros bytes" % p)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    print("gravado:", p, len(b), hashlib.sha256(b).hexdigest()[:16])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fala-arquivo", required=True)
    ap.add_argument("--slug", required=True)
    ap.add_argument("--alcance", required=True, choices=sorted(ALCANCE))
    ap.add_argument("--gravar", action="store_true")
    a = ap.parse_args()
    fb = Path(a.fala_arquivo).read_bytes()
    fala = fb.decode("utf-8")
    if not fala.strip():
        raise SystemExit("PARAR: fala vazia")
    verb = CEN / "work" / "cunhagens_13out" / ("OPERADOR_23dez_%s_verbatim.txt" % a.slug)
    hsha = hashlib.sha256(HANDOFF.read_bytes()).hexdigest()
    d = {
        "schema": "iald.custodia.bn_dispensado/v1",
        "versao": "v419",
        "quando": "2026-12-23",
        "quem": "claude-site-custodia",
        "ordem": "work/cunhagens_13out/" + verb.name,
        "ordem_sha256": hashlib.sha256(fb).hexdigest(),
        "o_que": ("O elo B(n) da v419 NÃO RODOU (HANDOFF_v419_CUSTODIA.md, sha16 %s; DISPENSADO_NA_ENTREGA). Palavra do operador, por bytes: «%s». "
                  "Os três recibos (aplicação, parada, religamento) não existem; nenhum recibo é fabricado. %s") % (hsha[:16], fala.strip(), BANCADA),
        "em_resposta_a": PERGUNTA,
        "conferencia_da_fala": CONFERENCIA,
        "alcance": ALCANCE[a.alcance],
    }
    db = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    print(json.dumps(d, ensure_ascii=False, indent=1))
    if not a.gravar:
        print("MODO SECO: nada gravado (use --gravar)")
        return 0
    gravar_novo(verb, fb)
    gravar_novo(DEC, db)
    return 0


if __name__ == "__main__":
    sys.exit(main())
