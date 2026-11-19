# -*- coding: utf-8 -*-
"""Regra da gerência c1: teste que fica vermelho por pressuposto envelhecido ganha a razão e a data escritas ao lado. A errata da vitrine de
13/11/2026 (ordem e ratificação do operador) mudou o desenho que quatro testes de 12 e 13/11 pressupunham. Este script escreve a nota no
topo de cada um (um comentário; o teste não muda). Backup de bytes; idempotente pela marca."""
import time
from pathlib import Path

D = Path(r"C:\IALD\Central de Patentes\work\custodia_v411_preparo_12nov")
MARCA = "AO LADO (13/11/2026, tarde, claude-site-custodia; a errata da vitrine)"
NOTAS = {
    "testar_h0dn_marcadores.py": (
        "16 casos das seções 4 e 5 pressupõem o desenho de 12/11: sete marcadores README_* vindos só do handoff; o painel do H0DN seguido da linha da\n"
        "# Fase 9 V2 no topo; o estatuto e a linha dos ritos de 12/11; e a comparação com o README de antes da custódia. Pela errata da vitrine (ordem e\n"
        "# ratificação do operador de 13/11) os textos vêm do arquivo ratificado (work\\custodia_G1\\decisoes\\VITRINE_RATIFICADA_v411.json), são OITO\n"
        "# marcadores (README_APOIOS_FECHO), e o registro da Fase 9 V2 vai para junto da tabela dos ritos. As seções 1 a 3, 6 e 7 seguem valendo.\n"
        "# O desenho novo é testado em work\\vitrine_postura_13nov\\testar_vitrine_13nov.py (46 casos, com os controles que PARAM)."),
    "testar_h0dn_estatuto.py": (
        "o E04 passou a exigir também os marcadores da vitrine (h0dn.MARCADORES_VITRINE: as trocas de chave, as superfícies e os textos lidos por id\n"
        "# do estatuto_h0dn.json v2) e a ler a URL do ESTADO_ATUAL.md do TUNEL.json; a fixture deste teste (os onze ESTATUTO_* de 12/11, numa cópia sem\n"
        "# TUNEL.json) PARA no primeiro passo, com a mensagem certa (os marcadores que faltam, pelo nome). O E04 v2 foi exercitado no espelho real em\n"
        "# 13/11 (work\\vitrine_postura_13nov\\regerar_vitrine_v411.py e04) e é conferido em testar_vitrine_13nov.py, seção 4."),
    "testar_registro_fala_13nov.py": (
        "3 casos comparam o readme_pinado.py de hoje com «o módulo anterior» e o b_hubble_pt com o README publicado em 13/11 de manhã. O módulo\n"
        "# recebeu a errata da vitrine (o registro perde a oração «is the open step» e diz isso no cabeçalho), e o README publicado mudou de desenho.\n"
        "# Os 13 casos da citação por data e sha16 seguem valendo. O registro novo é conferido em testar_vitrine_13nov.py, seção 3."),
    "testar_h0dn_estado_e2e.py": (
        "o teste copia o espelho e roda «o gerador original» antes do E04; desde a custódia da v411 o estatuto_tres_apoios.py do espelho já traz o\n"
        "# gancho do H0DN (e, desde a errata da vitrine, o gancho v2), e na cópia sem o estatuto_h0dn.json o gerador FALHA fechado, como deve. O\n"
        "# pressuposto (um espelho ainda sem gancho) envelheceu com a publicação; o caminho de ponta a ponta foi exercitado no espelho real em 13/11."),
}
for nome, nota in NOTAS.items():
    p = D / nome
    b = p.read_bytes()
    s = b.decode("utf-8")
    if MARCA in s:
        print("%-34s já anotado" % nome)
        continue
    nl = "\r\n" if b"\r\n" in b else "\n"
    cab = s[:s.index(nl) + len(nl)]   # a primeira linha, como estiver (a nota entra logo depois dela)
    assert cab.startswith("#"), nome
    s2 = cab + ("# " + MARCA + ": " + nota + "\n").replace("\n", nl) + s[len(cab):]
    compile(s2, str(p), "exec")
    bak = p.with_name(p.name + ".bak_%s_nota_vitrine" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    p.write_bytes(s2.encode("utf-8"))
    print("%-34s anotado (%d -> %d B)" % (nome, len(b), len(s2.encode("utf-8"))))
