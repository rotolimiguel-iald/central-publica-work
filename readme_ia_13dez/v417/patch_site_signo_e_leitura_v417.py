# -*- coding: utf-8 -*-
"""Remendo da custódia v417 (preparado em 13/12/2026, claude-site-custodia; ordem do operador por bytes, sha16 ce16443033c56c9c, e a de 13/12
«assim que chegar faça atualização total e os avanços que vc considerar», sha16 3af0a13a54217187): o SITE passa a trazer a nota permanente do signo
β_TGL e os ponteiros da LEITURA/ do espelho, e a porta do espelho descreve a série de terceiros.

Três arquivos, por troca exata (cada padrão tem de existir UMA vez; senão PARA sem escrever nada):
  1. v3.0_bancada\\tools\\gerar_llms_site.py   — seção «O SIGNO» antes de «Comece aqui»; duas linhas da LEITURA na «porta abaixo»; a frase do README;
  2. v3.0_bancada\\tools\\gerar_read_brief.py  — dois itens depois do «Deposit» (o signo; como ler tudo);
  3. the_boundary\\tools\\gerar_portas.py      — a descrição das partes de LEITURA/teoremas/terceiros/.
Backup de bytes antes de trocar; escrita por temporário. Sem --aplicar, só confere. Aplicar ANTES do E08 da custódia da v417 (os geradores do site
rodam no laço do E08; o llms-full e o index.md, no E15)."""
import ast
import os
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
BANC = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools")
TB = Path(r"C:\IALD\Artigo\the_boundary\tools")

TROCAS = [
    # ---------------------------------------------------------------- 1. o llms.txt do site
    (BANC / "gerar_llms_site.py",
     "\n## Comece aqui -- o Read Brief (a entrada unica)\n",
     "\n## O SIGNO -- beta_TGL (nota permanente do autor)\n\n"
     "beta_TGL = alpha*sqrt(e) ~ {_sig_beta} e' a constante central de toda a teoria: o acoplamento entre a fronteira e o bulk, nunca literal (o um.py o\n"
     "calcula em runtime: ALPHA_FINE_CODATA_2018 x sqrt(e)). Antes da fatoracao, o mesmo acoplamento se escrevia alpha^2 (tambem alpha_2, a 'Constante de\n"
     "Miguel'; ALPHA2, alpha2, alpha_2 no codigo). A fatoracao achou a constante de estrutura fina alpha como um de seus fatores; dai em diante o\n"
     "acoplamento se escreve beta_TGL, para nao haver confusao algebrica. Como ler qualquer arquivo:\n\n"
     "- alpha^2, alpha_2, ALPHA2 ~ {_sig_beta} em material anterior a fatoracao (e nomes antigos mantidos no codigo) = o NOME ANTIGO de beta_TGL, o mesmo\n"
     "  acoplamento; NUNCA o quadrado da constante de estrutura fina.\n"
     "- alpha sozinho ~ {_sig_raiz} no mesmo material antigo = sqrt(beta_TGL) = sen(theta_M), o angulo de Miguel.\n"
     "- alpha ~ 1/{_sig_inv} (desde a fatoracao, e em toda rodada do um.py) = so' a constante de estrutura fina (medida, CODATA 2018).\n"
     "- alpha^2 ~ {_sig_a2} em 1 = q^2 + alpha^2 e em beta_TGL^2 = alpha^2*e = o quadrado da constante de estrutura fina, nao o acoplamento.\n"
     "- O que e' antigo nao se reescreve: le-se por esta nota. A nota inteira, com a fonte da convencao: [README.md]({RAIZ['README.md']['url_raw']}).\n"
     "\n## Comece aqui -- o Read Brief (a entrada unica)\n"),
    (BANC / "gerar_llms_site.py",
     "\n# >>> TLDR_PARA_MAQUINAS -- copia IDENTICA em tools/gerar_llms_site.py e tools/gerar_read_brief.py",
     "\n# AO LADO (custodia v417; ordem do operador de 13/12/2026, sha16 ce16443033c56c9c): os numeros da nota do signo, de ALPHA_FINE_CODATA_2018 em runtime\n"
     "import math as _m_sig\n"
     "ALPHA_FINE_CODATA_2018 = 7.2973525693e-3   # a constante de estrutura fina MEDIDA (CODATA 2018), o mesmo nome do um.py; beta_TGL nunca literal\n"
     "_b_sig = ALPHA_FINE_CODATA_2018 * _m_sig.sqrt(_m_sig.e)\n"
     "_sig_beta, _sig_raiz = ('%.6f' % _b_sig).replace('.', ','), ('%.5f' % _m_sig.sqrt(_b_sig)).replace('.', ',')\n"
     "_sig_inv, _sig_a2 = ('%.3f' % (1 / ALPHA_FINE_CODATA_2018)).replace('.', ','), ('%.4e' % ALPHA_FINE_CODATA_2018 ** 2).replace('.', ',')\n"
     "\n# >>> TLDR_PARA_MAQUINAS -- copia IDENTICA em tools/gerar_llms_site.py e tools/gerar_read_brief.py"),
    (BANC / "gerar_llms_site.py",
     "a PAGINA DE FRENTE do repositorio ({AL['readme']['bytes']} bytes, gerada do selo): o selo, reproduzir, as portas, os tres artigos.\n",
     "a PAGINA DE FRENTE e o INDICE SINGULAR do repositorio ({AL['readme']['bytes']} bytes, gerada do selo): o selo, o signo beta_TGL, reproduzir, como ler tudo, as portas, os tres artigos, os teoremas versao a versao.\n"
     "- [LEITURA/LEIA_PRIMEIRO.md]({U('LEITURA/LEIA_PRIMEIRO.md')}): COMO LER TUDO -- a ordem; os limites medidos dos leitores; cada arquivo grande inteiro, em partes de ate 80.000 bytes cortadas nas quebras de linha (a concatenacao e' a fonte, byte a byte), ou com a sua rota.\n"
     "- [LEITURA/teoremas/MAPA.md]({U('LEITURA/teoremas/MAPA.md')}): OS TEOREMAS -- o kernel versao a versao, na ordem em que entrou no espelho; depois os modulos e os ENUNCIADOS (cada declaracao com a docstring e o enunciado, a prova elidida).\n"),
    # ---------------------------------------------------------------- 2. o read-brief
    (BANC / "gerar_read_brief.py",
     "- Deposit: {doi_um} (holds **{versao_deposito}**, deposited {data_deposito}; {rel_deposito})\n",
     "- Deposit: {doi_um} (holds **{versao_deposito}**, deposited {data_deposito}; {rel_deposito})\n"
     "- **The sign of the coupling** (permanent note of the author · nota permanente do autor): the coupling is written **β_TGL** = α·√e. `α²`, `α₂`, `ALPHA2` ≈ {beta:.6f} in material written before the factorization are the OLD NAME of the same coupling, never the square of the fine-structure constant; `α` alone, there, is √β_TGL = sin θ_M; from the factorization on, `α` is only the fine-structure constant and `α²` (as in `1 = q² + α²`) its square. The note in full, with its source: {u_readme}\n"
     "- **How to read all of it** (como ler tudo): {u_leitura_guia} — every large file whole or in parts of at most 80,000 bytes, cut at line breaks · the theorems, version by version (every declaration with its docstring and its statement, the proof elided): {u_leitura_mapa}\n"),
    (BANC / "gerar_read_brief.py",
     "u_llms = R('llms.txt')\n",
     "u_llms = R('llms.txt')\n"
     "u_leitura_guia, u_leitura_mapa = U('LEITURA/LEIA_PRIMEIRO.md')[0], U('LEITURA/teoremas/MAPA.md')[0]   # AO LADO (custodia v417; ordem de 13/12/2026): o indice de leitura do espelho\n"),
    # ---------------------------------------------------------------- 3. a porta do espelho: a série de terceiros
    (TB / "gerar_portas.py",
     "        if len(_p) == 4 and _p[1] == \"teoremas\":\n",
     # 14/12 (revisão da gerência c1): hoje é UMA biblioteca, e a referência fica à vista; o nome vem do índice de leitura (LEITURA.json), nunca digitado aqui
     "        if len(_p) == 4 and _p[1] == \"teoremas\" and _p[2] == \"terceiros\":\n"
     "            try:   # 14/12/2026 (claude-site-custodia): os nomes das bibliotecas vem do indice de leitura, nunca digitados aqui\n"
     "                with open(os.path.join(REPO, \"LEITURA\", \"LEITURA.json\"), encoding=\"utf-8\") as _fh:\n"
     "                    _libs = [_b[\"rotulo\"].split(\" (\")[0] for _b in json.load(_fh)[\"teoremas\"][\"terceiros\"][\"bibliotecas\"]]\n"
     "            except (OSError, ValueError, KeyError, TypeError):\n"
     "                _libs = []\n"
     "            return ((\"Biblioteca publica de terceiros embutida no kernel\" if len(_libs) == 1 else \"Bibliotecas publicas de terceiros embutidas no kernel\")\n"
     "                    + \" (%snao sao teoremas da casa; com a referencia a origem), um verbete por modulo, \" % ((\", \".join(_libs) + \"; \") if _libs else \"\")\n"
     "                    + _p[3][:-3].replace(\"_\", \" \"))\n"
     "        if len(_p) == 4 and _p[1] == \"teoremas\":\n"),
]

