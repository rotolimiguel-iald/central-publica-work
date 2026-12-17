# -*- coding: utf-8 -*-
r"""Dois reparos de TEXTO nas ferramentas da subida do site (14/12/2026, claude-site-custodia; achados BAIXA da revisão independente de 14/12):
1. subir_site.py: o comentário do ORCAMENTO_ESPERA_AR dizia «hospedeiro fora do ar = falha rapida». O orçamento conta só as ESPERAS entre as
   leituras; o tempo de cada leitura (um timeout, por exemplo) soma por fora. O comentário passa a dizer isso. Nenhuma linha de código muda.
2. subir_em_lotes.py: quando o subir_site.py devolve rc 1 com «NADA ENVIADO» (o docroot já é igual ao manifesto e o ar não se deixou ler por
   HTTP), o lote parava com a frase «a falha não diz REVERTIDO — PARAR (não se tenta de novo sem saber o estado do ar)». Nesse caso o estado
   é sabido: nada foi enviado e nada foi revertido. A parada continua igual (rc 1, sem nova tentativa); só a frase passa a dizer o que houve.
Bytes: os dois arquivos são LF puro (medido: 0 CR) e continuam LF; backup de bytes feito antes (os .bak_20261214_104313_*); temporário,
tamanho, os.replace. Sem --aplicar, só mostra."""
import ast, os, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
T = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools")
NL = chr(10)
CR = chr(13)
BARRA_N = chr(92) + "n"          # a sequência de escape (barra e n) que o arquivo-alvo traz dentro de uma string dele

ANTIGO_LOTES = NL.join([
    '        if "REVERTIDO" not in saida:',
    '            print("' + BARRA_N + '".join(saida.splitlines()[-12:]))',
    '            print("a falha não diz REVERTIDO — PARAR (não se tenta de novo sem saber o estado do ar)")',
    '            sys.exit(1)',
]) + NL
NOVO_LOTES = NL.join([
    '        if "REVERTIDO" not in saida:',
    '            print("' + BARRA_N + '".join(saida.splitlines()[-12:]))',
    '            # 14/12/2026 (claude-site-custodia): «NADA ENVIADO» é parada com o estado sabido (nada enviado, nada revertido); só a frase muda',
    '            if "NADA ENVIADO" in saida:',
    '                print("NADA ENVIADO: o docroot já é igual ao manifesto e o ar não se deixou ler por HTTP; nada foi enviado nem revertido — PARAR "',
    '                      "(repetir quando o hospedeiro responder)")',
    '            else:',
    '                print("a falha não diz REVERTIDO — PARAR (não se tenta de novo sem saber o estado do ar)")',
    '            sys.exit(1)',
]) + NL
TROCAS = {
    "subir_site.py": [(
        "ORCAMENTO_ESPERA_AR = 900   # segundos de espera somados numa execucao; gasto o orcamento, a leitura deixa de insistir (hospedeiro fora do ar = falha rapida)" + NL,
        "ORCAMENTO_ESPERA_AR = 900   # segundos de ESPERA somados numa execucao (so' as pausas entre as leituras; o tempo de cada leitura, timeout incluso, soma por fora); gasto o orcamento, a leitura deixa de insistir" + NL,
    )],
    "subir_em_lotes.py": [(ANTIGO_LOTES, NOVO_LOTES)],
}
for nome, trocas in TROCAS.items():
    p = T / nome
    raw = p.read_bytes()
    s = raw.decode("utf-8")
    assert CR not in s, "%s tem CR: não é LF puro" % nome
    for a, b in trocas:
        assert s.count(a) == 1, (nome, "o trecho antigo aparece %d vez(es)" % s.count(a))
        s = s.replace(a, b, 1)
    ast.parse(s)
    nb = s.encode("utf-8")
    print("%s: %d -> %d bytes" % (nome, len(raw), len(nb)))
    if not APLICAR:
        continue
    baks = sorted(T.glob(nome + ".bak_20261214_104313_*"))
    assert baks and baks[-1].read_bytes() == raw, "o backup de bytes de %s não é o estado que está sendo tocado" % nome
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(nb)
    assert tmp.stat().st_size == len(nb) > len(raw)
    os.replace(tmp, p)
    print("  gravado | backup", baks[-1].name)
if not APLICAR:
    print("MODO SECO (use --aplicar)")