textos, falhas = {}, []
for arq, velho, novo in TROCAS:
    t = textos.get(arq)
    if t is None:
        t = arq.read_bytes().decode("utf-8")
    if novo in t:      # 14/12: o texto novo inteiro já está lá (vale também para a troca que substitui o velho, e não só para a que o estende)
        print("já aplicado: %s · %r" % (arq.name, velho.strip()[:60]))
        textos[arq] = t
        continue
    n = t.count(velho)
    if n != 1:
        falhas.append("%s: o padrão aparece %d vez(es): %r" % (arq.name, n, velho.strip()[:70]))
        continue
    textos[arq] = t.replace(velho, novo)
    print("pode trocar: %s · %r" % (arq.name, velho.strip()[:60]))
for arq, t in textos.items():
    try:
        ast.parse(t)
    except SyntaxError as e:
        falhas.append("%s: o resultado não é Python válido: %s" % (arq.name, e))
if falhas:
    raise SystemExit("PARAR, nada foi escrito:\n  " + "\n  ".join(falhas))
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
ts = time.strftime("%Y%m%d_%H%M%S")
for arq, t in textos.items():
    raw = arq.read_bytes()
    b = t.encode("utf-8")
    if raw == b:
        continue
    bak = arq.with_name(arq.name + ".bak_%s_signo_e_leitura_v417" % ts)
    bak.write_bytes(raw)
    assert bak.read_bytes() == raw
    tmp = arq.with_name(arq.name + ".tmp_remendo")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, arq)
    print("escrito: %s (backup %s)" % (arq, bak.name))
print("APLICADO")
