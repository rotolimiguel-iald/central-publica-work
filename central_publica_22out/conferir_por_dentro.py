# -*- coding: utf-8 -*-
"""CONFERÊNCIA POR DENTRO da Central pública (26/11/2026, claude-site-custodia, C18 v415; peça I1 do P0). Quem constrói não aprova: este
script NÃO importa nenhum gerador nem a máscara; reimplementa as regras e ABRE o que os outros conferidores leem por fora: o contêiner
um.acom (pelo backend, com a chave pública da casa), o zip embutido em base64 de cada pacote FINAL e o pacote aninhado de julho dentro
dele, todo bloco longo em base64, base85 ou hex, e zip, gzip, tar e 7z, até a profundidade 3 e 64 MB descomprimidos. Falha fechado: o
que não abre, reprova; teto estourado reprova, não pula.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisões 2, 3, 4 e 8 da gerência c1 e §1 do brief do P0b): toda corrida longa
(1.000 caracteres ou mais) em base64, hex ou base85 é DECODIFICADA, qualquer que seja a diversidade; o que der texto pelo critério
ESTRITO é lido com todas as classes e de novo por blocos, até o teto; a diversidade só separa o binário sem sentido em bloco opaco
(reprova) e ruído (informativa). A carga xz do um.py cujo sha256, MEDIDO, é o declarado na mesma cópia e o aceito (o que as cópias do
cofre do núcleo declaram, lido por git grep) é aberta UMA vez, com teto de 256 MB só para ela; as outras cópias com a mesma carga são
deduplicadas. As exceções por arquivo vêm da lista privada EXCECOES_CONFERIDOR.json. O sha256 retirado reprova em qualquer objeto e em
qualquer profundidade; a só citação (o caso b) passa a informativa. O relatório amarra o alvo (alvo_abs, alvo_sha256 e, nos modos site
e arvore, o resumo da árvore), e toda exceção não prevista vira FALHA, com relatório.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achados da verificação do P0b): o UTF-16 sem BOM é decidido ANTES do UTF-8 e
só pelo padrão de NUL (o do _decodificar), e o hex não tenta mais o base64; a carga deduplicada abre com a INTERSEÇÃO das exceções de
todas as cópias, registrada por cópia; o retrato do site normaliza o caminho antes das regras, lê a query da chave do _mapa.json por
parse_qs e aplica as regras do files[] a todo dict que tem a lista files (o manifesto segue com as regras dele).
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; ordem da gerência c1 e achados MENORES da verificação do P0c): a lista dos
retirados traz os ids NEUTROS; os exigidos são retirado_1, retirado_2 e convite_testflight, e sem um deles o conferidor está cego («a lista
privada não traz os ids neutros: regerar (P2, passo 1)»); os outros itens (so_no_privado, retirado_3 e qualquer outro) vêm pelo leitor
genérico. O rótulo é [item retirado_N]; um id fora do padrão neutro só aparece pela posição (item_nao_neutro_<n>), e o campo nome_privado
da lista nunca é lido: ferramenta pública não nomeia item retirado. O bloco que o padrão de NUL dá como UTF-16 e que não se decodifica no
modo estrito é bloco opaco (falha fechada), qualquer que seja a diversidade. No retrato do site, só o manifesto completo (final_sha256,
combined_sha256 e files) fica com as regras dele, e o code.json de topo nunca é pulado; o JSON de raiz lista também é conferido.

Modos (todo modo roda ANTES o autoteste com os casos plantados; caso plantado que passa = conferidor cego):
  autoteste
  um.acom <arquivo.acom> [--nucleo <preparo>]   o contêiner
  preparo <preparo_do_núcleo>                    os FINAL, os manifestos e os pacotes de julho soltos do preparo
  arvore <preparo> [regiao]                      a árvore inteira com as regras novas; dentro de pacote, todas as classes
                                                 (regiao é só rótulo no relatório: não muda nenhuma regra)
  site <pasta>                                   a pasta do site (code.json, api/_mapa.json, exportações, o Atlas e o um.acom, que tem de abrir)
  arquivos <pasta>                               uma pasta qualquer, com todas as classes

Em todo modo, --nucleo <preparo> troca o núcleo de referência (padrão: o preparo do núcleo da casa). Todo modo precisa do backend da
casa (backend/app/um_acom.py: abre o um.acom, dá o MAGIC e monta o contêiner do autoteste): o Python do backend (cwd backend, -B) ou o
C:\\Python314 sem -I (o cryptography vem do site-packages do usuário). Nos modos site e arquivos, também o pypdf: sem ele, FALHA (exit 3).
Opções de TESTE, nunca na cadeia: --retirados <json>, --marcadores <json>, --terceiros <json>, --relatorio-em <pasta>. Com lista de
teste o conferidor não aprova alvo real: o que daria 0 sai 2.
Exit: 0 aprovado; 1 reprovado; 2 conferidor cego (caso plantado que passou, lista de marcadores vazia ou curta, lista de retirados
ausente ou inválida, decisão ou exceções inválidas, trabalhador cego); 3 falha de leitura ou de abertura, ou exceção não prevista (com
relatório: aprovado false e o nome do tipo). Precedência: 2 > 3 > 1 > 0.
Relatório: varredura_conferencia_por_dentro_<modo>_<nome>.json ao lado das ferramentas (local; o prefixo varredura_ fica fora da
esteira): contagens por classe, por patente e por membro, nunca os valores; os membros do acompanhamento só contados, nunca nomeados.
Campos de amarração (§1.4 do brief do P0b): aprovado, exit, alvo_abs, alvo_sha256 (um.acom: o sha256 do arquivo; preparo: o do
INDICE_PUBLICO.json; site, arvore e arquivos: o resumo da árvore) e, nos modos site e arvore, arvore = {n_arquivos, resumo_sha256,
arquivos [{caminho, sha256}]}, com resumo_sha256 = resumo_da_arvore(pares). No começo de toda rodada o relatório do mesmo nome é
regravado com aprovado false: nunca fica de pé o de uma rodada anterior.
Stdout: só contagens e os nomes de membro fora da lista (os do acompanhamento, nunca).
De onde vêm as regras: os padrões clássicos e os terceiros, por AST das definições do conferir_preparos.py (outro conferidor, não um
construtor); os marcadores privados, pela réplica da leitura da guarda_publica.py (sem importá-la); a lista do que não se publica,
de C:\\IALD\\Central_publica\\_nao_publicar\\RETIRADOS_DO_AR.json (todos os itens, sem nome fixo); os FINAL públicos, de
manter_versao_publica do ACOMPANHAMENTO_SO_PRIVADO.json; as exceções por arquivo, de
C:\\IALD\\Central_publica\\_nao_publicar\\EXCECOES_CONFERIDOR.json (ausente = vazia; presente e malformada = cego; formato:
{"schema": "iald.central_publica.excecoes_conferidor/v1", "entradas": [{"repo", "caminho", "sha256", "bytes", "classes", "motivo"}]}).
O docket de cada patente é TOLERADO (D2) só dentro de um FINAL cujo sha256 é um sha256_publicado e dentro dos pacotes de julho soltos
do núcleo cujo sha256 é o do blob no HEAD do preparo do núcleo (a leitura é por sha256: o mesmo conteúdo, onde estiver)."""
import ast
import base64
import binascii
import builtins
import bz2
import contextlib
import copy
import hashlib
import io
import json
import logging
import lzma
import os
import posixpath
import random
import re
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.parse
import zipfile
import zlib
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True          # o backend importado não grava .pyc
logging.disable(logging.CRITICAL)
try:
    import re._constants as _sc         # 3.11+
    import re._parser as _sp
except ImportError:  # pragma: no cover
    import sre_constants as _sc         # noqa: F401
    import sre_parse as _sp             # noqa: F401

W = Path(r"C:\IALD\Central de Patentes\work\central_publica_22out")
CENTRAL = Path(r"C:\IALD\Central de Patentes")
BACKEND = CENTRAL / "backend"
PATENTS_PRIV = CENTRAL / "patents"
NUCLEO_PADRAO = Path(r"C:\IALD\Central_publica\central-publica")
RETIRADOS_PADRAO = Path(r"C:\IALD\Central_publica\_nao_publicar\RETIRADOS_DO_AR.json")
DECISAO = W / "ACOMPANHAMENTO_SO_PRIVADO.json"
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 2 e §1.2): as exceções saem de W (que a esteira_no_work publicaria)
# para a lista PRIVADA por arquivo (repo, caminho e sha256 dos bytes públicos; só as classes nomeadas). O EXCECOES_BLOCO_OPACO.json, que
# não existe, deixa de ser lido. Era:
#   EXCECOES = W / "EXCECOES_BLOCO_OPACO.json"
EXCECOES_CONFERIDOR = Path(r"C:\IALD\Central_publica\_nao_publicar\EXCECOES_CONFERIDOR.json")
CONFERIR_PREPAROS = W / "conferir_preparos.py"
GUARDA = W / "guarda_publica.py"
MASCARA = W / "mascara_pii.py"          # só lida por AST, no caso de conferência cruzada dos padrões (§1.1); nunca importada

APROVADO, REPROVADO, CEGO, FALHA = 0, 1, 2, 3
_PRECEDENCIA = (CEGO, FALHA, REPROVADO, APROVADO)   # 2 > 3 > 1 > 0
LIMITE_BLOCO = 1000                     # caracteres de um bloco longo (R2)
PROF_MAX = 3                            # profundidade máxima de membro aninhado (R2)
TETO = 64 * 1024 * 1024                 # bytes descomprimidos por objeto de topo (R2)
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 4 da gerência c1): a carga xz do um.py aceita pelo sha256 (MEDIDO =
# declarado na mesma cópia = aceito) é aberta uma vez, com este teto só para ela; carga com outro sha256 fica no TETO e reprova
TETO_CARGA = 256 * 1024 * 1024
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I1.1): o orçamento do PDF passa a ser por fluxo e sem as imagens, com
# este teto da soma dos outros fluxos por PDF; estourar reprova. Era o TETO, cumulativo, com as imagens, e o estouro só informava
TETO_PDF = 256 * 1024 * 1024
# AO LADO (27/11/2026, P0b; achados I1.2 e CRITICO.6): a diversidade NÃO decide mais se uma corrida longa é decodificada (toda corrida de
# 1.000 caracteres ou mais é); ela só separa o que decodifica em binário sem sentido em bloco opaco (diverso: reprova) e ruído (informativa)
DIVERSIDADE_B64 = 40                    # um bloco base64 de verdade usa muitos símbolos (~64); corrida de identificador não é bloco
DIVERSIDADE_HEX = 14
DIVERSIDADE_B85 = 70                    # base85 de dado binário usa ~85 símbolos; JSON de números compacto usa ~15
DIVERSIDADE_ML = 32                     # base64 em várias linhas
MASK_CONVITE = "[convite do TestFlight removido]"   # o marcador (D5); a constante da esteira mora em mascara_pii.py
MIN_CRED = 8                            # os 8 marcadores de credencial da guarda
# PROVISÓRIO (26/11/2026, claude-site-custodia, C18 v415): o mínimo da casa e o de terceiros devem ser os totais MEDIDOS pela rotina da
# casa nas listas privadas; a leitura delas foi barrada nesta sessão de implementação, então o piso aqui é 1 (lista vazia = cego).
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): MEDIDOS pela custódia no autoteste com as listas reais (credencial 8, casa 45,
# terceiros 7); uma lista que encolha abaixo disso deixa o conferidor cego (exit 2). Eram:
#   MIN_CASA = 1
#   MIN_TERCEIROS = 1
MIN_CASA = 45
MIN_TERCEIROS = 7
# AO LADO (26/11/2026, claude-site-custodia, C18 v415; R10 ratificado pela gerência c1): o marcador de credencial REPROVA; o marcador
# da casa só CONTA (critério de 22/10, dito no README: os marcadores internos da casa não são motivo de exclusão). O caso plantado da casa
# passa a ser de detecção (classe informativa: o autoteste exige que seja contado). Era:
#   CASA_REPROVA = True                     # o brief (I1, R4 caso 8) manda reprovar o marcador da casa; trocar é esta linha
CASA_REPROVA = False
TRABALHADORES = 12                      # processos do modo árvore (e site/arquivos acima de MIN_ARQUIVOS_PARALELO arquivos)
MIN_ARQUIVOS_PARALELO = 2000
# R2 ao pé da letra: o bloco que decodifica em TEXTO (não zip, não imagem, não pacote) reprova como bloco opaco, salvo a exceção por
# sha256; o texto também é lido com todas as classes. False = o texto lido e limpo não reprova (só conta como bloco_texto_lido).
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 3 da gerência c1): False, com o critério ESTRITO de texto
# (_texto_estrito: UTF-8 estrito, ou UTF-16 com BOM ou com 90% ou mais de unidades imprimíveis; e 95% ou mais de caracteres imprimíveis),
# e o texto decodificado varrido com todas as classes e de novo por blocos embutidos, até o teto. Era:
#   R2_LITERAL = True
R2_LITERAL = False
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado IMPORTANTE da verificação do P0b): R2_LITERAL não muda; o critério
# estrito muda só no UTF-16 sem BOM: decidido ANTES do UTF-8 e só com o padrão de NUL (_paridade_nul, o do _decodificar)
TOLERANCIA_POR_SHA = True               # D2 lido por conteúdo (sha256), não por caminho; False = só o próprio arquivo dos dois lugares
# (27/11/2026, P0b; decisão 2 e §1.2) as classes que a lista privada pode isentar, num arquivo só (repo, caminho e sha256 batem)
CLASSES_EXCETUAVEIS = ("caminho_acompanhamento", "cnj", "bloco_opaco")
_IDS_CRED = {"K01_openai", "K02_github", "K03_aws", "K04_slack", "K05_google", "K06_assign", "K07_privkey", "K11_url_token"}
_PRIV_MARCADORES = Path.home() / ".iald_privado" / "marcadores_privado.json"   # réplica da guarda_publica.py (_PRIV)
# réplica do FAKE da guarda_publica.py: valores sabidamente falsos não são credencial
FAKE = re.compile(r"(?i)(senha-errada-\d+|FAKE_SYNTHETIC|NOT_A_SECRET|CANARY|<valor>|<senha>|<token>|<password>|\$\{[A-Z_]+\}|x{8,}|\*{8,}|"
                  r"changeme|placeholder)")
_NOMES_CP = ("CPF", "RG", "FONE", "ENDERECO", "EMAIL_PESSOAL", "TOKENS", "ATRIB", "FALSO", "APROVADOS", "ESCRIT", "_TPP", "TERC")
# (27/11/2026, P0b; §1.1) os padrões canônicos das outras duas peças, lidos por AST no caso de conferência cruzada
_NOMES_CRUZADOS_CP = ("TF_CONVITE", "TF_CONVITE_ERE", "INTERNO_TEXTO", "INTERNO_TEXTO_ERE", "INTERNO_MEMBRO")
_NOMES_CRUZADOS_MASCARA = ("CONVITE_TF",)
PASTAS_ACOMP = ("andamentos", "notes", "notas")

# ── as regras próprias ────────────────────────────────────────────────────────────────────────────────────────────────────────────
# o caminho do acompanhamento NÃO depende do número do pedido (§1 do brief): patents + separador + qualquer pasta + separador +
# (andamentos|notes|notas) + separador; o separador aceita a barra, a barra invertida simples ou dupla, a barra escapada do JSON e o %2F
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.1 e achados CRITICO.4 e I1.13): o PADRÃO CANÔNICO, o mesmo do conferidor
# do delta (INTERNO_TEXTO): sem glob (a pasta não aceita * nem ?), separador = uma ou mais barras ou barras invertidas, ou %2F, ou %252F,
# e sem fronteira à esquerda. A forma do _mapa.json do site (o path= da chave seguido da pasta do acompanhamento) segue contada, à parte
# (CAMINHO_ACOMP_QUERY). Eram:
#   _SEP = r"(?:\\{0,2}/|\\{1,4}|%2[Ff])"
#   _PASTA = r"[^/\\\r\n\"'<>|%]{1,200}"
#   CAMINHO_ACOMP = re.compile(r"(?<![A-Za-z0-9])patents" + _SEP + _PASTA + _SEP + r"(?:" + "|".join(PASTAS_ACOMP) + r")" + _SEP +
#                              r"|[?&]path=(?:" + "|".join(PASTAS_ACOMP) + r")(?:%2[Ff]|/)", re.I)
_SEPA = r"(?:[\\/]+|%(?:25)?2[Ff])"
_PASTA_A = r"[^\\/\r\n<>:\"|?*%]{1,200}"
CAMINHO_ACOMP = re.compile(r"(?i)patents" + _SEPA + _PASTA_A + _SEPA + r"(?:andamentos|notes|notas)" + _SEPA)
CAMINHO_ACOMP_QUERY = re.compile(r"(?i)[?&]path=(?:andamentos|notes|notas)(?:%(?:25)?2[Ff]|%(?:25)?5[Cc]|/|\\)")
# (27/11/2026, P0b; §1.1 e achados I1.9, I1.10 e I6.6) o NOME de membro de compactado e de entrada de diretório, com a barra invertida
# trocada por / antes: cobre o leiaute do um.acom (<pasta BR>/notes/…) e o zip montado a partir de patents/
ACOMP_MEMBRO = re.compile(r"(?i)(?:^|/)andamentos/|(?:^|/)patents/[^/]+/(?:notes|notas)/|^[^/]+/(?:notes|notas)/")
# (27/11/2026, P0b; achados I1.3 e CRITICO.14) o caminho RELATIVO À PATENTE que o retrato do site expõe (files[] do code.json e o path=
# decodificado do _mapa.json)
RX_ACOMP_REL = re.compile(r"(?i)^(?:andamentos|notes|notas)[/\\]")
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado MENOR da verificação do P0b): a chave do _mapa.json é lida pela rota
# da patente e pela query INTEIRA (urllib.parse.parse_qs: todo valor de path, em qualquer posição, de toda rota da patente com query).
# Era (exigia o path= em primeiro lugar e tomava o resto inteiro como caminho):
#   RX_MAPA_CODIGO = re.compile(r"^/api/patents/([^/?#]+)/code/file\?path=(.*)$", re.S)
RX_MAPA_ROTA = re.compile(r"^/api/patents/([^/?#]+)/([^?#]*)\?(.*)$", re.S)
CNJ = re.compile(r"(?<![0-9])[0-9]{7}-[0-9]{2}\.[0-9]{4}\.[0-9]\.[0-9]{2}\.[0-9]{4}(?![0-9])")
CEP_ROT = re.compile(r"\bCEP\b[^\d]{0,6}\d{2}\.?\d{3}-?\d{3}(?!\d)", re.I)
CEP_NR = re.compile(r"(?<![\w.\-/])(?:\d{5}-\d{3}|\d{2}\.\d{3}-\d{3})(?![\w\-]|[.,]\d)")
NASC = re.compile(r"\b(?:data\s+de\s+nascimento|data\s+nasc\.?|dt\.?\s*nasc\.?|nascid[oa]\s+em|nascimento\s*[:=]|date\s+of\s+birth|"
                  r"birth\s*date|born\s+on)\s*[:\-=]?\s*(?:\d{1,2}\s*[/.\-]\s*\d{1,2}\s*[/.\-]\s*\d{2,4}|\d{4}-\d{2}-\d{2})(?!\d)", re.I)
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.1 e achado CRITICO.4): o PADRÃO CANÔNICO do convite, o mesmo do conferidor
# do delta (TF_CONVITE) e da máscara (CONVITE_TF): separador = qualquer número de barras invertidas seguido de /, ou %2F, ou %252F; o
# esquema com :, %3A ou %253A. Eram (não pegavam a barra escapada duas vezes do JSON nem o %252F):
#   _CSEP = r"(?:/|\\/|%2[Ff])"
#   CONVITE = re.compile(r"(?:https?(?::|%3[Aa])" + _CSEP + _CSEP + r")?testflight\.apple\.com" + _CSEP + r"join" + _CSEP + r"[A-Za-z0-9]+", re.I)
_SEPC = r"(?:\\*/|%(?:25)?2[Ff])"
CONVITE = re.compile(r"(?i)(?:https?(?::|%(?:25)?3[Aa])" + _SEPC + _SEPC + r")?testflight\.apple\.com" + _SEPC + r"join" + _SEPC + r"[A-Za-z0-9]+")
HEX64 = re.compile(r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{64}(?![0-9A-Fa-f])")
SOBRAS = re.compile(r"(?i)^sobras(_|$)")
_HEXFULL = re.compile(r"[0-9A-Fa-f]+")
RUN = re.compile(r"(?<!\S)\S{%d,}" % LIMITE_BLOCO)
B64 = re.compile(r"(?<![A-Za-z0-9+/])[A-Za-z0-9+/]{%d,}={0,2}" % LIMITE_BLOCO)
B64URL = re.compile(r"(?<![A-Za-z0-9_\-])[A-Za-z0-9_\-]{%d,}={0,2}" % LIMITE_BLOCO)
A85RUN = re.compile(r"(?<![!-u])[!-u]{%d,}" % LIMITE_BLOCO)
B85RUN = re.compile(r"(?<![0-9A-Za-z!#$%&()*+\-;<=>?@^_`{|}~])[0-9A-Za-z!#$%&()*+\-;<=>?@^_`{|}~]{" + str(LIMITE_BLOCO) + ",}")
Z85RUN = re.compile(r"(?<![0-9A-Za-z.\-:+=^!/*?&<>()\[\]{}@%$#])[0-9A-Za-z.\-:+=^!/*?&<>()\[\]{}@%$#]{" + str(LIMITE_BLOCO) + ",}")
A85ADOBE = re.compile(r"<~([!-uz\s]{%d,})~>" % LIMITE_BLOCO)
ML64 = re.compile(r"(?m)(?:^[ \t]*[\"']?[A-Za-z0-9+/]{40,}={0,2}[\"']?,?[ \t]*\r?\n){2,}"
                  r"(?:[ \t]*[\"']?[A-Za-z0-9+/]{1,39}={0,2}[\"']?,?[ \t]*(?:\r?\n|$))?")
RX_COMB = re.compile(rb'^COMBINED_SHA256 = "([0-9a-f]{64})"', re.M)
RX_MAN = re.compile(rb'^MANIFEST = (\[.*\])\s*$', re.M)
RX_B64F = re.compile(rb'^_B64 = "([A-Za-z0-9+/=]+)"', re.M)
RX_B64F_S = re.compile(r'^_B64 = "([A-Za-z0-9+/=]+)"', re.M)
RX_SLUG = re.compile(rb'^SLUG = "([^"\r\n]+)"', re.M)
RX_RUNNER = re.compile(rb'^RUNNER_REL = r?"patents/([^/"\r\n]+)/', re.M)
RX_BAK_SOLTO = re.compile(r"^patents/[^/]+/[^/]+_FINAL\.bundle_base64\.bak\.py$")
RX_STREAM = re.compile(rb"stream\r?\n(.*?)\r?\nendstream", re.S)
# (27/11/2026, P0b; achado I1.1) o dicionário de cada fluxo de PDF: imagem (fora do orçamento), filtro Flate, outro filtro
RX_PDF_IMAGEM = re.compile(rb"/Subtype\s*/Image\b")
RX_PDF_FLATE = re.compile(rb"/(?:FlateDecode|Fl)\b")
RX_PDF_FILTRO = re.compile(rb"/Filter\b")
# (27/11/2026, P0b; decisão 4) a declaração do sha256 da carga xz na própria cópia do um.py, e o nome do índice que a acompanha
RX_XZ_DECL = re.compile(r"""['"]xz_sha256['"]\s*:\s*['"]([0-9a-f]{64})['"]""")
RX_META_DECL = re.compile(r"""(?m)^(\w+)_META\s*=\s*\{[^\r\n]*['"]xz_sha256['"]\s*:\s*['"]([0-9a-f]{64})['"]""")
_PACOTES = ("gzip", "tar", "7z", "xz", "bz2", "rar")

# ── as classes ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
REPROVAM = {
    "cpf": "CPF sem máscara (padrão CPF do conferir_preparos)",
    "rg": "RG rotulado sem máscara (padrão RG do conferir_preparos)",
    "telefone": "telefone sem máscara (padrão FONE do conferir_preparos)",
    "email_pessoal": "e-mail pessoal sem máscara (padrão EMAIL_PESSOAL do conferir_preparos)",
    "cep_rotulado": "CEP com rótulo (ENDERECO do conferir_preparos e regra própria; uma ocorrência por trecho)",
    "cep_nao_rotulado": "CEP sem rótulo, nas formas de 5+3 e 2.3-3 dígitos (regra própria; fora dos trechos rotulados)",
    "endereco": "endereço com quadra e lote (ENDERECO do conferir_preparos)",
    "nascimento": "data de nascimento com rótulo (regra própria e ENDERECO; uma ocorrência por trecho)",
    "credencial": "credencial pelos padrões públicos (TOKENS, ATRIB, FALSO e APROVADOS do conferir_preparos)",
    "marcador_credencial": "marcador privado de credencial (réplica da leitura da guarda; valores falsos fora)",
    "terceiro":"identificador de terceiro (lista privada, pelo TERC do conferir_preparos)",
    "escritorio": "toca o acervo do Escritório (ESCRIT do conferir_preparos, fora o número CNJ, que tem classe própria)",
    "cnj": "número de processo no padrão CNJ",
    "caminho_acompanhamento": "caminho do acompanhamento citado no texto (independente do número do pedido; todos os separadores)",
    "membro_acompanhamento": "membro de pacote (zip, tar, 7z, carga) ou de um.acom na pasta do acompanhamento de uma patente",
    "arquivo_acompanhamento": "arquivo da árvore na pasta do acompanhamento de uma patente, ou entrada do retrato do site (chave do "
                              "api/_mapa.json, files[] do code.json) na pasta do acompanhamento",
    "manifesto_entrada_acompanhamento": "entrada files[] de manifesto de FINAL na pasta do acompanhamento",
    "final_manifest_entrada_acompanhamento": "entrada do MANIFEST interno de um FINAL na pasta do acompanhamento",
    "convite_url": "convite do TestFlight (URL com ou sem esquema, barra, barra escapada ou %2F; também no nome do arquivo)",
    "convite_codigo": "o código do convite sozinho, fora da URL (lido da lista privada; nunca impresso; também no nome do arquivo)",
    # AO LADO (27/11/2026, P0b; decisão da gerência, o caso b, e achado I1.4): a só citação do sha256 ou do caminho retirados passa a
    # INFORMATIVA (retirado_sha e retirado_caminho, abaixo); seguem reprovando o arquivo e todo objeto de dentro com o sha256 retirado
    "retirado_sha_arquivo": "arquivo cujo sha256 é de item retirado do ar",
    "retirado_sha_objeto": "objeto de dentro (membro de zip, tar ou 7z; conteúdo de gzip, xz ou bz2; bloco decodificado; carga) cujo "
                           "sha256 é de item retirado do ar",
    "retirado_caminho_arquivo": "arquivo num caminho ou prefixo retirado do ar (também a entrada do retrato do site)",
    "pasta_sobras": "arquivo numa pasta de sobras (nunca pública)",
    "docket_fora_do_tolerado": "docket fora dos dois lugares tolerados (D2)",
    "membro_fora_da_lista": "membro do zip de um FINAL fora das classes permitidas",
    "acom_membro_fora_da_tabela": "membro do um.acom fora da tabela",
    "acom_integridade": "o um.acom abriu, mas os sha256 dos membros ou a meta-cadeia não conferem",
    "final_ilegivel": "FINAL sem COMBINED_SHA256, MANIFEST ou _B64 legíveis",
    "final_combined_errado": "sha256 do zip embutido diferente do COMBINED_SHA256",
    "final_manifest_difere_do_zip": "MANIFEST interno e zip com caminhos ou sha256 diferentes (por entrada)",
    "manifesto_sem_par": "manifesto que não é o par do FINAL (final_sha256 e combined_sha256, D3)",
    "manifesto_files_difere": "manifesto do par com files[] diferente do MANIFEST do FINAL",
    "manifesto_ilegivel": "manifesto de FINAL ilegível, ou chave manifest de code.json que não é manifesto nem o aviso {patent_id, aviso}",
    # AO LADO (27/11/2026, P0c): também o files que não é lista, o caminho vazio e o que sobe acima da raiz da patente (o .. do retrato)
    "retrato_ilegivel": "entrada do retrato do site que não se lê (api/_mapa.json que não é dicionário, files[] sem caminho ou que não é "
                        "lista, caminho vazio ou que sobe acima da raiz da patente)",
    "c4_fonte_fora_do_indice": "membro do um.acom (ou arquivo do preparo) sem a fonte no INDICE_PUBLICO.json do núcleo",
    "c4_diferente_do_nucleo": "membro do um.acom (ou arquivo do preparo) com sha256 diferente do índice do núcleo",
    "c4_final_nao_publicado": "FINAL cujo sha256 não é o sha256_publicado de manter_versao_publica (D1)",
    # AO LADO (27/11/2026, P0d; regra da gerência c1): também o bloco, de qualquer diversidade, que o padrão de NUL dá como UTF-16 e que não
    # se decodifica no modo estrito (um surrogate solto: falha fechada, nunca ruído). Era: "bloco longo (base64, base85 ou hex), diverso,
    # que decodifica em binário (não zip, não imagem, não pacote, não texto) (R2)"
    "bloco_opaco": "bloco longo (base64, base85 ou hex), diverso, que decodifica em binário (não zip, não imagem, não pacote, não texto); ou, "
                   "de qualquer diversidade, que o padrão de NUL dá como UTF-16 e que não se decodifica no modo estrito (R2)",
    "teto_estourado": "profundidade acima de 3, ou mais de 64 MB descomprimidos por objeto (256 MB na carga aceita) (R2)",
    "compactado_ilegivel": "zip, gzip, tar, xz ou bz2 que não abre (R2)",
    "compactado_cifrado": "membro de zip cifrado (não se lê, reprova)",
    "compactado_nao_verificavel": "7z sem py7zr instalado, ou rar (R2)",
    "pdf_ilegivel": "PDF dentro de pacote que o leitor não abre",
    # AO LADO (27/11/2026, P0b; achado I1.1): era informativa; o teto estourado REPROVA, não pula
    "pdf_fluxos_acima_do_teto": "PDF cujos fluxos fora das imagens passam de 256 MB descomprimidos (R2: reprova, não pula)",
    # (27/11/2026, P0b; achado I1.1) medido antes de decidir: 0 fluxos assim nos 64 PDFs do site nem nos 281 rastreados do núcleo
    "pdf_fluxo_ilegivel": "fluxo de PDF fora das imagens que não se lê (Flate com zlib.error, ou outro filtro)",
}
INFORMATIVAS = {
    "docket_tolerado": "docket num dos dois lugares tolerados (D2), contado e à vista",
    "convite_marcador": "o marcador do convite removido",
    "bloco_zip": "bloco longo que decodifica em zip (aberto e conferido)",
    "bloco_compactado": "bloco longo que decodifica em gzip, tar, 7z, xz, bz2 ou zlib (aberto e conferido)",
    "bloco_texto_lido": "bloco longo que decodifica em texto (critério estrito), lido com todas as classes e de novo por blocos",
    "bloco_imagem": "bloco longo que decodifica em imagem (PNG, JPEG, GIF, WEBP)",
    # (27/11/2026, P0b) até o P0, a exceção por sha256 do bloco; desde o P0b, a exceção é por arquivo (excecao_aplicada): não é mais marcada
    "bloco_excecao": "bloco opaco listado nas exceções por sha256 (não é mais marcada: ver excecao_aplicada)",
    # AO LADO (27/11/2026, P0d): o UTF-16 que não se decodifica no modo estrito deixa de ser ruído (é bloco opaco)
    "bloco_ruido": "corrida longa do alfabeto (base64, hex ou base85), de pouca diversidade, que não decodifica em texto, pacote nem "
                   "imagem (nem no UTF-16 que o padrão de NUL indica e que não se decodifica: esse é bloco opaco): não é bloco, e o texto "
                   "cru é lido com todas as classes",
    "utf16_decodificado": "texto em UTF-16 decodificado antes dos padrões",
    "final_aberto": "FINAL (ou pacote de julho) aberto e conferido",
    "manifesto_par_ok": "manifesto que fecha o par com o FINAL",
    "manifesto_aviso": "chave manifest com o aviso do retrato em vez do manifesto: exatamente {patent_id, aviso}",
    "final_publicado_ausente": "FINAL de manter_versao_publica ausente do preparo",
    "site_final_difere_do_nucleo": "a chave final de um code.json descreve bytes diferentes do FINAL do núcleo",
    "pdf_lido_por_fluxos": "PDF lido pelos bytes crus e pelos fluxos Flate (o texto em fonte CID não é lido)",
    "pdf_imagens_nao_lidas": "fluxo de imagem (/Subtype /Image) de PDF: fora do orçamento e não descomprimido",
    # AO LADO (27/11/2026, P0b; o caso b da gerência): eram REPROVAM; a só citação não reprova
    "retirado_sha": "sha256 de item retirado do ar só citado no texto (o caso b: a citação não reprova)",
    "retirado_caminho": "caminho ou prefixo retirado do ar só citado no texto (o caso b: a citação não reprova)",
    "carga_deduplicada": "cópia de uma carga aceita já aberta nesta rodada (deduplicada pelo sha256 do xz)",
    "carga_membro_difere_do_indice": "arquivo da carga cujo sha256 difere do índice declarado na mesma cópia (lido mesmo assim)",
    "excecao_aplicada": "ocorrência isenta pela lista privada de exceções (repo, caminho e sha256 batem; só as classes nomeadas)",
    "zip_diretorio_com_bytes": "entrada de diretório de zip que traz bytes (lidos com todas as classes)",
}
(REPROVAM if CASA_REPROVA else INFORMATIVAS)["marcador_casa"] = "marcador privado da casa (os do conjunto privado que não são de credencial)"


class Cego(Exception):
    """Conferidor cego: exit 2."""


class FalhaLeitura(Exception):
    """Falha de leitura ou de abertura: exit 3."""


class Parar(Exception):
    """Uma checagem interna que não vale (no lugar de assert, que some com -O): exit 3."""


class _Invalida(ValueError):
    """Lista privada fora do formato (a mensagem é do conferidor, nunca um valor da lista)."""


def _exige(cond, rotulo):
    """§1.8 do brief do P0b: nenhuma checagem por assert (some com -O)."""
    if not cond:
        raise Parar(rotulo)


def _pior(a, b):
    """A precedência dos exits: 2 > 3 > 1 > 0."""
    return a if _PRECEDENCIA.index(a) <= _PRECEDENCIA.index(b) else b


class Orcamento:
    def __init__(self, teto=TETO):
        self.rest = teto


class Cont:
    """As contagens de uma conferência: só números e nomes de membro; nunca o valor achado."""

    def __init__(self, base=""):
        self.classes = Counter()
        self.objetos = Counter()
        self.por_patente = defaultdict(Counter)
        self.por_membro = defaultdict(Counter)
        self.fora_da_lista = []
        self.fora_da_tabela = []
        self.opacos = []
        self.c4 = []
        self.falhas = []
        self.n_objetos = 0
        self.prof_max = 0
        self._anon = 0
        self._base = base
        # (27/11/2026, P0b) a árvore lida (caminho, sha256), as cargas, as exceções aplicadas e os retirados por item
        self.arvore = []
        self.cargas_pendentes = []
        self.cargas_xz = {}
        self.excecoes_aplicadas = Counter()
        self.excecoes_sha_diferente = set()
        self.retirados_por_item = defaultdict(Counter)
        self.cego = None
        self.alvo_sha256 = None

    def somar(self, o):
        self.classes.update(o.classes)
        self.objetos.update(o.objetos)
        for k, v in o.por_patente.items():
            self.por_patente[k].update(v)
        for k, v in o.por_membro.items():
            self.por_membro[k].update(v)
        for a in ("fora_da_lista", "fora_da_tabela", "opacos", "c4", "falhas", "arvore", "cargas_pendentes"):
            getattr(self, a).extend(getattr(o, a))
        for k, v in o.cargas_xz.items():
            r = self.cargas_xz.setdefault(k, _reg_carga())
            for kk, vv in v.items():
                if isinstance(vv, bool):
                    r[kk] = r[kk] or vv
                elif isinstance(vv, int):
                    r[kk] = r.get(kk, 0) + vv
                else:
                    r[kk] = vv
        self.excecoes_aplicadas.update(o.excecoes_aplicadas)
        self.excecoes_sha_diferente |= o.excecoes_sha_diferente
        for k, v in o.retirados_por_item.items():
            self.retirados_por_item[k].update(v)
        self.cego = self.cego or o.cego
        self.n_objetos += o.n_objetos
        self.prof_max = max(self.prof_max, o.prof_max)

    def marca(self, classe, n, h):
        if n <= 0:
            return
        # AO LADO (27/11/2026, P0b; §1.8): era assert classe in REPROVAM or classe in INFORMATIVAS, classe
        _exige(classe in REPROVAM or classe in INFORMATIVAS, "classe desconhecida: %s" % classe)
        exc = h.get("excecao")
        if exc is not None and classe in exc["classes"]:
            # §1.2: isenta só a classe nomeada, só naquele arquivo (e no que está dentro dele); conta à parte, com repo, caminho e sha256
            # AO LADO (27/11/2026, P0c; achado MENOR da verificação do P0b): na carga deduplicada, exc["copias"] traz (repo, caminho, sha256)
            # de CADA cópia, e a ocorrência é registrada em cada uma (a classe isenta é a interseção das de todas: _excecao_da_carga). Era:
            #   self.excecoes_aplicadas[(exc["repo"], exc["caminho"], exc["sha256"], classe)] += n
            for chave in exc.get("copias") or ((exc["repo"], exc["caminho"], exc["sha256"]),):
                self.excecoes_aplicadas[tuple(chave) + (classe,)] += n
            classe = "excecao_aplicada"
        self.classes[classe] += n
        self.objetos[classe] += 1
        if h.get("pat"):
            self.por_patente[h["pat"]][classe] += n
        if h.get("membro"):
            self.por_membro[h["membro"]][classe] += n

    def anonimo(self, o_que):
        self._anon += 1
        return "(%s #%s%d)" % (o_que, self._base, self._anon)

    def reprova(self):
        return {k: v for k, v in self.classes.items() if k in REPROVAM and v}

    def informa(self):
        return {k: v for k, v in self.classes.items() if k in INFORMATIVAS and v}


def _reg_carga():
    return {"aceita": False, "copias": 0, "copias_declaradas": 0, "na_regra": 0, "fora_da_regra": 0, "aberta_uma_vez": False,
            "deduplicadas": 0}


def _h(pat=None, membro=None, escopo="completo", tolerado=False, estrutura=False, teto=TETO, fonte=None):
    return {"pat": pat, "membro": membro, "escopo": escopo, "tolerado": tolerado, "orc": Orcamento(teto), "estrutura": estrutura,
            "fonte": fonte, "excecao": None}


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _eh_acomp(nome):
    return bool(CAMINHO_ACOMP.search(nome or ""))


def _eh_acomp_membro(nome):
    """O nome de membro de compactado (ou de entrada de diretório, ou de membro do um.acom) na pasta do acompanhamento (§1.1)."""
    n = (nome or "").replace("\\", "/")
    return bool(ACOMP_MEMBRO.search(n) or CAMINHO_ACOMP.search(n))


# ── as listas ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def _ligacoes(arvore):
    """nome -> nós de topo que o ligam (atribuição, atribuição anotada, def, class, import)."""
    lig = defaultdict(list)
    for n in arvore.body:
        if isinstance(n, ast.Assign):
            for t in n.targets:
                if isinstance(t, ast.Name):
                    lig[t.id].append(n)
        elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.value is not None:
            lig[n.target.id].append(n)
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            lig[n.name].append(n)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names:
                lig[(a.asname or a.name).split(".")[0]].append(n)
    return lig


def _nomes_livres(no):
    """Os nomes lidos por um nó de topo que ele mesmo não liga (parâmetros e nomes atribuídos dentro dele ficam de fora)."""
    lidos, ligados = set(), set()
    for n in ast.walk(no):
        if isinstance(n, ast.Name):
            (lidos if isinstance(n.ctx, ast.Load) else ligados).add(n.id)
        elif isinstance(n, ast.arg):
            ligados.add(n.arg)
    if isinstance(no, (ast.FunctionDef, ast.ClassDef)):
        ligados.add(no.name)
    return lidos - ligados


def _executar_definicoes(arvore, nomes, ns, rotulo):
    """Executa em ns só as definições de topo de que os nomes dependem (o fecho), na ordem do arquivo. Cada nome do fecho é ligado UMA
    vez; o que já está em ns, e as funções internas do Python, não se procuram. Erro de execução (até SystemExit): Cego."""
    lig = _ligacoes(arvore)
    pend, vistos, nos = list(nomes), set(), []
    while pend:
        k = pend.pop()
        if k in vistos or k in ns or hasattr(builtins, k):
            continue
        vistos.add(k)
        ls = lig.get(k, [])
        if len(ls) != 1:
            raise Cego("%s: definição de %s ausente ou repetida" % (rotulo, k))
        if ls[0] not in nos:
            nos.append(ls[0])
            pend.extend(_nomes_livres(ls[0]))
    for n in sorted(nos, key=lambda x: x.lineno):
        try:
            exec(compile(ast.Module(body=[n], type_ignores=[]), "%s (linha %d)" % (rotulo, n.lineno), "exec"), ns)
        except BaseException as ex:  # noqa: BLE001 — até SystemExit: a regra não se lê
            if isinstance(ex, KeyboardInterrupt):
                raise
            raise Cego("%s: a definição da linha %d não executa (%s)" % (rotulo, n.lineno, type(ex).__name__))
    return ns


def _definicoes_do_conferir(terceiros=None):
    """Os padrões clássicos e os terceiros, por AST das definições do conferir_preparos.py (cada nome atribuído UMA vez).
    AO LADO (27/11/2026, P0b; achado I1.11): o exec das definições roda pelo fecho delas (os ajudantes que elas usarem entram junto) e
    o erro de execução vira Cego (as regras não se leem), em vez de sair com traceback."""
    try:
        arvore = ast.parse(CONFERIR_PREPAROS.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeDecodeError) as ex:
        raise Cego("conferir_preparos.py ilegível (%s)" % type(ex).__name__)
    lig = _ligacoes(arvore)
    ruins = [k for k in _NOMES_CP if len([n for n in lig.get(k, []) if isinstance(n, ast.Assign)]) != 1 or len(lig.get(k, [])) != 1]
    if ruins:
        raise Cego("conferir_preparos.py: definição ausente ou repetida: %s" % ruins)
    ns = {"re": re, "json": json, "Path": Path, "hashlib": hashlib}
    _executar_definicoes(arvore, [k for k in _NOMES_CP if k != "TERC"], ns, "conferir_preparos.py")
    if terceiros is not None:
        ns["_TPP"] = Path(terceiros)
    tpp = Path(ns["_TPP"])
    if not tpp.is_file():
        raise Cego("lista de terceiros ausente")
    try:
        n_terc = len(json.loads(tpp.read_text(encoding="utf-8"))["nomes"])
    except Exception as ex:  # noqa: BLE001
        raise Cego("lista de terceiros ilegível (%s)" % type(ex).__name__)
    _executar_definicoes(arvore, ["TERC"], ns, "conferir_preparos.py")
    if ns.get("TERC") is None or n_terc < MIN_TERCEIROS:
        raise Cego("lista de terceiros vazia ou curta")
    pad = {k: ns[k] for k in _NOMES_CP if k != "_TPP"}
    return pad, n_terc


def _ids_cred_da_guarda():
    try:
        arvore = ast.parse(GUARDA.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeDecodeError) as ex:
        raise Cego("guarda_publica.py ilegível (%s)" % type(ex).__name__)
    vs = [n.value for n in arvore.body if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "_IDS_CRED" for t in n.targets)]
    if len(vs) != 1:
        raise Cego("guarda_publica.py: _IDS_CRED ausente ou repetido")
    return set(ast.literal_eval(vs[0]))


def validar_marcadores(d):
    """Réplica da leitura da guarda (o laço de MARC): devolve (credencial, casa) compilados, ou Cego se a lista for vazia ou curta."""
    try:
        ms = d["markers"]
        cred, casa, ids = [], [], set()
        for m in ms:
            rx = re.compile(m["re"], re.I if "i" in (m.get("flags") or "") else 0)
            ids.add(m["id"])
            (cred if m["id"] in _IDS_CRED else casa).append(rx)
    except Exception as ex:  # noqa: BLE001
        raise Cego("conjunto privado de marcadores inválido (%s)" % type(ex).__name__)
    if not _IDS_CRED <= ids or len(cred) < MIN_CRED:
        raise Cego("marcadores de credencial incompletos (%d de %d)" % (len(cred), MIN_CRED))
    if len(casa) < MIN_CASA:
        raise Cego("marcadores da casa abaixo do mínimo (%d < %d)" % (len(casa), MIN_CASA))
    return cred, casa


def _carregar_marcadores(caminho=None):
    p = Path(caminho) if caminho else _PRIV_MARCADORES
    if not p.is_file():
        raise Cego("conjunto privado de marcadores ausente")
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception as ex:  # noqa: BLE001
        raise Cego("conjunto privado de marcadores ilegível (%s)" % type(ex).__name__)
    return validar_marcadores(d)


def _variantes(caminho):
    c = caminho.replace("\\", "/")
    return sorted({c, c.replace("/", "\\"), c.replace("/", "\\\\"), c.replace("/", "\\/"), c.replace("/", "%2F")})


# (27/11/2026, claude-site-custodia, C18 v415, P0d; ordem da gerência c1) os ids NEUTROS da lista dos retirados: os exigidos, o padrão do id
# neutro (os dois itens que ficam com o nome, convite_testflight e so_no_privado, entram nele) e a mensagem do cego. Ferramenta pública não
# nomeia item retirado: nem o id de antes (a lista privada o guarda em nome_privado, que nunca se lê aqui), nem o que o item é.
IDS_EXIGIDOS = ("retirado_1", "retirado_2", "convite_testflight")
ID_NEUTRO = re.compile(r"(?:retirado_[1-9][0-9]{0,3}|convite_testflight|so_no_privado)")
MSG_IDS_NEUTROS = "a lista privada não traz os ids neutros: regerar (P2, passo 1)"


def _id_publico(iid, pos):
    """(27/11/2026, P0d) o id que vai às regras, ao relatório e ao stdout: o id neutro, como está; outro id (fora do padrão neutro) só pela
    posição dele na lista (item_nao_neutro_<n>, a partir de 1): ferramenta pública não nomeia item retirado."""
    return iid if ID_NEUTRO.fullmatch(iid) else "item_nao_neutro_%d" % pos


def _rotulo_item(iid):
    """(27/11/2026, P0d) o rótulo do item nas mensagens e no stdout: [item retirado_1]; o id que não é neutro (nem posição) nunca sai."""
    s = str(iid)
    return "[item %s]" % (s if ID_NEUTRO.fullmatch(s) or re.fullmatch(r"item_nao_neutro_[0-9]{1,5}", s) else "fora do padrão neutro")


def validar_retirados(d, checar_ordem=True):
    """A lista do que não se publica (§2.1 do brief do P0). Ausente, ilegível ou incompleta: Cego.
    AO LADO (27/11/2026, P0b; §1.3 e achado I5.10): lê TODOS os itens, sem nome fixo — a união dos prefixos, caminhos e sha256 de todos
    os itens e de todos os repositórios, com o id do item em cada regra (o rótulo no relatório). Os três itens de então (os dois itens
    retirados, pelo id de então, e o convite_testflight) seguiam obrigatórios; um item a mais (so_no_privado) é aceito; o código sozinho
    do convite vem só do item convite_testflight. Era: só os três itens, pelo nome. (P0d: os ids de então saíram deste texto: ferramenta
    pública não nomeia item retirado.)
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; ordem da gerência c1): exige os ids NEUTROS retirado_1, retirado_2 e
    convite_testflight; sem um deles, cego com MSG_IDS_NEUTROS, que não cita id nenhum da lista. so_no_privado, retirado_3 e qualquer outro
    item vêm pelo leitor genérico (a união dos prefixos, caminhos e sha256); o retirado_1 traz, ele mesmo, prefixos e sha256, e o
    retirado_2, caminhos e sha256 (as mesmas checagens de antes, pelo id neutro). Um id fora do padrão neutro entra nas regras e no relatório
    só pela posição (_id_publico); o nome_privado de cada item nunca é lido. Era: os três itens exigidos pelo id de então."""
    try:
        if not isinstance(d, dict) or d.get("schema") != "iald.central_publica.retirados_do_ar/v1":
            raise _Invalida("schema")
        if checar_ordem:
            o = Path(d["ordem"]["arquivo"])
            if not o.is_file() or _sha(o.read_bytes()) != d["ordem"]["sha256"]:
                raise _Invalida("a ordem do operador não confere por sha256")
        if not isinstance(d.get("itens"), list):
            raise _Invalida("itens")
        itens, publico = {}, {}
        for pos, i in enumerate(d["itens"], 1):
            if not isinstance(i, dict) or not isinstance(i.get("id"), str) or not i["id"] or i["id"] in itens:
                raise _Invalida("id")
            itens[i["id"]] = i
            publico[i["id"]] = _id_publico(i["id"], pos)
        # AO LADO (27/11/2026, P0d): os ids NEUTROS exigidos; a mensagem não cita id nenhum. Era: os três itens pelo id de então
        if not set(IDS_EXIGIDOS) <= set(itens):
            raise Cego(MSG_IDS_NEUTROS)
        pre_it, cam_it, sha_it = defaultdict(set), defaultdict(set), defaultdict(set)
        for iid, it in itens.items():
            for chave, alvo in (("prefixos", pre_it), ("caminhos", cam_it)):
                v = it.get(chave, {})
                if not isinstance(v, dict):
                    raise _Invalida(chave)
                for lst in v.values():
                    if not isinstance(lst, list):
                        raise _Invalida(chave)
                    for p in lst:
                        if not isinstance(p, str) or not p.replace("\\", "/").strip("/"):
                            raise _Invalida("caminho vazio")
                        alvo[p.replace("\\", "/")].add(publico[iid])
            ss = it.get("sha256", [])
            if not isinstance(ss, list):
                raise _Invalida("sha256")
            for s in ss:
                if not isinstance(s, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", s):
                    raise _Invalida("sha256 inválido")
                sha_it[s.lower()].add(publico[iid])
        # AO LADO (27/11/2026, P0d): as mesmas checagens dos dois itens, pelo id neutro e com o rótulo [item retirado_N]
        r1, r2, cv = itens["retirado_1"], itens["retirado_2"], itens["convite_testflight"]
        if not isinstance(r1.get("prefixos"), dict) or not any(r1["prefixos"].values()) or not r1.get("sha256"):
            raise _Invalida("o %s sem prefixos ou sem sha256" % _rotulo_item("retirado_1"))
        if not isinstance(r2.get("caminhos"), dict) or not any(r2["caminhos"].values()) or not r2.get("sha256"):
            raise _Invalida("o %s sem caminhos ou sem sha256" % _rotulo_item("retirado_2"))
        padrao = re.compile(cv["padrao"])
        codigos = cv["codigos"]
        if not isinstance(codigos, list) or not codigos or not all(isinstance(c, str) and re.fullmatch(r"[A-Za-z0-9]{6,}", c) for c in codigos):
            raise _Invalida("códigos do convite ausentes ou inválidos")
        if not isinstance(cv.get("marcador"), str) or not cv["marcador"]:
            raise _Invalida("marcador")
    except Cego:
        raise
    except _Invalida as ex:
        raise Cego("lista de retirados inválida (%s)" % ex)
    except Exception as ex:  # noqa: BLE001
        raise Cego("lista de retirados inválida (%s)" % type(ex).__name__)
    agulhas = defaultdict(dict)
    for p, ids in list(pre_it.items()) + list(cam_it.items()):
        seg = [s for s in p.split("/") if s]
        for v in _variantes(p):
            agulhas[seg[-1]].setdefault(v, set()).update(ids)
    return {"sha": set(sha_it), "sha_itens": {s: sorted(i) for s, i in sha_it.items()},
            "prefixos": sorted(pre_it), "prefixos_itens": {p.lower(): sorted(i) for p, i in pre_it.items()},
            "caminhos": set(cam_it), "caminhos_itens": {p.lower(): sorted(i) for p, i in cam_it.items()},
            "agulhas": [(k, sorted((v, sorted(ids)) for v, ids in vs.items())) for k, vs in sorted(agulhas.items())],
            "padrao": padrao, "codigos": list(codigos), "n_itens": len(itens), "itens": sorted(publico.values())}


def _carregar_retirados(caminho):
    p = Path(caminho)
    if not p.is_file():
        raise Cego("lista de retirados ausente: %s" % p)
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception as ex:  # noqa: BLE001
        raise Cego("lista de retirados ilegível (%s)" % type(ex).__name__)
    return validar_retirados(d)


def _carregar_decisao():
    if not DECISAO.is_file():
        raise Cego("ACOMPANHAMENTO_SO_PRIVADO.json ausente")
    try:
        d = json.loads(DECISAO.read_text(encoding="utf-8"))
        o = Path(d["ordem"]["arquivo"])
        if not o.is_file() or _sha(o.read_bytes()) != d["ordem"]["sha256"]:
            raise _Invalida("a fala do operador não confere por sha256")
        mv = d["manter_versao_publica"]["nucleo"]
        pub = {rel: e["sha256_publicado"] for rel, e in mv.items() if rel.endswith("_FINAL.py")}
        if not pub or not all(re.fullmatch(r"[0-9a-f]{64}", s) for s in pub.values()):
            raise _Invalida("nenhum FINAL publicado")
    except _Invalida as ex:
        raise Cego("ACOMPANHAMENTO_SO_PRIVADO.json inválido (%s)" % ex)
    except Exception as ex:  # noqa: BLE001
        raise Cego("ACOMPANHAMENTO_SO_PRIVADO.json inválido (%s)" % type(ex).__name__)
    return pub


def _carregar_excecoes(caminho=None):
    """§1.2 do brief do P0b (decisão 2): a lista PRIVADA de exceções por arquivo. Ausente = vazia; presente e malformada, ou com o esquema
    errado, = cego. Cada entrada: repo (o nome da pasta do preparo; no modo site, site), caminho (POSIX, relativo à raiz do repositório),
    sha256 dos bytes PÚBLICOS, bytes, classes (só as de CLASSES_EXCETUAVEIS) e motivo. Devolve ({(repo, caminho): entrada}, sha256)."""
    p = Path(caminho) if caminho else EXCECOES_CONFERIDOR
    if not p.exists():
        return {}, None
    try:
        b = p.read_bytes()
        d = json.loads(b.decode("utf-8"))
        if not isinstance(d, dict) or d.get("schema") != "iald.central_publica.excecoes_conferidor/v1":
            raise _Invalida("esquema")
        ents = d.get("entradas")
        if not isinstance(ents, list):
            raise _Invalida("entradas")
        out = {}
        for e in ents:
            if not isinstance(e, dict):
                raise _Invalida("entrada")
            repo, cam, sha, nb, cls, mot = (e.get(k) for k in ("repo", "caminho", "sha256", "bytes", "classes", "motivo"))
            if not (isinstance(repo, str) and repo.strip() == repo and repo and "/" not in repo and "\\" not in repo):
                raise _Invalida("repo")
            if not (isinstance(cam, str) and cam and "\\" not in cam and not cam.startswith("/") and ".." not in cam.split("/")):
                raise _Invalida("caminho")
            if not (isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{64}", sha)):
                raise _Invalida("sha256")
            if not (isinstance(nb, int) and not isinstance(nb, bool) and nb >= 0):
                raise _Invalida("bytes")
            if not (isinstance(cls, list) and cls and all(isinstance(c, str) and c in CLASSES_EXCETUAVEIS for c in cls)):
                raise _Invalida("classes")
            if not (isinstance(mot, str) and mot.strip()):
                raise _Invalida("motivo")
            if (repo, cam) in out:
                raise _Invalida("entrada repetida")
            out[(repo, cam)] = {"repo": repo, "caminho": cam, "sha256": sha, "bytes": nb, "classes": frozenset(cls)}
        return out, _sha(b)
    except _Invalida as ex:
        raise Cego("EXCECOES_CONFERIDOR.json inválido (%s)" % ex)
    except Exception as ex:  # noqa: BLE001
        raise Cego("EXCECOES_CONFERIDOR.json inválido (%s)" % type(ex).__name__)


def _env_git():
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    env.pop("GIT_LITERAL_PATHSPECS", None)
    return env


def _git(args, nucleo, entrada=None):
    try:
        r = subprocess.run(["git", "--no-optional-locks", "-C", str(nucleo)] + args, input=entrada, capture_output=True, env=_env_git())
    except OSError as ex:
        raise FalhaLeitura("git não roda (%s)" % type(ex).__name__)
    if r.returncode != 0:
        raise FalhaLeitura("git %s: rc %d" % (args[0], r.returncode))
    return r.stdout


def _head_de(pasta):
    """O HEAD do alvo, se for clone git (só leitura); None se não for."""
    try:
        r = subprocess.run(["git", "--no-optional-locks", "-C", str(pasta), "rev-parse", "HEAD"], capture_output=True, env=_env_git())
    except OSError:
        return None
    s = r.stdout.decode("ascii", "replace").strip()
    return s if r.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", s) else None


def bundles_soltos_head(nucleo):
    """D2 (ii): {caminho: sha256} dos pacotes de julho soltos do núcleo, lidos do blob no HEAD (git ls-tree + cat-file --batch)."""
    sel = []
    for e in _git(["ls-tree", "-r", "-z", "HEAD", "--", "patents"], nucleo).split(b"\0"):
        if not e:
            continue
        meta, _, cam = e.partition(b"\t")
        partes = meta.split()
        cam = cam.decode("utf-8", "replace")
        if len(partes) == 3 and partes[1] == b"blob" and RX_BAK_SOLTO.match(cam):
            sel.append((partes[2].decode(), cam))
    if not sel:
        return {}
    saida = _git(["cat-file", "--batch"], nucleo, entrada=("\n".join(o for o, _ in sel) + "\n").encode())
    out, pos = {}, 0
    for oid, cam in sel:
        fim = saida.index(b"\n", pos)
        cab = saida[pos:fim].split()
        if len(cab) != 3 or cab[0].decode() != oid or cab[1] != b"blob":
            raise FalhaLeitura("git cat-file: resposta inesperada")
        n = int(cab[2])
        blob = saida[fim + 1:fim + 1 + n]
        if len(blob) != n:
            raise FalhaLeitura("git cat-file: blob truncado")
        out[cam] = _sha(blob)
        pos = fim + 1 + n + 1
    return out


def _cargas_aceitas(nucleo):
    """Decisão 4 (P0b): a declaração xz_sha256 nas cópias do um.py do cofre do núcleo, lida por git grep no HEAD, nunca digitada. Aceito =
    o valor que as cópias declaram, se todas declaram o mesmo; se divergirem, nenhum. Devolve (conjunto aceito, resumo só de contagens)."""
    try:
        r = subprocess.run(["git", "--no-optional-locks", "-C", str(nucleo), "grep", "-n", "-I", "-z", "--full-name", "-F", "-e",
                            "xz_sha256", "HEAD", "--", "vault"], capture_output=True, env=_env_git())
    except OSError as ex:
        raise FalhaLeitura("git não roda (%s)" % type(ex).__name__)
    if r.returncode not in (0, 1) or r.stderr.strip():
        raise FalhaLeitura("git grep da declaração da carga: rc %d, %d linhas no stderr" % (r.returncode, len(r.stderr.splitlines())))
    por_copia = defaultdict(set)
    for linha in r.stdout.split(b"\n"):
        partes = linha.split(b"\0")
        if len(partes) < 3:
            continue
        nome = partes[0].decode("utf-8", "replace")
        nome = nome[5:] if nome.startswith("HEAD:") else nome
        if nome.rsplit("/", 1)[-1] != "um.py":
            continue
        for s in RX_XZ_DECL.findall(b"\0".join(partes[2:]).decode("utf-8", "replace")):
            por_copia[nome].add(s)
    valores = set().union(*por_copia.values()) if por_copia else set()
    aceito = next(iter(valores)) if len(valores) == 1 else None
    return ({aceito} if aceito else set()), {"copias_que_declaram": len(por_copia), "valores_distintos": len(valores), "aceito": aceito}


_UM = None


def _backend():
    """O módulo do contêiner (backend/app/um_acom.py), importado uma vez: abre o um.acom, dá o MAGIC e monta o contêiner do autoteste."""
    global _UM
    if _UM is None:
        if str(BACKEND) not in sys.path:
            sys.path.insert(0, str(BACKEND))
        try:
            from app import um_acom as UM
        except Exception as ex:  # noqa: BLE001
            raise FalhaLeitura("backend/app/um_acom.py não importa (%s)" % type(ex).__name__)
        _UM = UM
    return _UM


def _prefixo_acom(magic):
    """A família do contêiner, tirada do MAGIC do backend (sem a versão nem o NUL do fim): um contêiner de outra versão não passa como binário."""
    p = magic.rstrip(b"\x00").rstrip(b"0123456789")
    return p or magic


def carregar_indice_com_sha(D):
    """O índice do preparo e o sha256 dos bytes de INDICE_PUBLICO.json que foram lidos (None, se o índice vier só das partes)."""
    p = Path(D) / "INDICE_PUBLICO.json"
    try:
        if p.is_file():
            b = p.read_bytes()
            arq = json.loads(b.decode("utf-8"))["arquivos"]
            sha = _sha(b)
        else:
            cab = json.loads((Path(D) / "INDICE_PUBLICO_PARTES" / "PARTES.json").read_text(encoding="utf-8"))
            arq, sha = [], None
            for pt in cab["partes"]:
                arq += json.loads((Path(D) / pt["arquivo"]).read_text(encoding="utf-8"))["arquivos"]
        return {a["caminho"]: a for a in arq}, sha
    except Exception as ex:  # noqa: BLE001
        raise FalhaLeitura("índice de %s ilegível (%s)" % (D, type(ex).__name__))


def carregar_indice(D):
    return carregar_indice_com_sha(D)[0]


class Ctx:
    """As listas carregadas (o que a conferência sabe), separadas das contagens. pre: o que o processo principal já mediu (os pacotes de
    julho do HEAD, as cargas aceitas, as exceções, o modo) e repassa aos trabalhadores, que não refazem o git."""

    def __init__(self, retirados=None, marcadores=None, terceiros=None, nucleo=None, precisa_t2=True, pre=None):
        pre = pre or {}
        self.teste = bool(retirados or marcadores or terceiros)
        self.origem = {"retirados": str(retirados or RETIRADOS_PADRAO), "marcadores": "teste" if marcadores else "privado (rotina da casa)",
                       "terceiros": "teste" if terceiros else "privado (rotina da casa)"}
        if _ids_cred_da_guarda() != _IDS_CRED:
            raise Cego("os ids de credencial da guarda mudaram: o conferidor está desatualizado")
        self.pad, self.n_terceiros = _definicoes_do_conferir(terceiros)
        self._terc_original = self.pad["TERC"]          # para plantar o caso do terceiro (amostra da lista; nunca impressa)
        self.marc_cred, self.marc_casa = _carregar_marcadores(marcadores)
        rp = Path(retirados) if retirados else RETIRADOS_PADRAO
        self.ret = _carregar_retirados(rp)
        self.ret_sha256_lista = _sha(rp.read_bytes())
        self.convite_rx = [CONVITE, self.ret["padrao"]]
        self.codigos_rx = [re.compile(r"(?<![A-Za-z0-9])" + re.escape(c) + r"(?![A-Za-z0-9])", re.I) for c in self.ret["codigos"]]
        self.codigos_lower = [c.lower() for c in self.ret["codigos"]]
        self.publicados = _carregar_decisao()
        self.publicados_sha = set(self.publicados.values())
        self.nucleo = Path(nucleo).resolve() if nucleo else NUCLEO_PADRAO
        # AO LADO (27/11/2026, P0b; achado I1.14 d): o MAGIC sai do backend (UM.MAGIC), não de um literal
        self.magic = _backend().MAGIC
        self.prefixo_acom = _prefixo_acom(self.magic)
        if "excecoes" in pre:
            self.excecoes, self.excecoes_sha256 = pre["excecoes"], pre["excecoes_sha256"]
        else:
            self.excecoes, self.excecoes_sha256 = _carregar_excecoes()
        if "t2" in pre:
            self.t2 = pre["t2"]
        else:
            self.t2 = bundles_soltos_head(self.nucleo) if precisa_t2 else {}
        self.t2_shas = set(self.t2.values())
        if "cargas_aceitas" in pre:
            self.cargas_aceitas, self.cargas_info = set(pre["cargas_aceitas"]), pre["cargas_info"]
        elif precisa_t2:
            self.cargas_aceitas, self.cargas_info = _cargas_aceitas(self.nucleo)
        else:
            self.cargas_aceitas, self.cargas_info = set(), {"copias_que_declaram": 0, "valores_distintos": 0, "aceito": None}
        self.modo = pre.get("modo", "")
        self.exige_pypdf = bool(pre.get("exige_pypdf", False))
        self.repo = pre.get("repo", "")
        self.teto, self.teto_carga, self.teto_pdf = TETO, TETO_CARGA, TETO_PDF
        self._pares = {}
        self._pastas = None
        self.idx_nucleo = None

    def pre_para_trabalhador(self):
        return {"excecoes": self.excecoes, "excecoes_sha256": self.excecoes_sha256, "t2": self.t2, "cargas_aceitas": sorted(self.cargas_aceitas),
                "cargas_info": self.cargas_info, "modo": self.modo, "exige_pypdf": self.exige_pypdf, "repo": self.repo}

    def resumo(self):
        return {"origem": self.origem, "listas_de_teste": self.teste, "retirados_sha256": self.ret_sha256_lista,
                "retirados_itens": self.ret["n_itens"], "retirados_ids": self.ret["itens"], "retirados_sha": len(self.ret["sha"]),
                "retirados_prefixos": len(self.ret["prefixos"]), "retirados_caminhos": len(self.ret["caminhos"]),
                "codigos_do_convite": len(self.ret["codigos"]), "marcadores_credencial": len(self.marc_cred),
                "marcadores_casa": len(self.marc_casa), "terceiros": self.n_terceiros, "finals_publicados": len(self.publicados),
                "excecoes_conferidor": len(self.excecoes), "excecoes_conferidor_sha256": self.excecoes_sha256,
                "bundles_soltos_no_head_do_nucleo": len(self.t2), "cargas_aceitas": self.cargas_info, "nucleo": str(self.nucleo),
                "magic_do_backend": self.magic.hex(), "repo": self.repo}

    def tolerado(self, sha, herdado=False, rel=None):
        """D2: (i) FINAL publicado (sha256_publicado), com o pacote de julho dentro dele (herdado); (ii) pacote de julho solto do núcleo
        igual ao blob do HEAD. Por sha256 (o mesmo conteúdo, onde estiver) ou, com TOLERANCIA_POR_SHA = False, só no próprio caminho."""
        if herdado:
            return True
        if TOLERANCIA_POR_SHA:
            return sha in self.publicados_sha or sha in self.t2_shas
        return rel is not None and (self.publicados.get(rel) == sha or self.t2.get(rel) == sha)

    def excecao_para(self, caminho, sha, repo=None):
        """§1.2: a exceção vale só quando os TRÊS batem: o repo, o caminho e o sha256 dos bytes que o conferidor de fato leu."""
        e = self.excecoes.get((repo if repo is not None else self.repo, caminho))
        return e if e is not None and e["sha256"] == sha else None

    def par_no_nucleo(self, patent_id, slug):
        """O FINAL do núcleo de uma patente (para o par de um manifesto achado no site ou numa pasta)."""
        k = (patent_id, slug)
        if k not in self._pares:
            achado = None
            pd = self.nucleo / "patents"
            if patent_id and slug and pd.is_dir():
                for d in sorted(pd.iterdir()):
                    f = d / ("%s_FINAL.py" % slug)
                    if d.is_dir() and d.name.startswith(str(patent_id) + "_") and f.is_file():
                        achado = _ler_final(f.read_bytes())
                        break
            self._pares[k] = achado
        return self._pares[k]

    def pasta_da_patente(self, patent_id):
        """O nome da pasta de uma patente no núcleo (<id>_<slug>), para conferir a entrada do retrato contra os retirados."""
        if self._pastas is None:
            pd = self.nucleo / "patents"
            self._pastas = {}
            if pd.is_dir():
                for d in sorted(pd.iterdir()):
                    if d.is_dir() and "_" in d.name:
                        self._pastas.setdefault(d.name.split("_", 1)[0], d.name)
        return self._pastas.get(str(patent_id))


def _ler_final(b):
    """Só os pinos de um FINAL (para o par): sha256, COMBINED e MANIFEST; None se não for FINAL."""
    mc, mm = RX_COMB.findall(b), RX_MAN.findall(b)
    if len(mc) != 1 or len(mm) != 1:
        return None
    try:
        man = json.loads(mm[0].decode("utf-8"))
    except Exception:  # noqa: BLE001
        man = None
    return {"sha256": _sha(b), "combined": mc[0].decode(), "manifest": man, "bytes": len(b)}


def _retirado_por_caminho(rel, ctx):
    """Os ids dos itens retirados cujo prefixo ou caminho casa com rel (sem caixa, como no conferidor do delta)."""
    rl = rel.replace("\\", "/").lower()
    ids = set(ctx.ret["caminhos_itens"].get(rl, ()))
    for p, its in ctx.ret["prefixos_itens"].items():
        if rl.startswith(p):
            ids.update(its)
    return ids


def _sha_retirado(b, ctx, cont, h, topo=False, sha=None):
    """§1.7 e achado I1.4: o sha256 de item retirado do ar reprova em qualquer objeto e em qualquer profundidade — o de topo,
    retirado_sha_arquivo; o de dentro (membro, conteúdo descomprimido, bloco decodificado, carga), retirado_sha_objeto. Cada objeto é
    conferido uma vez (o de topo não conta duas)."""
    s = sha or _sha(b)
    ids = ctx.ret["sha_itens"].get(s)
    if ids:
        classe = "retirado_sha_arquivo" if topo else "retirado_sha_objeto"
        cont.marca(classe, 1, h)
        for i in ids:
            cont.retirados_por_item[i][classe] += 1
    return s


# ── o texto ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def _paridade_nul(b, amostra=8192):
    """(27/11/2026, claude-site-custodia, C18 v415, P0c; achado IMPORTANTE da verificação do P0b) O padrão de NUL do UTF-16 sem BOM, o MESMO
    do _decodificar (de onde saiu, sem mudar): mais de 40% de NUL nos bytes de uma paridade e menos de 10% na outra; os ímpares cheios de
    NUL dão utf-16-le, os pares, utf-16-be. amostra: quantos bytes do começo contam (o _decodificar, 8 KB, como antes; o _texto_estrito,
    None = todos os bytes do bloco). Devolve "utf-16-le", "utf-16-be" ou None."""
    a = b if amostra is None else b[:amostra]
    if len(a) < 8 or not a.count(0):
        return None
    metade = max(1, len(a) // 2)
    par, impar = a[0::2].count(0), a[1::2].count(0)
    if impar > 0.4 * metade and par < 0.1 * metade:
        return "utf-16-le"
    if par > 0.4 * metade and impar < 0.1 * metade:
        return "utf-16-be"
    return None


def _decodificar(b):
    """UTF-16 é decodificado antes dos padrões (R2); binário vira latin-1 (os padrões são ASCII)."""
    if b[:3] == b"\xef\xbb\xbf":
        return b[3:].decode("utf-8", "replace"), "utf-8"
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return b.decode("utf-16", "replace"), "utf-16"
    # AO LADO (27/11/2026, P0c): o padrão de NUL saiu para _paridade_nul (o mesmo, nos primeiros 8 KB), que o _texto_estrito também usa
    cod = _paridade_nul(b)
    if cod is not None:
        return b.decode(cod, "replace"), "utf-16"
    if b[:8] ==b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        return b.decode("latin-1") + " " + b.decode("utf-16-le", "replace"), "ole"
    try:
        return b.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        t = b.decode("utf-8", "replace")
        if t.count("\ufffd") > max(64, len(t) // 20):
            return b.decode("latin-1"), "binario"
        return t, "utf-8"


_FORA_ASCII_IMPRIMIVEL = re.compile(r"[^\x20-\x7e\t\r\n]")


def _frac_imprimivel(t):
    """A fração de caracteres imprimíveis (isprintable() ou \\t\\r\\n)."""
    if not t:
        return 1.0
    ruins = sum(1 for m in _FORA_ASCII_IMPRIMIVEL.finditer(t) if not m.group(0).isprintable())
    return 1.0 - ruins / len(t)


def _texto_estrito(raw):
    """Decisão 3 da gerência (P0b): o critério ESTRITO de texto. Decodifica em UTF-8 estrito, ou em UTF-16 com BOM, ou em UTF-16 sem BOM
    se 90% ou mais das unidades forem imprimíveis; e o texto tem de ter 95% ou mais de caracteres imprimíveis. Devolve (texto,
    codificação), ou (None, None).
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado IMPORTANTE da verificação do P0b): o UTF-16 sem BOM é decidido ANTES
    do UTF-8 e SÓ com o padrão de NUL (_paridade_nul, o do _decodificar, contado em todos os bytes do bloco); sem o padrão, nunca é UTF-16.
    O UTF-16 de texto ASCII é UTF-8 válido (um NUL a cada dois bytes): tentado depois do UTF-8, caía no corte dos 95% e nunca era
    reconhecido; e o ramo que rodava (só quando o UTF-8 falhava) aceitava como UTF-16 bytes que não o são (cp1252, latin-1, o base64 de
    uma corrida hex), lidos como ideogramas imprimíveis. Com o padrão, um byte solto no fim (comprimento ímpar) não impede a leitura: vale
    o prefixo par (o _decodificar, no arquivo de topo, já o lia com replace). O UTF-16 com BOM segue como na decisão 3. Era: o BOM; o
    UTF-8; e, só se o UTF-8 falhasse, o UTF-16-LE e depois o -BE com 90% de unidades imprimíveis, sem o padrão de NUL."""
    if raw is None:
        return None, None
    t, enc = None, None
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        try:
            t, enc = raw.decode("utf-16"), "utf-16"
        except UnicodeDecodeError:
            t = None
    if t is None:
        cod = _paridade_nul(raw, amostra=None)
        if cod is not None:
            try:
                u = raw[:len(raw) - len(raw) % 2].decode(cod)
            except UnicodeDecodeError:
                u = None
            if u is not None and _frac_imprimivel(u) >= 0.90:
                t, enc = u, "utf-16"
    if t is None:
        try:
            t, enc = raw.decode("utf-8-sig"), "utf-8"
        except UnicodeDecodeError:
            t = None
    if t is None or _frac_imprimivel(t) < 0.95:
        return None, None
    return t, enc


def _uniao(spans):
    out = []
    for a, b in sorted(spans):
        if out and a < out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def _dentro(a, b, spans):
    return any(x <= a and b <= y for x, y in spans)


def _sobrepoe(a, b, spans):
    return any(a < y and x < b for x, y in spans)


def _classes(t, ctx, cont, h, xml=False):
    """As classes de texto num pedaço (os blocos longos já apagados). R5 em todo escopo; o resto, no escopo completo."""
    c = Counter()
    tl = t.lower()
    conv = []
    if "testflight" in tl:
        conv = _uniao([m.span() for rx in ctx.convite_rx for m in rx.finditer(t)])
        c["convite_url"] += len(conv)
    for cod, rx in zip(ctx.codigos_lower, ctx.codigos_rx):
        if cod in tl:
            c["convite_codigo"] += sum(1 for m in rx.finditer(t) if not _dentro(m.start(), m.end(), conv))
    if MASK_CONVITE in t:
        c["convite_marcador"] += t.count(MASK_CONVITE)
    if "patents" in tl and any(p in tl for p in PASTAS_ACOMP):
        c["caminho_acompanhamento"] += sum(1 for _ in CAMINHO_ACOMP.finditer(t))
    if "path=" in tl and any(p in tl for p in PASTAS_ACOMP):
        c["caminho_acompanhamento"] += sum(1 for _ in CAMINHO_ACOMP_QUERY.finditer(t))
    cnj = [m.span() for m in CNJ.finditer(t)]
    c["cnj"] += len(cnj)
    if ctx.ret["sha"]:
        for m in HEX64.finditer(t):
            ids = ctx.ret["sha_itens"].get(m.group(0).lower())
            if ids:
                c["retirado_sha"] += 1
                for i in ids:
                    cont.retirados_por_item[i]["retirado_sha"] += 1
    for agulha, variantes in ctx.ret["agulhas"]:
        if agulha in t:
            for v, ids in variantes:
                n = t.count(v)
                if n:
                    c["retirado_caminho"] += n
                    for i in ids:
                        cont.retirados_por_item[i]["retirado_caminho"] += n
    if h["escopo"] == "completo":
        p = ctx.pad
        tp = re.sub(r"<[^>]+>", "", t) if xml else t
        c["cpf"] += sum(1 for _ in p["CPF"].finditer(tp))
        c["rg"] += sum(1 for _ in p["RG"].finditer(tp))
        c["telefone"] += sum(1 for _ in p["FONE"].finditer(tp))
        c["email_pessoal"] += sum(1 for _ in p["EMAIL_PESSOAL"].finditer(tp))
        cep, nasc = [], []
        for m in p["ENDERECO"].finditer(tp):
            g = m.group(0).lower()
            if g.startswith("cep"):
                cep.append(m.span())
            elif "nasc" in g:
                nasc.append(m.span())
            else:
                c["endereco"] += 1
        cep = _uniao(cep + [m.span() for m in CEP_ROT.finditer(tp)])
        c["cep_rotulado"] += len(cep)
        c["cep_nao_rotulado"] += sum(1 for m in CEP_NR.finditer(tp) if not _sobrepoe(m.start(), m.end(), cep))
        c["nascimento"] += len(_uniao(nasc + [m.span() for m in NASC.finditer(tp)]))
        n = sum(1 for _ in p["TOKENS"].finditer(tp))
        for m in p["ATRIB"].finditer(tp):
            if not (p["FALSO"].search(m.group(0)) or p["FALSO"].search(m.group(2))) and _sha(m.group(2).encode()) not in p["APROVADOS"]:
                n += 1
        c["credencial"] += n
        c["marcador_credencial"] += sum(1 for rx in ctx.marc_cred for m in rx.finditer(tp) if not FAKE.search(m.group(0)))
        c["marcador_casa"] += sum(1 for rx in ctx.marc_casa for _ in rx.finditer(tp))
        c["terceiro"] += sum(1 for _ in p["TERC"].finditer(tp))
        c["escritorio"] += sum(1 for m in p["ESCRIT"].finditer(tp) if not CNJ.fullmatch(m.group(0).strip()))
    for k, v in c.items():
        cont.marca(k, v, h)


def _apagar(t, spans):
    out, pos = [], 0
    for a, b in _uniao(spans):
        out.append(t[pos:a])
        out.append(" ")
        pos = b
    out.append(t[pos:])
    return "".join(out)


def _parece_codificado(core):
    """A mistura de símbolos de um dado codificado (base64 de bytes: ~41% maiúsculas, ~41% minúsculas, ~16% dígitos). Uma corrida de
    identificador (um veredito em MAIÚSCULAS_COM_SUBLINHADO, medido no selo da fronteira) ou de um símbolo só não é bloco."""
    a = core[:20000]
    n = len(a)
    up = len(re.findall(r"[A-Z]", a))
    lo = len(re.findall(r"[a-z]", a))
    dg = len(re.findall(r"[0-9]", a))
    return len(set(a)) >= DIVERSIDADE_B64 and up >= 0.15 * n and lo >= 0.15 * n and dg >= 0.04 * n


def _classificar_b64(g):
    """AO LADO (27/11/2026, P0b): a diversidade de uma corrida do alfabeto do base64 ("hex", "base64" ou None, de pouca diversidade).
    Não decide mais se a corrida é decodificada; só se o binário sem sentido em que ela decodificar é bloco opaco ou ruído."""
    core = g.rstrip("=")
    if _HEXFULL.fullmatch(core):
        return "hex" if len(set(core)) >= DIVERSIDADE_HEX else None
    return "base64" if _parece_codificado(core) else None


def _junto_ml64(trecho):
    linhas = [ln.strip().rstrip(",").strip("\"'").strip() for ln in trecho.splitlines() if ln.strip()]
    return linhas, "".join(linhas)


def achar_blocos(t, ignorar=()):
    """As corridas longas (R2) que podem ser blocos, na ordem de preferência: (início, fim, tipo, texto do bloco, diverso). Base64 em
    várias linhas, base64 (padrão, url, escapado do JSON), hex e base85 (ascii85, rfc1924, z85).
    O de várias linhas vem primeiro: uma carga fatiada em linhas (o um.py guarda o kernel numa lista de pedaços de 20.000 caracteres,
    medido) só abre junta; pedaço por pedaço, cada um seria um bloco opaco falso.
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achados I1.2 e CRITICO.6, decisão 3): toda corrida de 1.000 caracteres ou
    mais vira candidata, QUALQUER que seja a diversidade, e é decodificada em texto(); "diverso" só diz se o binário sem sentido em que
    ela decodificar é bloco opaco (reprova) ou ruído (informativa, e o texto cru segue lido). Era: só a corrida diversa virava bloco."""
    cands = []
    for m in ML64.finditer(t):
        if _sobrepoe(m.start(), m.end(), ignorar):
            continue
        linhas, junto = _junto_ml64(m.group(0))
        if len(junto) < LIMITE_BLOCO:
            continue
        so_hex = all(_HEXFULL.fullmatch(ln) for ln in linhas)
        nucleo_ = junto.rstrip("=")
        div = (not so_hex) and len(set(nucleo_[:20000])) >= DIVERSIDADE_ML and _parece_codificado(nucleo_)
        cands.append((m.start(), m.end(), "hex_linhas" if so_hex else "base64_linhas", junto, div))
    for m in RUN.finditer(t):
        a0, b0 = m.span()
        if _sobrepoe(a0, b0, ignorar):
            continue
        s = m.group(0)
        simples = []
        for mm in B64.finditer(s):
            g = mm.group(0)
            simples.append((a0 + mm.start(), a0 + mm.end(), "hex" if _HEXFULL.fullmatch(g.rstrip("=")) else "base64", g,
                            _classificar_b64(g) is not None))
        escapados = []
        if "\\/" in s or "\\n" in s:
            u = s.replace("\\/", "/").replace("\\n", "").replace("\\r", "")
            for mm in B64.finditer(u):
                g = mm.group(0)
                escapados.append((a0, b0, ("hex" if _HEXFULL.fullmatch(g.rstrip("=")) else "base64") + "_escapado", g,
                                  _classificar_b64(g) is not None))
        # a forma escapada do JSON vem antes quando é mais longa que todo pedaço cru (os pedaços são cortes dela, não blocos)
        if escapados and max(len(x[3]) for x in escapados) > max([len(x[3]) for x in simples] or [0]):
            cands.extend(escapados + simples)
        else:
            cands.extend(simples + escapados)
        for mm in B64URL.finditer(s):
            g = mm.group(0)
            core = g.rstrip("=")[:20000]
            if "-" in core or "_" in core:
                div = (core.count("-") + core.count("_")) <= 0.10 * len(core) and _parece_codificado(core)
                cands.append((a0 + mm.start(), a0 + mm.end(), "base64url", g, div))
        for rx, tipo in ((A85RUN, "ascii85"), (B85RUN, "base85"), (Z85RUN, "z85")):
            for mm in rx.finditer(s):
                g = mm.group(0)
                cands.append((a0 + mm.start(), a0 + mm.end(), tipo, g, len(set(g)) >= DIVERSIDADE_B85))
    if "<~" in t:
        for m in A85ADOBE.finditer(t):
            if not _sobrepoe(m.start(), m.end(), ignorar):
                cands.append((m.start(), m.end(), "ascii85_adobe", re.sub(r"\s", "", m.group(1)), True))
    return cands


def _z85(s):
    if hasattr(base64, "z85decode"):
        return base64.z85decode(s)
    alfa = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.-:+=^!/*?&<>()[]{}@%$#"
    val = {ch: i for i, ch in enumerate(alfa)}
    if len(s) % 5:
        raise ValueError("z85")
    out = bytearray()
    for i in range(0, len(s), 5):
        n = 0
        for ch in s[i:i + 5]:
            n = n * 85 + val[ch]
        out += n.to_bytes(4, "big")
    return bytes(out)


def _b64_completo(s):
    c = s.rstrip("=")
    return base64.b64decode(c + "=" * (-len(c) % 4))


def _b64_sem_ultimo(s):
    c = s.rstrip("=")[:-1]
    return base64.b64decode(c + "=" * (-len(c) % 4))


def _utf16_que_nao_decodifica(raw):
    """(27/11/2026, claude-site-custodia, C18 v415, P0d; regra da gerência c1 sobre o achado MENOR da verificação do P0c) O padrão de NUL dá
    UTF-16 (o _paridade_nul do _texto_estrito, em todos os bytes) e a decodificação ESTRITA do prefixo par falha (um surrogate solto: UTF-16
    truncado no meio de um par, ou WTF-16). Esse bloco é bloco opaco (falha fechada), nunca ruído. Sem 20% de NUL nos bytes não há o padrão
    (ele pede mais de 40% numa paridade): a conta rápida evita recortar os bytes."""
    if raw is None or len(raw) < 8 or raw.count(0) * 5 < len(raw):
        return False
    cod = _paridade_nul(raw, amostra=None)
    if cod is None:
        return False
    try:
        raw[:len(raw) - len(raw) % 2].decode(cod)
    except UnicodeDecodeError:
        return True
    return False


def _decodificar_bloco(tipo, s):
    """Todas as leituras possíveis do candidato; vale a primeira que dá zip, imagem, pacote ou texto (critério estrito); senão, a primeira
    que decodifica (binário). Devolve (bytes, natureza, texto, codificação).
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; regra da gerência c1): se nenhuma leitura dá zip, imagem, pacote ou texto e
    alguma delas tem o padrão de NUL do UTF-16 sem se decodificar no modo estrito (_utf16_que_nao_decodifica), a natureza é utf16_ilegivel,
    que o _tratar_bloco marca como bloco opaco qualquer que seja a diversidade. As outras leituras seguem tentadas antes: o surrogate truncado
    só no fim do base64 continua lido pela tentativa sem o último caractere. Era: binário, e a corrida pouco diversa ficava como ruído."""
    base = tipo.replace("_escapado", "").replace("_linhas", "")
    if base == "base64":
        tentativas = [lambda: _b64_completo(s), lambda: _b64_sem_ultimo(s)]
    elif base == "base64url":
        tentativas = [lambda: base64.urlsafe_b64decode(s.rstrip("=") + "=" * (-len(s.rstrip("=")) % 4))]
    elif base == "hex":
        # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado IMPORTANTE da verificação do P0b): sai a 3ª tentativa, o
        # base64 da corrida hex (_b64_completo): não é a leitura do tipo, e a falsa leitura UTF-16 dela vencia a leitura natural (o hex).
        # Era: tentativas = [lambda: bytes.fromhex(s), lambda: bytes.fromhex(s[:-1]), lambda: _b64_completo(s)]
        tentativas = [lambda: bytes.fromhex(s), lambda: bytes.fromhex(s[:-1])]
    elif base in ("ascii85", "base85", "z85", "ascii85_adobe"):
        tentativas = [lambda: base64.a85decode(s), lambda: base64.b85decode(s), lambda: _z85(s)]
    else:
        tentativas = []
    primeiro = None
    utf16_ilegivel = False
    for f in tentativas:
        try:
            r = f()
        except Exception:  # noqa: BLE001
            continue
        nat, t, enc = _natureza(r)
        if nat != "binario":
            return r, nat, t, enc
        if primeiro is None:
            primeiro = r
        utf16_ilegivel = utf16_ilegivel or _utf16_que_nao_decodifica(r)
    if primeiro is None:
        return None, "nao_decodifica", None, None
    if utf16_ilegivel:
        return primeiro, "utf16_ilegivel", None, None
    return primeiro, "binario", None, None


def _eh_imagem(b):
    return (b[:8] == b"\x89PNG\r\n\x1a\n" or b[:3] == b"\xff\xd8\xff" or b[:6] in (b"GIF87a", b"GIF89a")
            or (b[:4] == b"RIFF" and b[8:12] == b"WEBP"))


def _natureza(raw):
    """O que o bloco decodificado é: um pacote que se abre (R2: zip; gzip, tar e 7z, «abre, ou reprova»; e os da mesma família, xz,
    bz2 e zlib), uma imagem, um texto, ou binário que não se lê. Devolve (natureza, texto, codificação).
    AO LADO (27/11/2026, P0b; decisão 3): o texto pelo critério ESTRITO (_texto_estrito). Era: texto se os primeiros 64 KB
    decodificavam em UTF-8, ou se tinha o BOM do UTF-16."""
    if raw is None:
        return "nao_decodifica", None, None
    if raw[:2] == b"PK":
        return "zip", None, None
    if _eh_imagem(raw):
        return "imagem", None, None
    tp = _tipo(raw)
    if tp in _PACOTES:
        return tp, None, None
    if raw[:1] == b"\x78" and raw[1:2] in (b"\x01", b"\x5e", b"\x9c", b"\xda"):
        return "zlib", None, None
    t, enc = _texto_estrito(raw)
    if t is not None:
        return "texto", t, enc
    return "binario", None, None


def _pacote_abre(nat, raw):
    """Só para a corrida de pouca diversidade: o pacote em que ela decodifica abre de fato (o começo)? Se não abre, ela é ruído, como antes
    do P0b (a corrida diversa que decodifica num pacote que não abre segue reprovando: compactado_ilegivel)."""
    try:
        if nat == "zip":
            zipfile.ZipFile(io.BytesIO(raw)).infolist()
        elif nat == "gzip":
            zlib.decompressobj(31).decompress(raw, 65536)
        elif nat == "zlib":
            zlib.decompressobj().decompress(raw, 65536)
        elif nat == "xz":
            lzma.LZMADecompressor().decompress(raw, max_length=65536)
        elif nat == "bz2":
            bz2.BZ2Decompressor().decompress(raw, max_length=65536)
        elif nat == "tar":
            with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as tf:
                tf.next()
        return True
    except Exception:  # noqa: BLE001
        return False


def _tratar_bloco(tipo, s, diverso, onde, prof, ctx, cont, h, declarados=frozenset(), local=None):
    """Um candidato a bloco. Devolve True se o trecho é bloco (sai do texto cru) e False se é ruído (fica no texto cru e é lido com todas
    as classes). local: (início, fim, ignorar) do trecho no texto de topo, para a carga aceita ser reencontrada e aberta uma vez."""
    raw, nat, tdec, enc = _decodificar_bloco(tipo, s)
    if nat in ("nao_decodifica", "binario") and not diverso:
        return False
    if not diverso and (nat in _PACOTES or nat in ("zip", "zlib")) and not _pacote_abre(nat, raw):
        return False        # a corrida de pouca diversidade (uma lista de sha256 em linhas) que só por acaso começa com a magia de um pacote
    filho = dict(h, escopo="completo")
    if raw is not None and nat != "texto" and nat not in _PACOTES:
        _sha_retirado(raw, ctx, cont, h)       # o bloco decodificado (o texto e os pacotes são conferidos no examinar)
    if nat == "zip":
        cont.marca("bloco_zip", 1, h)
        _abrir_zip(raw, onde + "!" + tipo, prof, ctx, cont, h)
        return True
    if nat == "imagem":
        cont.marca("bloco_imagem", 1, h)
        return True
    if nat in _PACOTES:
        cont.marca("bloco_compactado", 1, h)
        if nat == "xz" and (ctx.cargas_aceitas or declarados):
            sx = _sha(raw)
            if sx in ctx.cargas_aceitas or sx in declarados:
                reg = cont.cargas_xz.setdefault(sx, _reg_carga())
                reg["aceita"] = reg["aceita"] or sx in ctx.cargas_aceitas
                reg["copias"] += 1
                reg["copias_declaradas"] += 1 if sx in declarados else 0
                # decisão 4: MEDIDO = declarado na mesma cópia = aceito, no texto de topo de um arquivo do disco -> aberta uma vez, no fim
                if sx in ctx.cargas_aceitas and sx in declarados and prof == 0 and h.get("fonte") and local is not None:
                    reg["na_regra"] += 1
                    _sha_retirado(raw, ctx, cont, h)
                    cont.cargas_pendentes.append({"sha256_xz": sx, "fonte": h["fonte"], "a": local[0], "b": local[1], "ignorar": list(local[2]),
                                                  "tipo": tipo, "onde": onde + "!" + tipo, "membro": h.get("membro"), "pat": h.get("pat"),
                                                  "excecao": h.get("excecao")})
                    return True
                reg["fora_da_regra"] += 1      # outro sha, sem a declaração, ou fora do topo: fica no teto normal
        examinar(raw, onde + "!" + tipo, prof, ctx, cont, filho)        # abre, ou reprova (o pacote conta a profundidade)
        return True
    if nat == "zlib":
        if prof + 1 > PROF_MAX:
            cont.marca("teto_estourado", 1, h)
            return True
        try:
            d = zlib.decompressobj()
            out = d.decompress(raw, h["orc"].rest + 1)
            if len(out) > h["orc"].rest or d.unconsumed_tail:
                cont.marca("teto_estourado", 1, h)
                return True
            if not d.eof:
                raise ValueError("zlib truncado")
        except Exception:  # noqa: BLE001
            cont.marca("compactado_ilegivel", 1, h)
            return True
        h["orc"].rest -= len(out)
        cont.marca("bloco_compactado", 1, h)
        examinar(out, onde + "!" + tipo + "!zlib", prof + 1, ctx, cont, filho)
        if d.unused_data:
            examinar(d.unused_data, onde + "!" + tipo + "!zlib!sobra", prof + 1, ctx, cont, filho)
        return True
    if nat == "texto":
        if prof + 1 > PROF_MAX:
            cont.marca("teto_estourado", 1, h)
            return True
        examinar(raw, onde + "!" + tipo + "!texto", prof + 1, ctx, cont, filho, texto_pronto=(tdec, enc))  # todas as classes e os blocos
        if not R2_LITERAL:
            cont.marca("bloco_texto_lido", 1, h)
            return True
    # AO LADO (27/11/2026, P0d; regra da gerência c1): chega aqui também o utf16_ilegivel (o padrão de NUL do UTF-16 sem a decodificação
    # estrita), de qualquer diversidade: bloco opaco, falha fechada (decodifica_em = utf16_ilegivel no registro)
    cont.marca("bloco_opaco", 1, h)
    isento = h.get("excecao") is not None and "bloco_opaco" in h["excecao"]["classes"]
    if len(cont.opacos) < 2000 and not isento:
        cont.opacos.append({"onde": onde, "tipo": tipo, "decodifica_em": nat, "chars": len(s), "sha256": _sha(s.encode("ascii", "replace"))})
    return True


def texto(t, onde, prof, ctx, cont, h, ignorar=(), xml=False):
    """O texto: cada corrida longa é decodificada (é aqui, e não em achar_blocos, que se decide se é bloco); o bloco sai do texto cru e é
    lido por dentro; o ruído fica no texto cru, que é lido com todas as classes."""
    decl = frozenset(RX_XZ_DECL.findall(t)) if "xz_sha256" in t else frozenset()
    aceitos, ruido = [], []
    ign = tuple(ignorar)
    for a, b, tipo, s, diverso in achar_blocos(t, ignorar):
        if _sobrepoe(a, b, aceitos):
            continue
        if _tratar_bloco(tipo, s, diverso, onde, prof, ctx, cont, h, declarados=decl, local=(a, b, ign)):
            aceitos.append((a, b))
        else:
            ruido.append((a, b))
    cont.marca("bloco_ruido", sum(1 for x, y in _uniao(ruido) if not _sobrepoe(x, y, aceitos)), h)
    spans = aceitos + list(ignorar)
    _classes(_apagar(t, spans) if spans else t, ctx, cont, h, xml=xml)


# ── os pacotes ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def _tipo(b):
    if b[:4] in (b"PK\x03\x04", b"PK\x05\x06", b"PK\x07\x08"):
        return "zip"
    if b[:2] == b"\x1f\x8b":
        return "gzip"
    if len(b) > 262 and b[257:262] == b"ustar":
        return "tar"
    if b[:6] == b"7z\xbc\xaf\x27\x1c":
        return "7z"
    if b[:6] == b"\xfd7zXZ\x00":
        return "xz"
    if b[:3] == b"BZh" and b[3:4] in b"123456789" and b[4:10] == b"\x31\x41\x59\x26\x53\x59":
        return "bz2"
    if b[:7] == b"Rar!\x1a\x07\x00" or b[:8] == b"Rar!\x1a\x07\x01\x00":
        return "rar"
    if b[:5] == b"%PDF-":
        return "pdf"
    if _eh_imagem(b):
        return "imagem"
    return "texto"


def _docket(nome):
    return nome.replace("\\", "/").rsplit("/", 1)[-1].lower() == "docket.yaml"


def membro_permitido(n, pid, slug):
    """As classes de membro do zip de um FINAL (§2.1 do desenho): PERMITIDO; o docket e o acompanhamento são tratados à parte."""
    if n.startswith("Patentes/Skygrid/") or n.startswith("patents/_formula_completa/"):
        return True
    pre = "patents/%s/" % pid
    if not pid or not n.startswith(pre):
        return False
    resto = n[len(pre):]
    if "/" in resto:
        return resto.split("/", 1)[0] in ("runner", "prototype_src", "dispositivo")
    return resto in ("components.json", "evidence.json", "evidence_verified.json", "render3d.json", slug + "_compiler.py",
                     slug + "_compilation.json", slug + "_FINAL.bundle_base64.bak.py")


def _nome_membro(cont, onde, n):
    return onde + "!" + (cont.anonimo("membro do acompanhamento") if _eh_acomp_membro(n) else n)


def _regras_de_nome(n, cont, h):
    """O nome de um membro (de zip, tar, 7z ou da carga), antes de saber se é arquivo: o acompanhamento e o docket (§1.1, achado I1.9).
    Devolve True se o nome é do acompanhamento ou do docket."""
    if _eh_acomp_membro(n):
        cont.marca("membro_acompanhamento", 1, h)
        return True
    if _docket(n):
        cont.marca("docket_tolerado" if h.get("tolerado") else "docket_fora_do_tolerado", 1, h)
        return True
    return False


def _ler_membro(z, info, h):
    """O membro com o teto: lê no máximo o que resta do orçamento + 1 byte."""
    with z.open(info) as f:
        data = f.read(h["orc"].rest + 1)
    return data


def _abrir_zip(b, onde, prof, ctx, cont, h, final=None):
    """AO LADO (27/11/2026, P0b; achado I1.9): o nome (acompanhamento e docket) é conferido ANTES de is_dir(); a entrada de diretório que
    traz bytes é lida; o comentário do zip e o de cada membro são lidos com todas as classes."""
    if prof + 1 > PROF_MAX:
        cont.marca("teto_estourado", 1, h)
        return None
    try:
        z = zipfile.ZipFile(io.BytesIO(b))
        infos = z.infolist()
    except Exception:  # noqa: BLE001
        cont.marca("compactado_ilegivel", 1, h)
        return None
    filho = dict(h, escopo="completo")
    if z.comment:
        texto(_decodificar(z.comment)[0], onde + "!comentario", prof + 1, ctx, cont, filho)
    shas, nomes = {}, Counter()
    for info in infos:
        n = info.filename
        especial = _regras_de_nome(n, cont, h)
        if info.comment:
            texto(_decodificar(info.comment)[0], _nome_membro(cont, onde, n) + "!comentario", prof + 1, ctx, cont, filho)
        if info.is_dir():
            if info.file_size == 0:
                continue
            cont.marca("zip_diretorio_com_bytes", 1, h)
        else:
            nomes[n] += 1
        if not especial and final is not None and not membro_permitido(n, final["pid"], final["slug"]):
            cont.marca("membro_fora_da_lista", 1, h)
            cont.fora_da_lista.append("%s: %s" % (final["rotulo"], n))
        if info.flag_bits & 0x1:
            cont.marca("compactado_cifrado", 1, h)
            continue
        if info.file_size > h["orc"].rest:
            cont.marca("teto_estourado", 1, h)
            break
        try:
            data = _ler_membro(z, info, h)
        except Exception:  # noqa: BLE001
            cont.marca("compactado_ilegivel", 1, h)
            continue
        if len(data) > h["orc"].rest:
            cont.marca("teto_estourado", 1, h)
            break
        h["orc"].rest -= len(data)
        shas[n] = _sha(data)
        examinar(data, _nome_membro(cont, onde, n), prof + 1, ctx, cont, filho, nome=n, sha_pronto=shas[n])
    shas["\0duplicados"] = sum(v - 1 for v in nomes.values())
    return shas


_MAGIA = {"gzip": b"\x1f\x8b", "xz": b"\xfd7zXZ\x00", "bz2": b"BZh"}


def _descomprimir(b, tipo, h):
    """gzip, xz e bz2, de um ou de vários fluxos seguidos, com o teto. Devolve (o descomprimido, a sobra depois do último fluxo).
    AO LADO (27/11/2026, P0b; achado I1.9): a sobra depois do último fluxo é devolvida (e lida); o xz e o bz2 de vários fluxos também
    são abertos. Era: só o gzip de vários fluxos, e a sobra era descartada."""
    rest = h["orc"].rest
    out, dados = bytearray(), b
    while True:
        lim = rest + 1 - len(out)
        if lim <= 0:                        # max_length 0 seria «sem limite»: nunca
            raise OverflowError
        if tipo == "gzip":
            d = zlib.decompressobj(31)
            out += d.decompress(dados, lim)
            if len(out) > rest or d.unconsumed_tail:
                raise OverflowError
        elif tipo in ("xz", "bz2"):
            d = lzma.LZMADecompressor() if tipo == "xz" else bz2.BZ2Decompressor()
            out += d.decompress(dados, max_length=lim)
            if len(out) > rest or (not d.eof and not d.needs_input):
                raise OverflowError
        else:
            raise ValueError(tipo)
        if not d.eof:
            raise ValueError("%s truncado" % tipo)
        dados = d.unused_data
        if tipo == "xz" and dados[:1] == b"\x00" and dados.lstrip(b"\x00").startswith(_MAGIA["xz"]):
            dados = dados.lstrip(b"\x00")        # o enchimento entre fluxos do xz
        if not dados or not dados.startswith(_MAGIA[tipo]):
            break
    return bytes(out), bytes(dados)


def _pdf(b, onde, prof, ctx, cont, h):
    """PDF: bytes crus e fluxos Flate (rápido); dentro de pacote, também o texto do leitor, se houver.
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I1.1): o orçamento é por fluxo e sem as imagens (/Subtype /Image,
    contadas em pdf_imagens_nao_lidas), com o teto da soma dos outros fluxos por PDF (TETO_PDF); estourar REPROVA (pdf_fluxos_acima_do_teto),
    e o fluxo fora das imagens que não se lê (Flate com zlib.error, ou outro filtro) também (pdf_fluxo_ilegivel; medido antes: 0 nos 64 PDFs
    do site e nos 281 rastreados do núcleo). Fluxo sem filtro já está nos bytes crus. Nos modos site e arquivos, pypdf ausente é FALHA.
    Era: o teto de 64 MB cumulativo, com as imagens, só informava, e o fluxo com zlib.error era pulado sem contagem."""
    textos = [b.decode("latin-1")]
    resta = ctx.teto_pdf
    imagens = 0
    for m in RX_STREAM.finditer(b):
        ini = b.rfind(b"obj", 0, m.start())
        dic = b[ini if ini >= 0 else max(0, m.start() - 4096):m.start()]
        if RX_PDF_IMAGEM.search(dic):
            imagens += 1
            continue
        if not RX_PDF_FILTRO.search(dic):
            continue
        if not RX_PDF_FLATE.search(dic):
            cont.marca("pdf_fluxo_ilegivel", 1, h)
            continue
        try:
            d = zlib.decompressobj()
            out = d.decompress(m.group(1), resta + 1)
        except zlib.error:
            cont.marca("pdf_fluxo_ilegivel", 1, h)
            continue
        if len(out) > resta or d.unconsumed_tail:
            cont.marca("pdf_fluxos_acima_do_teto", 1, h)
            break
        resta -= len(out)
        textos.append(out.decode("latin-1"))
    cont.marca("pdf_imagens_nao_lidas", imagens, h)
    if h["escopo"] == "completo":
        try:
            from pypdf import PdfReader
        except ImportError:
            PdfReader = None
        if PdfReader is not None:
            try:
                r = PdfReader(io.BytesIO(b))
                textos.append(" ".join((pg.extract_text() or "") for pg in r.pages) + " " +
                              " ".join(str(v) for v in (r.metadata or {}).values()))
            except Exception:  # noqa: BLE001
                cont.marca("pdf_ilegivel", 1, h)
        elif ctx.exige_pypdf:
            raise FalhaLeitura("pypdf ausente: nos modos site e arquivos o texto do PDF tem de ser lido")
        else:
            cont.marca("pdf_lido_por_fluxos", 1, h)
    else:
        cont.marca("pdf_lido_por_fluxos", 1, h)
    for t in textos:
        _classes(t, ctx, cont, h)


def _parece_final(b):
    return b"\n_B64 = \"" in b and b"COMBINED_SHA256 = \"" in b and b"\nMANIFEST = [" in b


def examinar(b, onde, prof, ctx, cont, h, nome="", texto_pronto=None, topo=False, sha_pronto=None):
    """Um objeto qualquer: abre o pacote (com teto e profundidade) ou lê o texto; o FINAL e o manifesto têm regras próprias.
    AO LADO (27/11/2026, P0b; achado I1.4 e §1.7): o sha256 retirado é conferido aqui, no começo, para todo objeto e em qualquer
    profundidade (topo: o arquivo; senão, o objeto de dentro). texto_pronto: o texto de um bloco já decodificado pelo critério estrito."""
    cont.n_objetos += 1
    cont.prof_max = max(cont.prof_max, prof)
    _sha_retirado(b, ctx, cont, h, topo=topo, sha=sha_pronto)
    filho = dict(h, escopo="completo")
    if texto_pronto is not None:
        t, enc = texto_pronto
        if enc == "utf-16":
            cont.marca("utf16_decodificado", 1, h)
        if _parece_final(b):
            conferir_final(b, onde, prof, ctx, cont, h)
            return
        # AO LADO (27/11/2026, P0d; achado MENOR B6 da verificação do P0c): o JSON de raiz lista também passa pela estrutura (o
        # _files_do_retrato desce na lista). Era: t[:4096].lstrip()[:1] == "{"
        if h.get("estrutura") and t[:4096].lstrip()[:1] in ("{", "[") and len(b) < TETO:
            _estrutura_json(t, onde, ctx, cont, h)
        texto(t, onde, prof, ctx, cont, h)
        return
    tipo = _tipo(b)
    if tipo == "zip":
        _abrir_zip(b, onde, prof, ctx, cont, h)
        return
    if tipo in ("gzip", "xz", "bz2"):
        if prof + 1 > PROF_MAX:
            cont.marca("teto_estourado", 1, h)
            return
        try:
            out, sobra = _descomprimir(b, tipo, h)
        except OverflowError:
            cont.marca("teto_estourado", 1, h)
            return
        except Exception:  # noqa: BLE001
            cont.marca("compactado_ilegivel", 1, h)
            return
        h["orc"].rest -= len(out)
        nn = nome[:-3] if nome.lower().endswith(".gz") else nome
        examinar(out, onde + "!" + tipo, prof + 1, ctx, cont, filho, nome=nn)
        if sobra:
            examinar(sobra, onde + "!" + tipo + "!sobra", prof + 1, ctx, cont, filho)
        return
    if tipo == "tar":
        if prof + 1 > PROF_MAX:
            cont.marca("teto_estourado", 1, h)
            return
        try:
            with tarfile.open(fileobj=io.BytesIO(b), mode="r:") as tf:
                for m in tf.getmembers():
                    # AO LADO (27/11/2026, P0b; achado I1.9): o nome (e o destino do link) antes de isfile(); era só o do arquivo
                    if not _regras_de_nome(m.name, cont, h) and m.linkname and _eh_acomp_membro(m.linkname):
                        cont.marca("membro_acompanhamento", 1, h)
                    if not m.isfile():
                        continue
                    if m.size > h["orc"].rest:
                        cont.marca("teto_estourado", 1, h)
                        break
                    data = tf.extractfile(m).read(h["orc"].rest + 1)
                    if len(data) > h["orc"].rest:
                        cont.marca("teto_estourado", 1, h)
                        break
                    h["orc"].rest -= len(data)
                    examinar(data, _nome_membro(cont, onde, m.name), prof + 1, ctx, cont, filho, nome=m.name)
        except Exception:  # noqa: BLE001
            cont.marca("compactado_ilegivel", 1, h)
        return
    if tipo in ("7z", "rar"):
        if tipo == "7z":
            try:
                import py7zr  # noqa: F401
            except ImportError:
                py7zr = None
            if py7zr is not None and prof + 1 <= PROF_MAX:
                try:
                    with py7zr.SevenZipFile(io.BytesIO(b), mode="r") as a:
                        if a.archiveinfo().uncompressed > h["orc"].rest:
                            cont.marca("teto_estourado", 1, h)
                            return
                        for n, bio in (a.readall() or {}).items():
                            data = bio.read()
                            h["orc"].rest -= len(data)
                            _regras_de_nome(n, cont, h)
                            examinar(data, _nome_membro(cont, onde, n), prof + 1, ctx, cont, filho, nome=n)
                    return
                except Exception:  # noqa: BLE001
                    cont.marca("compactado_ilegivel", 1, h)
                    return
        cont.marca("compactado_nao_verificavel", 1, h)
        return
    if tipo == "pdf":
        _pdf(b, onde, prof, ctx, cont, h)
        return
    if tipo == "imagem":
        _classes(b.decode("latin-1"), ctx, cont, dict(h, escopo="r5"))
        return
    if _parece_final(b):
        m = re.match(r"^patents/([^/]+)/([^/]+)_FINAL\.bundle_base64\.bak\.py$", nome or "")
        conferir_final(b, onde, prof, ctx, cont, h, pid=m.group(1) if m else None, slug=m.group(2) if m else None,
                       rel=nome if prof == 0 else None)
        return
    t, enc = _decodificar(b)
    if enc == "utf-16":
        cont.marca("utf16_decodificado", 1, h)
    # AO LADO (27/11/2026, P0d; achado MENOR B6): também o JSON de raiz lista. Era: t[:4096].lstrip()[:1] == "{"
    if h.get("estrutura") and t[:4096].lstrip()[:1] in ("{", "[") and len(b) < TETO:
        _estrutura_json(t, onde, ctx, cont, h)
    texto(t, onde, prof, ctx, cont, h, xml=(nome or "").lower().endswith(".xml") or "<w:t" in t[:20000])


# ── o FINAL e o manifesto ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def conferir_final(b, onde, prof, ctx, cont, h, pid=None, slug=None, rel=None, conferir_sha=None):
    """Um *_FINAL.py (ou o pacote de julho): COMBINED, MANIFEST × zip, as classes de membro, o docket (D2) e o texto cru.
    rel: o caminho no núcleo (para a tolerância do docket por caminho). conferir_sha (27/11/2026, P0b): "topo" ou "objeto" quando o FINAL
    não veio pelo examinar (que já conferiu o sha256 retirado); o zip embutido também é conferido, como objeto."""
    sha = _sha(b)
    if conferir_sha:
        _sha_retirado(b, ctx, cont, h, topo=conferir_sha == "topo", sha=sha)
    mc, mm, mb = list(RX_COMB.finditer(b)), list(RX_MAN.finditer(b)), list(RX_B64F.finditer(b))
    info = {"sha256": sha, "combined": None, "manifest": None, "pid": pid, "slug": slug, "publicado": sha in ctx.publicados_sha}
    if len(mc) != 1 or len(mm) != 1 or len(mb) != 1:
        cont.marca("final_ilegivel", 1, h)
        t, _ = _decodificar(b)
        texto(t, onde, prof, ctx, cont, h)
        return info
    if pid is None:
        r = RX_RUNNER.search(b)
        pid = r.group(1).decode("utf-8", "replace") if r else None
    if slug is None:
        s = RX_SLUG.search(b)
        slug = s.group(1).decode("utf-8", "replace") if s else None
    hf = dict(h, tolerado=ctx.tolerado(sha, h.get("tolerado", False), rel))
    combined = mc[0].group(1).decode()
    try:
        manifest = json.loads(mm[0].group(1).decode("utf-8"))
        if not isinstance(manifest, list) or not all(isinstance(e, dict) and "path" in e and "sha256" in e for e in manifest):
            raise ValueError
    except Exception:  # noqa: BLE001
        cont.marca("final_ilegivel", 1, hf)
        manifest = None
    try:
        zb = base64.b64decode(mb[0].group(1), validate=True)
    except (binascii.Error, ValueError):
        cont.marca("final_ilegivel", 1, hf)
        zb = None
    if zb is not None:
        if _sha(zb) != combined:
            cont.marca("final_combined_errado", 1, hf)
        _sha_retirado(zb, ctx, cont, hf)
        shas = _abrir_zip(zb, onde + "!_B64", prof, ctx, cont, hf, final={"pid": pid, "slug": slug or "", "rotulo": onde})
        if shas is not None and manifest is not None:
            dup = shas.pop("\0duplicados", 0)
            mani = Counter(e["path"] for e in manifest)
            dup += sum(v - 1 for v in mani.values())
            dm = {e["path"]: e["sha256"] for e in manifest}
            dif = dup + sum(1 for p in set(dm) | set(shas) if dm.get(p) != shas.get(p))
            cont.marca("final_manifest_difere_do_zip", dif, hf)
    if manifest:
        cont.marca("final_manifest_entrada_acompanhamento", sum(1 for e in manifest if _eh_acomp_membro(str(e["path"]))), hf)
    t, _ = _decodificar(b)
    ms = RX_B64F_S.search(t)
    texto(t, onde, prof, ctx, cont, hf, ignorar=[ms.span(1)] if ms else ())
    cont.marca("final_aberto", 1, hf)
    info.update(combined=combined, manifest=manifest, pid=pid, slug=slug)
    return info


def _entradas_acomp(files):
    return sum(1 for e in files if isinstance(e, dict) and _eh_acomp_membro(str(e.get("path", ""))))


def conferir_manifesto(obj, onde, ctx, cont, h, par):
    """Um *_FINAL.manifest.json: nenhuma entrada do acompanhamento; o par com o FINAL (D3)."""
    files = obj.get("files") if isinstance(obj, dict) else None
    if not isinstance(files, list):
        cont.marca("manifesto_ilegivel", 1, h)
        return False
    cont.marca("manifesto_entrada_acompanhamento", _entradas_acomp(files), h)
    if par is None or obj.get("final_sha256") != par["sha256"] or obj.get("combined_sha256") != par["combined"]:
        cont.marca("manifesto_sem_par", 1, h)
        return False
    cont.marca("manifesto_par_ok", 1, h)
    if par.get("manifest") is not None:
        a = sorted((str(e.get("path")), str(e.get("sha256"))) for e in files if isinstance(e, dict))
        b = sorted((str(e.get("path")), str(e.get("sha256"))) for e in par["manifest"])
        if a != b or len(files) != len(par["manifest"]):
            cont.marca("manifesto_files_difere", 1, h)
    return True


def _eh_manifesto(o):
    return isinstance(o, dict) and {"final_sha256", "combined_sha256", "files"} <= set(o)


def _decodificar_caminho(p):
    """O path= de uma chave do _mapa.json, decodificado (até três vezes, para o %252F)."""
    for _ in range(3):
        q = urllib.parse.unquote(p)
        if q == p:
            break
        p = q
    return p


def _normalizar_rel(p):
    """(27/11/2026, claude-site-custodia, C18 v415, P0c; achado MENOR da verificação do P0b) O caminho RELATIVO À PATENTE que o retrato
    expõe, normalizado ANTES das regras: a barra invertida vira /, sai a / do começo e vale o posixpath.normpath (sem ./, sem //, com os ..
    de dentro resolvidos). Devolve (normalizado, sobe): sobe = algum .. passa da raiz da patente, e o normalizado é então o que resta
    depois dos .. do começo (as regras valem nele). O vazio ("", ".", "/", "./") fica "" (não é arquivo)."""
    q = p.replace("\\", "/").lstrip("/")
    n = posixpath.normpath(q) if q else ""
    if n == ".":
        n = ""
    sobe = False
    while n == ".." or n.startswith("../"):
        sobe = True
        n = n[3:]
    return n, sobe


def _rotulo_do_retrato(p, ctx, cont):
    """O nome que vai ao relatório para uma entrada do retrato (ou de um dict com a lista files): a do acompanhamento, a que traz o
    convite ou o código dele e a que sobe acima da raiz, só contadas (anônimas); as outras, pelo caminho normalizado."""
    pn, sobe = _normalizar_rel(p)
    if RX_ACOMP_REL.match(pn) or _eh_acomp(pn) or _eh_acomp(p) or _eh_acomp_membro(pn):
        return cont.anonimo("entrada do acompanhamento")
    url, cod = _tem_convite_no_nome(p, ctx)
    if sobe or url or cod:
        return cont.anonimo("entrada protegida do retrato")
    return pn


def _regras_do_retrato(p, pid, ctx, cont, h, sha_export=None):
    """Achados I1.3 e CRITICO.14: um caminho RELATIVO À PATENTE que o retrato do site expõe (files[].path de um code.json, ou o path= de uma
    chave do _mapa.json, já decodificado): o acompanhamento (^(andamentos|notes|notas)[/\\]), o docket (basename docket.yaml: fora do
    tolerado, salvo o sha256 do export tolerado), as sobras e os retirados (o caminho, e com patents/<id>/ e patents/<pasta>/ na frente).
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado MENOR da verificação do P0b): o caminho é NORMALIZADO antes das regras
    (_normalizar_rel: ./, / do começo, // e os .. de dentro). No retrato (o padrão), o caminho vazio, ou que sobe acima da raiz da
    patente, dá retrato_ilegivel, e as regras valem no que resta; num dict que não é o retrato (h["retrato_estrito"] False), só as
    regras. A assinatura não muda. Era: as regras no caminho como veio (./andamentos/x, /andamentos/x e dispositivo/../andamentos/x não
    davam nada)."""
    pn, sobe = _normalizar_rel(p)
    if h.get("retrato_estrito", True) and (sobe or not pn):
        cont.marca("retrato_ilegivel", 1, h)
    if RX_ACOMP_REL.match(pn) or _eh_acomp(pn) or _eh_acomp(p):
        cont.marca("arquivo_acompanhamento", 1, h)
    if _docket(pn) and not (sha_export and ctx.tolerado(sha_export)):
        cont.marca("docket_fora_do_tolerado", 1, h)
    if any(SOBRAS.match(x) for x in pn.split("/")[:-1]):
        cont.marca("pasta_sobras", 1, h)
    if not pn:
        return
    cands = [pn]
    if pid:
        cands.append("patents/%s/%s" % (pid, pn))
        pasta = ctx.pasta_da_patente(pid)
        if pasta:
            cands.append("patents/%s/%s" % (pasta, pn))
    ids = set()
    for c in cands:
        ids |= _retirado_por_caminho(c, ctx)
    if ids:
        cont.marca("retirado_caminho_arquivo", 1, h)
        for i in ids:
            cont.retirados_por_item[i]["retirado_caminho_arquivo"] += 1


def _conferir_mapa(b, onde, ctx, cont, h, raiz=None):
    """Achado I1.3 (modo site): o api/_mapa.json; cada chave /api/patents/<id>/code/file?path=<p>, com o p decodificado, passa pelas
    regras do retrato (o export mapeado é lido pelo sha256 só para a tolerância do docket).
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado MENOR da verificação do P0b): a query da chave é lida com
    urllib.parse.parse_qs, e as regras valem em TODO valor de path, em qualquer posição (?raw=1&path=…, ?path=…&v=2, o path repetido), de
    toda rota da patente com query; o caminho é normalizado nas regras (_normalizar_rel). Era: RX_MAPA_CODIGO, que exigia o path= em
    primeiro lugar e tomava o resto inteiro da query como caminho."""
    try:
        m = json.loads(_decodificar(b)[0])
        if not isinstance(m, dict):
            raise _Invalida("mapa")
    except Exception:  # noqa: BLE001
        cont.marca("retrato_ilegivel", 1, h)
        return
    for k, v in m.items():
        mm = RX_MAPA_ROTA.match(str(k))
        if not mm:
            continue
        pid = _decodificar_caminho(mm.group(1))
        for bruto in urllib.parse.parse_qs(mm.group(3), keep_blank_values=True).get("path", []):
            p = _decodificar_caminho(bruto)
            pn, _sobe = _normalizar_rel(p)
            sha_exp = None
            if _docket(pn) and raiz is not None and isinstance(v, str) and ".." not in v.replace("\\", "/").split("/"):
                try:
                    sha_exp = _sha((Path(raiz) / v).read_bytes())
                except OSError:
                    sha_exp = None
            rot = _rotulo_do_retrato(p, ctx, cont)
            rot = rot if rot.startswith("(") else "%s?path=%s" % (pid, rot)
            _regras_do_retrato(p, pid, ctx, cont, dict(h, membro=onde + "#" + rot), sha_export=sha_exp)


def _parece_manifesto(x):
    """Um dict com a forma de manifesto de FINAL: as entradas do files[] dele são membros do FINAL, com regras próprias (conferir_manifesto,
    manifesto_entrada_acompanhamento e o docket tolerado do D2), não entradas do retrato.
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; achado MENOR B7 da verificação do P0c): só o manifesto COMPLETO (_eh_manifesto:
    final_sha256, combined_sha256 e files); o dict com só um dos dois sha256 (um code.json com final_sha256 no topo, por exemplo) não é mais
    pulado pelas regras do retrato. Era: isinstance(x, dict) and ("final_sha256" in x or "combined_sha256" in x)"""
    return _eh_manifesto(x)


def _eh_retrato_de_codigo(o, nome):
    """O code.json do retrato do site (api/patents/<id>/code.json): pelo nome do arquivo, ou pela forma de antes (as chaves manifest e
    final)."""
    return isinstance(o, dict) and (Path(nome or "").name.lower() == "code.json" or ("manifest" in o and "final" in o))


def _files_do_retrato(o, onde, ctx, cont, h):
    """(27/11/2026, claude-site-custodia, C18 v415, P0c; achado MENOR da verificação do P0b) As regras do retrato no files[] de TODO dict que
    tem a chave files, sem exigir manifest e final, em qualquer profundidade do JSON (percurso por pilha, sem recursão), salvo o manifesto
    (_parece_manifesto). No code.json do retrato (_eh_retrato_de_codigo, no topo) a regra é ESTRITA: files que não é lista, entrada sem
    path (str não vazia) e caminho vazio ou que sobe acima da raiz dão retrato_ilegivel. Nos outros dicts (o conteúdo que o site exporta,
    que não é o retrato), as regras valem no caminho de cada entrada (a própria string, o path ou, sem ele, o name), sem retrato_ilegivel:
    medido no site real em 27/11/2026, 7 exports têm files que não é lista e 1 tem entradas só com name. O patent_id vem do próprio dict,
    ou do dict de cima, ou da pasta do arquivo. Era: só no dict de topo com as chaves manifest e final.
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; achados MENORES B7 e B6 da verificação do P0c): o manifesto pulado é só o
    completo (_parece_manifesto = _eh_manifesto), e o code.json de topo que _eh_retrato_de_codigo reconhece NUNCA é pulado, mesmo com as
    chaves do manifesto (as regras do retrato, estritas, valem nele; as do manifesto também, pelo _estrutura_json). A raiz pode ser uma
    lista (o _estrutura_json passa a aceitá-la); os dicts dela não são o code.json de topo."""
    pid0 = o.get("patent_id") if isinstance(o, dict) and isinstance(o.get("patent_id"), str) else h.get("pat")
    pilha = [(o, pid0, True)]
    while pilha:
        x, pid, topo = pilha.pop()
        if isinstance(x, list):
            pilha.extend((y, pid, False) for y in reversed(x) if isinstance(y, (dict, list)))
            continue
        # AO LADO (27/11/2026, P0d; B7): o code.json de topo nunca é pulado. Era: if not isinstance(x, dict) or _parece_manifesto(x):
        if not isinstance(x, dict) or (_parece_manifesto(x) and not (topo and _eh_retrato_de_codigo(x, onde))):
            continue
        pid_x = x["patent_id"] if isinstance(x.get("patent_id"), str) else pid
        pilha.extend((v, pid_x, False) for k, v in reversed(list(x.items())) if k != "files" and isinstance(v, (dict, list)))
        if "files" not in x:
            continue
        estrito = topo and _eh_retrato_de_codigo(x, onde)
        fs = x["files"]
        if not isinstance(fs, list):
            if estrito:
                cont.marca("retrato_ilegivel", 1, h)
            if isinstance(fs, dict):
                pilha.append((fs, pid_x, False))
            continue
        for e in fs:
            if isinstance(e, dict):
                p = e.get("path") if isinstance(e.get("path"), str) and e.get("path") else None
                if p is None and not estrito and isinstance(e.get("name"), str) and e.get("name"):
                    p = e["name"]
            elif isinstance(e, str) and e:
                p = e
                if estrito:
                    cont.marca("retrato_ilegivel", 1, h)
            else:
                p = None
            if p is None:
                if estrito:
                    cont.marca("retrato_ilegivel", 1, h)
                if isinstance(e, (dict, list)):
                    pilha.append((e, pid_x, False))
                continue
            rot = _rotulo_do_retrato(p, ctx, cont)
            _regras_do_retrato(p, pid_x, ctx, cont, dict(h, membro=onde + "#files:" + rot, retrato_estrito=estrito))
            if isinstance(e, dict):
                pilha.append((e, pid_x, False))


def _estrutura_json(t, onde, ctx, cont, h):
    """No site e numa pasta: o manifesto de FINAL achado pelo conteúdo, e a chave manifest dos code.json, com o par no núcleo.
    AO LADO (27/11/2026, P0b; achados I1.8, I1.3 e CRITICO.14): o aviso do retrato só vale com exatamente as chaves {patent_id, aviso};
    qualquer outra forma (manifesto sem combined_sha256, lista) é manifesto_ilegivel; e cada files[].path do code.json passa pelas regras
    do retrato. Era: qualquer valor verdadeiro sem as três chaves contava como aviso.
    AO LADO (27/11/2026, P0c; achado MENOR da verificação do P0b): as regras do files[] saíram daqui para _files_do_retrato, que as aplica
    a todo dict com a chave files (não só ao de topo com manifest e final); o code.json do retrato é reconhecido pelo onde (no modo site,
    o caminho do arquivo). A assinatura não muda."""
    try:
        o = json.loads(t)
    except Exception:  # noqa: BLE001
        return
    if _eh_manifesto(o):
        conferir_manifesto(o, onde, ctx, cont, h, ctx.par_no_nucleo(o.get("patent_id"), o.get("slug")))
    elif isinstance(o, dict) and "manifest" in o and "final" in o:
        m = o.get("manifest")
        if _eh_manifesto(m):
            conferir_manifesto(m, onde + "#manifest", ctx, cont, h, ctx.par_no_nucleo(m.get("patent_id"), m.get("slug")))
        elif m is None:
            pass
        elif isinstance(m, dict) and set(m) == {"patent_id", "aviso"} and isinstance(m.get("aviso"), str) and m["aviso"].strip():
            cont.marca("manifesto_aviso", 1, h)
        else:
            cont.marca("manifesto_ilegivel", 1, h)
            if isinstance(m, dict) and isinstance(m.get("files"), list):
                cont.marca("manifesto_entrada_acompanhamento", _entradas_acomp(m["files"]), h)
            elif isinstance(m, list):
                cont.marca("manifesto_entrada_acompanhamento", _entradas_acomp(m), h)
        f = o.get("final")
        if isinstance(f, dict) and f.get("bytes") is not None:
            par = ctx.par_no_nucleo(o.get("patent_id"), str(f.get("path") or "").replace("_FINAL.py", ""))
            if par is None or par["bytes"] != f.get("bytes"):
                cont.marca("site_final_difere_do_nucleo", 1, h)
    # AO LADO (27/11/2026, P0c): as regras do files[] em todo dict com a chave files (era só aqui dentro, com manifest e final). Era:
    #   fs = o.get("files"); não lista ou entrada sem path: retrato_ilegivel; cada path: _regras_do_retrato(p, o.get("patent_id"), ...)
    _files_do_retrato(o, onde, ctx, cont, h)


# ── o um.acom ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
TABELA_FIXA = {
    "tgl/TGL_CORE_MEMORY.md": "memory/TGL_CORE_MEMORY.md",
    "tgl/forma_canonica.md": "vault/originals_copy/um_unificado_v33/um_grande_atrator_forma_canonica.md",
    "tgl/um_grande_atrator_manifest.md": "vault/originals_copy/um_unificado_v33/um_grande_atrator_manifest.md",
    "tgl/CUSTODY_MANIFEST.json": "vault/originals_copy/um_unificado_v33/CUSTODY_MANIFEST.json",
    "tgl/fronteira/fronteira_render3d.json": "fronteira_tgl/render3d.json",
    "tgl/fronteira/fronteira_selo.json": ("fronteira_tgl/results/", "fronteira_", ".json"),
}
GERADOS = {"tgl/MANIFESTO.json", "tgl/LEIA-ME.md"}


def papel_na_tabela(nome):
    """(papel, fonte) do membro na tabela da §2.1 do desenho; (None, None) se estiver fora."""
    if nome in TABELA_FIXA:
        return "fixo", TABELA_FIXA[nome]
    if nome in GERADOS:
        return "gerado", None
    br, _, resto = nome.partition("/")
    if not br or br == "tgl" or not resto or "/" in resto or "_" not in br:
        return None, None
    slug = br.split("_", 1)[1].lower()
    if resto == slug + "_FINAL.py":
        return "final", "patents/%s/%s" % (br, resto)
    if resto == slug + "_FINAL.manifest.json":
        return "manifesto", "patents/%s/%s" % (br, resto)
    if resto == "selo_rodagem.json":
        return "fixo", ("patents/%s/results/" % br, "", ".json")
    if resto == "evidence_verified.json":
        return "fixo", "patents/%s/evidence_verified.json" % br
    if resto == "vinculo_patentario.json":
        return "gerado", None
    return None, None


def _mais_novo(idx, pasta, prefixo, sufixo):
    cs = [c for c in idx if c.startswith(pasta) and "/" not in c[len(pasta):] and c[len(pasta):].startswith(prefixo) and c.endswith(sufixo)]
    return max(cs, key=lambda c: (c.lower(), c)) if cs else None


def _c4(nome, fonte, b, idx, ctx, cont, h, papel):
    if isinstance(fonte, tuple):
        fonte = _mais_novo(idx, *fonte)
    e = idx.get(fonte) if fonte else None
    if e is None:
        cont.marca("c4_fonte_fora_do_indice", 1, h)
        cont.c4.append({"membro": nome, "classe": "c4_fonte_fora_do_indice"})
        return
    if e.get("sha256") != _sha(b):
        cont.marca("c4_diferente_do_nucleo", 1, h)
        cont.c4.append({"membro": nome, "classe": "c4_diferente_do_nucleo"})
    if papel == "final" and ctx.publicados.get(fonte) != _sha(b):
        cont.marca("c4_final_nao_publicado", 1, h)
        cont.c4.append({"membro": nome, "classe": "c4_final_nao_publicado"})


def conferir_um_acom(files, integridade_ok, idx, ctx, cont, prefixo=""):
    """Os membros do um.acom: só os da tabela; os não gerados iguais ao índice do núcleo (C4); FINAL publicado; manifesto só com o par.
    AO LADO (27/11/2026, P0b; achados I1.10 e I6.6): o membro na pasta do acompanhamento também no leiaute do um.acom (<pasta BR>/notes/…,
    <pasta BR>/andamentos/…) é contado (membro_acompanhamento) e anônimo; o sha256 retirado é conferido em todo membro; a exceção da lista
    privada vale pela fonte do membro no núcleo."""
    if not integridade_ok:
        cont.marca("acom_integridade", 1, _h(pat="tgl", membro=prefixo + "(contêiner)"))
    finals, manifestos = {}, []
    for nome in sorted(files):
        b = files[nome]
        pat = "tgl" if nome.startswith("tgl/") or "/" not in nome else nome.split("/", 1)[0]
        acomp = _eh_acomp_membro(nome)
        rot = prefixo + (cont.anonimo("membro do acompanhamento") if acomp else nome)
        h = _h(pat=pat, membro=rot)
        if acomp:
            cont.marca("membro_acompanhamento", 1, h)
        papel, fonte = papel_na_tabela(nome)
        if isinstance(fonte, str):
            h["excecao"] = ctx.excecao_para(fonte, _sha(b), repo=ctx.nucleo.name)
        if papel is None:
            cont.marca("acom_membro_fora_da_tabela", 1, h)
            cont.fora_da_tabela.append(rot)
        elif papel in ("fixo", "final", "manifesto"):
            _c4(rot, fonte, b, idx, ctx, cont, h, papel)
        if papel == "final":
            finals[pat] = conferir_final(b, rot, 0, ctx, cont, h, pid=pat, slug=nome.split("/", 1)[1][:-len("_FINAL.py")], rel=fonte,
                                         conferir_sha="objeto")
        elif papel == "manifesto":
            manifestos.append((nome, rot, pat, b, h))
        else:
            examinar(b, rot, 0, ctx, cont, h, nome=nome)
    for nome, rot, pat, b, h in manifestos:
        _sha_retirado(b, ctx, cont, h)
        try:
            obj = json.loads(b.decode("utf-8"))
        except Exception:  # noqa: BLE001
            obj = None
        conferir_manifesto(obj, rot, ctx, cont, h, finals.get(pat))
        t, _ = _decodificar(b)
        texto(t, rot, 0, ctx, cont, h)


def abrir_um_acom(b):
    """Abre pelo backend (backend/app/um_acom.open_container) com a chave pública da casa."""
    UM = _backend()
    try:
        r = UM.open_container(b, UM.ONCOLOGIA_KEY)
    except Exception as ex:  # noqa: BLE001
        raise FalhaLeitura("o um.acom não abriu (%s)" % type(ex).__name__)
    return r["_files"], bool(r.get("ok") and r.get("all_files_verified") and r.get("meta_chain_ok"))


# ── os modos ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def _pat_de(rel):
    m = re.search(r"(?:^|/)patents/([^/]+)/", rel)
    return m.group(1) if m else None


def _tem_convite_no_nome(rel, ctx):
    rl = rel.lower()
    url = "testflight" in rl and any(rx.search(rel) for rx in ctx.convite_rx)
    cod = any(c in rl for c in ctx.codigos_lower) and any(rx.search(rel) for rx in ctx.codigos_rx)
    return url, cod


def _rotulo_seguro(rel, ctx, cont, o_que):
    """O nome que vai ao relatório: o do acompanhamento, ou o que traz o convite ou o código dele, só contado (anônimo)."""
    url, cod = _tem_convite_no_nome(rel, ctx)
    if url or cod or _eh_acomp(rel) or _eh_acomp_membro(rel):
        return cont.anonimo(o_que)
    return rel


def caminho(rel, ctx, cont, h):
    """As regras de caminho de um arquivo da árvore. AO LADO (27/11/2026, P0b; §1.3): o retirado por prefixo ou caminho vem de todos os
    itens, sem caixa, com o id do item; o convite ou o código dele no próprio nome também conta."""
    if _eh_acomp(rel):
        cont.marca("arquivo_acompanhamento", 1, h)
    ids = _retirado_por_caminho(rel, ctx)
    if ids:
        cont.marca("retirado_caminho_arquivo", 1, h)
        for i in ids:
            cont.retirados_por_item[i]["retirado_caminho_arquivo"] += 1
    if _docket(rel):
        cont.marca("docket_fora_do_tolerado", 1, h)
    if any(SOBRAS.match(x) for x in rel.split("/")[:-1]):
        cont.marca("pasta_sobras", 1, h)
    url, cod = _tem_convite_no_nome(rel, ctx)
    if url:
        cont.marca("convite_url", 1, h)
    if cod and not url:
        cont.marca("convite_codigo", 1, h)


def _arquivos(D, erros=None):
    """Os arquivos da árvore (sem .git). AO LADO (27/11/2026, P0b; achado I1.5): os.walk com onerror — a pasta que não se lista vai a
    erros (falha, exit 3), e o link de pasta, que o os.walk não segue, também; era os.walk sem onerror (a pasta era pulada em silêncio)."""
    raiz = "\\\\?\\" + str(Path(D).resolve())
    lista = erros if erros is not None else []
    for dp, dns, fns in os.walk(raiz, onerror=lista.append):
        links = [x for x in dns if os.path.islink(os.path.join(dp, x))]
        for x in links:
            lista.append(OSError("link de pasta não seguido: %s" % os.path.relpath(os.path.join(dp, x), raiz).replace(os.sep, "/")))
        dns[:] = sorted(x for x in dns if x != ".git" and x not in links)
        for f in sorted(fns):
            p = os.path.join(dp, f)
            yield p, os.path.relpath(p, raiz).replace(os.sep, "/")


def _falha_de_listagem(ex, raiz, ctx, cont):
    alvo = getattr(ex, "filename", None)
    try:
        rel = os.path.relpath(str(alvo), raiz).replace(os.sep, "/") if alvo else "(pasta)"
    except ValueError:
        rel = "(pasta)"
    cont.falhas.append({"onde": _rotulo_seguro(rel, ctx, cont, "pasta do acompanhamento"), "erro": type(ex).__name__})


def _um_arquivo(p, rel, ctx, cont, estrutura, escopo):
    """Um arquivo da árvore: as regras de caminho, a exceção da lista privada (repo, caminho e sha256), o sha256 retirado (pelo examinar,
    como topo), o um.acom (pelo MAGIC do backend; tem de abrir e ter membros), o api/_mapa.json do site e o resto pelo examinar."""
    rot = _rotulo_seguro(rel, ctx, cont, "arquivo do acompanhamento")
    h = _h(pat=_pat_de(rel), membro=rot, escopo=escopo, estrutura=estrutura, teto=ctx.teto, fonte=p)
    caminho(rel, ctx, cont, h)
    try:
        with open(p, "rb") as f:
            b = f.read()
    except OSError as ex:
        cont.falhas.append({"onde": rot, "erro": type(ex).__name__})
        return
    sha = _sha(b)
    cont.arvore.append((rel, sha))
    e = ctx.excecao_para(rel, sha)
    if e is not None:
        h["excecao"] = e
    elif (ctx.repo, rel) in ctx.excecoes:
        cont.excecoes_sha_diferente.add((ctx.repo, rel))
    if estrutura and rel == "api/_mapa.json":
        _conferir_mapa(b, rot, ctx, cont, h, raiz=str(Path(p).parents[1]))
    if b[:len(ctx.prefixo_acom)] == ctx.prefixo_acom:
        if b[:len(ctx.magic)] != ctx.magic:
            cont.falhas.append({"onde": rot, "erro": "contêiner de outra versão do MAGIC (não abre)"})
            return
        _sha_retirado(b, ctx, cont, h, topo=True, sha=sha)
        try:
            fs, ok = abrir_um_acom(b)
            if not fs:
                raise FalhaLeitura("o um.acom abriu sem membros")
            if ctx.idx_nucleo is None:
                ctx.idx_nucleo = carregar_indice(ctx.nucleo)
        except FalhaLeitura as ex:
            cont.falhas.append({"onde": rot, "erro": str(ex)})
            return
        conferir_um_acom(fs, ok, ctx.idx_nucleo, ctx, cont, prefixo=rot + "!")
        return
    if ctx.modo == "site" and rel == "um.acom":
        cont.falhas.append({"onde": rot, "erro": "o um.acom do site não é um contêiner"})
        return
    examinar(b, rot, 0, ctx, cont, h, nome=rel, topo=True, sha_pronto=sha)


_CTX_TRABALHADOR = None
_CEGO_TRABALHADOR = None


def _iniciar_trabalhador(args):
    """AO LADO (27/11/2026, P0b; achado I1.12 a): o Cego no inicializador do trabalhador é guardado e repassado ao processo principal
    (exit 2); antes virava BrokenProcessPool e contava como falha (exit 3)."""
    global _CTX_TRABALHADOR, _CEGO_TRABALHADOR
    try:
        _CTX_TRABALHADOR = Ctx(*args[:4], precisa_t2=False, pre=args[4] if len(args) > 4 else None)
    except Cego as ex:
        _CEGO_TRABALHADOR = str(ex) or "cego"


def _lote(i, lote, estrutura, escopo):
    cont = Cont("L%d." % i)
    if _CEGO_TRABALHADOR is not None:
        cont.cego = _CEGO_TRABALHADOR
        return cont
    for p, rel in lote:
        _um_arquivo(p, rel, _CTX_TRABALHADOR, cont, estrutura, escopo)
    return cont


def modo_arvore(D, ctx, cont, estrutura=False, escopo="r5", args_ctx=None):
    """A árvore inteira (sem .git). Abrir arquivo no Windows custa ~4 ms (medido): os lotes rodam em TRABALHADORES processos, cada
    um com as mesmas listas; as contagens são somadas na ordem dos lotes. Falha de um lote = falha de leitura (exit 3); trabalhador cego
    = cego (exit 2); pasta que não se lista = falha (exit 3)."""
    erros = []
    raiz = "\\\\?\\" + str(Path(D).resolve())
    todos = list(_arquivos(D, erros))
    for ex in erros:
        _falha_de_listagem(ex, raiz, ctx, cont)
    if args_ctx is None or TRABALHADORES <= 1 or len(todos) < MIN_ARQUIVOS_PARALELO:
        for p, rel in todos:
            _um_arquivo(p, rel, ctx, cont, estrutura, escopo)
        return len(todos)
    from concurrent.futures import ProcessPoolExecutor
    lotes = [todos[i:i + 250] for i in range(0, len(todos), 250)]
    feitos = 0
    args = tuple(args_ctx[:4]) + (ctx.pre_para_trabalhador(),)
    with ProcessPoolExecutor(max_workers=TRABALHADORES, initializer=_iniciar_trabalhador, initargs=(args,)) as ex:
        futuros = [ex.submit(_lote, i, lt, estrutura, escopo) for i, lt in enumerate(lotes)]
        for i, fu in enumerate(futuros):
            try:
                cont.somar(fu.result())
            except Exception as e:  # noqa: BLE001
                cont.falhas.append({"onde": "(lote %d de %d)" % (i, len(lotes)), "erro": type(e).__name__})
            feitos += len(lotes[i])
            if i % 40 == 0:
                print("  … %d de %d arquivos" % (feitos, len(todos)), file=sys.stderr, flush=True)
    return len(todos)


def modo_preparo(D, ctx, cont):
    """Os FINAL, os manifestos e os pacotes de julho soltos de patents/<pasta>/ do preparo do núcleo. AO LADO (27/11/2026, P0b): o sha256
    retirado de cada arquivo, a exceção da lista privada e o sha256 do INDICE_PUBLICO.json lido (alvo_sha256)."""
    D = Path(D)
    idx, sha_idx = carregar_indice_com_sha(D)
    cont.alvo_sha256 = sha_idx
    pd = D / "patents"
    if not pd.is_dir():
        raise FalhaLeitura("preparo sem patents/: %s" % D)
    n = 0
    for d in sorted(x for x in pd.iterdir() if x.is_dir()):
        finals, manis = {}, []
        for f in sorted(x for x in d.iterdir() if x.is_file()):
            nm, rel = f.name, "patents/%s/%s" % (d.name, f.name)
            if not (nm.endswith("_FINAL.py") or nm.endswith("_FINAL.bundle_base64.bak.py") or nm.endswith("_FINAL.manifest.json")):
                continue
            n += 1
            try:
                b = f.read_bytes()
            except OSError as ex:
                cont.falhas.append({"onde": rel, "erro": type(ex).__name__})
                continue
            h = _h(pat=d.name, membro=rel)
            sha = _sha(b)
            h["excecao"] = ctx.excecao_para(rel, sha)
            e = idx.get(rel)
            if e is None:
                cont.marca("c4_fonte_fora_do_indice", 1, h)
                cont.c4.append({"membro": rel, "classe": "c4_fonte_fora_do_indice"})
            elif e.get("sha256") != sha:
                cont.marca("c4_diferente_do_nucleo", 1, h)
                cont.c4.append({"membro": rel, "classe": "c4_diferente_do_nucleo"})
            if nm.endswith("_FINAL.manifest.json"):
                _sha_retirado(b, ctx, cont, h, topo=True, sha=sha)
                manis.append((nm, rel, b, h))
                continue
            if nm.endswith("_FINAL.py") and ctx.publicados.get(rel) != sha:
                cont.marca("c4_final_nao_publicado", 1, h)
                cont.c4.append({"membro": rel, "classe": "c4_final_nao_publicado"})
            slug = nm.split("_FINAL", 1)[0]
            info = conferir_final(b, rel, 0, ctx, cont, h, pid=d.name, slug=slug, rel=rel, conferir_sha="topo")
            if nm.endswith("_FINAL.py"):
                finals[slug] = info
        for nm, rel, b, h in manis:
            try:
                obj = json.loads(b.decode("utf-8"))
            except Exception:  # noqa: BLE001
                obj = None
            conferir_manifesto(obj, rel, ctx, cont, h, finals.get(nm[:-len("_FINAL.manifest.json")]))
            t, _ = _decodificar(b)
            texto(t, rel, 0, ctx, cont, h)
    for rel in sorted(ctx.publicados):
        if not (D / rel).is_file():
            cont.marca("final_publicado_ausente", 1, _h(pat=_pat_de(rel), membro=rel))
    return n


def modo_um_acom(arq, ctx, cont):
    """O contêiner. AO LADO (27/11/2026, P0b; achados I1.7 e I1.14 d, §1.4): o MAGIC do backend; o contêiner sem membros é FALHA de
    leitura; o sha256 do arquivo lido vai ao relatório (alvo_sha256) e é conferido contra os retirados."""
    try:
        b = Path(arq).read_bytes()
    except OSError as ex:
        raise FalhaLeitura("um.acom ilegível (%s)" % type(ex).__name__)
    cont.alvo_sha256 = _sha(b)
    if b[:len(ctx.magic)] != ctx.magic:
        raise FalhaLeitura("não é um contêiner um.acom (o MAGIC do backend não confere)")
    _sha_retirado(b, ctx, cont, _h(pat="tgl", membro="(contêiner)"), topo=True, sha=cont.alvo_sha256)
    fs, ok = abrir_um_acom(b)
    if not fs:
        raise FalhaLeitura("o um.acom abriu sem membros")
    idx = carregar_indice(ctx.nucleo)
    conferir_um_acom(fs, ok, idx, ctx, cont)
    return len(fs)


# ── a carga do um.py (decisão 4) ──────────────────────────────────────────────────────────────────────────────────────────────────
def _indice_da_carga(t, sha, n_bytes):
    """O índice que a própria cópia declara para a carga (<prefixo>_INDEX ao lado de <prefixo>_META com o xz_sha256): lista de
    (caminho, deslocamento, tamanho, sha256, classe), contígua, cobrindo os bytes da carga. None se não houver ou não fechar."""
    for m in RX_META_DECL.finditer(t):
        if m.group(2) != sha:
            continue
        ini = re.search(r"(?m)^%s_INDEX\s*=\s*\[[ \t]*\r?\n" % re.escape(m.group(1)), t)
        if not ini:
            return None
        fim = re.compile(r"(?m)^\][ \t]*\r?$").search(t, ini.end())
        if not fim:
            return None
        try:
            idx = ast.literal_eval("[" + t[ini.end():fim.start()] + "]")
        except Exception:  # noqa: BLE001
            return None
        pos = 0
        for e in idx:
            if not (isinstance(e, tuple) and len(e) >= 4 and isinstance(e[0], str) and isinstance(e[1], int) and isinstance(e[2], int)
                    and e[1] == pos and e[2] >= 0):
                return None
            pos += e[2]
        return idx if pos == n_bytes else None
    return None


def _examinar_carga(raw, t, sha, onde, ctx, cont, h):
    """A carga aceita, aberta uma vez com o teto próprio (h traz o Orcamento(TETO_CARGA)): o xz descomprimido e, se a cópia declara o
    índice da carga, cada arquivo dela por si (nome: acompanhamento e docket; sha256 contra o índice; todas as classes)."""
    cont.n_objetos += 1
    try:
        out, sobra = _descomprimir(raw, "xz", h)
    except OverflowError:
        cont.marca("teto_estourado", 1, h)
        return 0, False
    except Exception:  # noqa: BLE001
        cont.marca("compactado_ilegivel", 1, h)
        return 0, False
    h["orc"].rest -= len(out)
    filho = dict(h, escopo="completo")
    idx = _indice_da_carga(t, sha, len(out))
    if idx is None:
        examinar(out, onde + "!xz", 1, ctx, cont, filho)
        n = 1
    else:
        _sha_retirado(out, ctx, cont, h)
        for e in idx:
            nome, off, ln = e[0], e[1], e[2]
            dado = out[off:off + ln]
            _regras_de_nome(nome, cont, h)
            sd = _sha(dado)
            if isinstance(e[3], str) and e[3].lower() != sd:
                cont.marca("carga_membro_difere_do_indice", 1, h)
            examinar(dado, _nome_membro(cont, onde + "!xz", nome), 2, ctx, cont, filho, nome=nome, sha_pronto=sd)
        n = len(idx)
    if sobra:
        examinar(sobra, onde + "!xz!sobra", 1, ctx, cont, filho)
    return n, idx is not None


def _excecao_da_carga(ps):
    """(27/11/2026, claude-site-custodia, C18 v415, P0c; achado MENOR da verificação do P0b; §1.2) A exceção com que a carga deduplicada é
    aberta: a INTERSEÇÃO das classes isentas de TODAS as cópias (nenhuma, se alguma cópia não tem exceção), com o (repo, caminho, sha256)
    de cada cópia, para o registro por cópia (Cont.marca). A deduplicação abre a carga uma vez só, e o que ela isenta vale para todas as
    cópias: só pode isentar o que TODAS isentam. Era: a exceção da primeira cópia, na ordem do caminho (isentar uma cópia isentava as
    outras, e o resultado dependia da ordem)."""
    excs = [p.get("excecao") for p in ps]
    if not excs or any(e is None for e in excs):
        return None
    classes = frozenset.intersection(*(frozenset(e["classes"]) for e in excs))
    if not classes:
        return None
    copias = tuple(sorted({(e["repo"], e["caminho"], e["sha256"]) for e in excs}))
    return {"repo": copias[0][0], "caminho": copias[0][1], "sha256": copias[0][2], "classes": classes, "copias": copias}


def _abrir_cargas(ctx, cont):
    """Decisão 4 (P0b): cada carga aceita — o sha256 do xz MEDIDO nos bytes é o declarado na mesma cópia e o aceito — é aberta UMA vez,
    aqui, no processo principal (os trabalhadores só a anotam), com o teto de TETO_CARGA só para ela; as outras cópias com a mesma carga
    são deduplicadas (carga_deduplicada). As contagens de dentro da carga vão também à parte, no registro da carga."""
    por_sha = defaultdict(list)
    for p in cont.cargas_pendentes:
        por_sha[p["sha256_xz"]].append(p)
    cont.cargas_pendentes = []
    for sha, ps in sorted(por_sha.items()):
        ps.sort(key=lambda p: (str(p["fonte"]), p["a"]))
        reg = cont.cargas_xz.setdefault(sha, _reg_carga())
        p = ps[0]
        h = _h(pat=p["pat"], membro=p["membro"], escopo="completo", teto=ctx.teto_carga)
        # AO LADO (27/11/2026, P0c; achado MENOR da verificação do P0b): a interseção das exceções de TODAS as cópias, registrada por
        # cópia. Era: h["excecao"] = p.get("excecao") (a da primeira cópia, que isentava as outras)
        h["excecao"] = _excecao_da_carga(ps)
        try:
            with open(p["fonte"], "rb") as f:
                b = f.read()
        except OSError as ex:
            cont.falhas.append({"onde": p["membro"], "erro": type(ex).__name__})
            continue
        t, _ = _decodificar(b)
        raw = None
        for a, bb, tipo, s, _div in achar_blocos(t, [tuple(x) for x in p["ignorar"]]):
            if (a, bb, tipo) == (p["a"], p["b"], p["tipo"]):
                raw = _decodificar_bloco(tipo, s)[0]
                break
        if raw is None or _sha(raw) != sha or sha not in set(RX_XZ_DECL.findall(t)) or sha not in ctx.cargas_aceitas:
            cont.falhas.append({"onde": p["membro"], "erro": "a carga mudou entre a leitura e a abertura"})
            continue
        sub = Cont("C%s." % sha[:8])
        n, por_indice = _examinar_carga(raw, t, sha, p["onde"], ctx, sub, h)
        reg["classes"] = dict(sorted(sub.classes.items()))
        reg["classes_que_reprovam"] = dict(sorted(sub.reprova().items()))
        cont.somar(sub)
        reg.update(aberta_uma_vez=True, deduplicadas=len(ps) - 1, membros=n, por_indice=por_indice,
                   excecao_isenta=sorted(h["excecao"]["classes"]) if h["excecao"] else [],
                   copias_com_excecao=sum(1 for x in ps if x.get("excecao") is not None))
        cont.marca("carga_deduplicada", len(ps) - 1, h)


def resumo_da_arvore(pares):
    """§1.4 do brief do P0b: o resumo da árvore — o sha256 da lista ordenada de "caminho:sha256" (caminho POSIX relativo à raiz do alvo;
    sha256 em hexadecimal minúsculo), unida por \\n, em UTF-8. É o MESMO algoritmo que o invólucro do subir recalcula a partir das
    entradas central/ do manifesto da subida, sem o prefixo."""
    return hashlib.sha256("\n".join(sorted("%s:%s" % (c, s) for c, s in pares)).encode("utf-8")).hexdigest()


# ── o autoteste (R4): os casos plantados, montados em memória ─────────────────────────────────────────────────────────────────────
def _zip(membros):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for n, d in membros.items():
            z.writestr(zipfile.ZipInfo(n, date_time=(2026, 11, 26, 0, 0, 0)), d)
    return buf.getvalue()


def _final_sintetico(pid, slug, membros, combined_errado=False, manifest=None):
    zb = _zip(membros)
    comb = _sha(zb if not combined_errado else zb + b"\0")
    man = manifest if manifest is not None else [{"path": n, "sha256": _sha(d), "bytes": len(d)} for n, d in membros.items()]
    linhas = ["# -*- coding: utf-8 -*-", '"""%s_FINAL (sintético do autoteste do conferidor por dentro)."""' % slug,
              'PATENT_ID = "%s"' % pid.split("_", 1)[0], 'SLUG = "%s"' % slug, 'RUNNER_REL = r"%s"' % "/".join(("patents", pid, "runner", "one.py")),
              'COMBINED_SHA256 = "%s"' % comb, "MANIFEST = " + json.dumps(man, ensure_ascii=False),
              '_B64 = "%s"' % base64.b64encode(zb).decode("ascii"), "", "def _bundle(): return None", ""]
    return "\r\n".join(linhas).encode("utf-8")


def _manifesto_sintetico(final_bytes, pid, slug, files=None, final_sha=None):
    info = _ler_final(final_bytes)
    d = {"patent_id": pid.split("_", 1)[0], "slug": slug, "generated_utc": "2026-11-26T00:00:00Z", "runner": "/".join(("patents", pid, "runner", "one.py")),
         "combined_sha256": info["combined"], "n_files": len(info["manifest"]), "final_bytes": len(final_bytes),
         "final_sha256": final_sha or info["sha256"], "final_bytes_statute": "ACTUAL_FILE_BYTES", "files": files if files is not None else info["manifest"]}
    return json.dumps(d, ensure_ascii=False, indent=1).encode("utf-8")


def _pdf_sintetico(texto_pagina, imagem=False, extras=(), ruim=False, outro_filtro=False):
    """Um PDF mínimo e válido (catálogo, páginas, uma página com o texto num fluxo Flate e a fonte Helvetica), com uma imagem 1x1 opcional,
    fluxos Flate a mais fora da página (extras) e um fluxo Flate que não é zlib (ruim), e a tabela xref. AO LADO (27/11/2026, P0c):
    outro_filtro acrescenta, fora da página e fora das imagens, um fluxo com um filtro que não é o Flate (LZW)."""
    conteudo = zlib.compress(("BT /F1 12 Tf 72 712 Td (%s) Tj ET" % texto_pagina).encode("latin-1"))
    recursos = "<< /Font << /F1 5 0 R >>" + (" /XObject << /Im1 6 0 R >>" if imagem else "") + " >>"
    objs = [b"<< /Type /Catalog /Pages 2 0 R >>", b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            ("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources %s /Contents 4 0 R >>" % recursos).encode("latin-1"),
            b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(conteudo) + conteudo + b"\nendstream",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    if imagem:
        px = zlib.compress(b"\x80")
        objs.append(b"<< /Type /XObject /Subtype /Image /Width 1 /Height 1 /ColorSpace /DeviceGray /BitsPerComponent 8 /Length %d "
                    b"/Filter /FlateDecode >>\nstream\n" % len(px) + px + b"\nendstream")
    for dados in extras:
        z = zlib.compress(dados)
        objs.append(b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(z) + z + b"\nendstream")
    if ruim:
        lixo = b"isto nao e um fluxo zlib"
        objs.append(b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(lixo) + lixo + b"\nendstream")
    if outro_filtro:
        dados = b"um fluxo com um filtro que o conferidor nao le"
        objs.append(b"<< /Length %d /Filter /LZWDecode >>\nstream\n" % len(dados) + dados + b"\nendstream")
    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += b"%d 0 obj\n" % i + o + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    for o in offs:
        out += b"%010d 00000 n \n" % o
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, xref)
    return bytes(out)


def _carga_sintetica(arquivos, sha_declarado=None):
    """Um 'um.py' sintético com uma carga xz: a declaração <prefixo>_META com o xz_sha256, o índice <prefixo>_INDEX e a carga em base64
    de várias linhas. Devolve (bytes do arquivo, sha256 do xz)."""
    blob = b"".join(arquivos.values())
    xz = lzma.compress(blob, preset=0)
    sx = _sha(xz)
    linhas_idx, off = [], 0
    for nome, dado in arquivos.items():
        linhas_idx.append("    (%r, %d, %d, %r, 'texto.txt')," % (nome, off, len(dado), _sha(dado)))
        off += len(dado)
    b64 = base64.b64encode(xz).decode("ascii")
    linhas = ["    '%s'," % b64[i:i + 76] for i in range(0, len(b64), 76)]
    src = ["# carga sintética do autoteste do conferidor por dentro",
           "_CARGA_SINT_META = {'arquivo_itens': %d, 'xz_sha256': '%s'}" % (len(arquivos), sha_declarado or sx),
           "_CARGA_SINT_INDEX = ["] + linhas_idx + ["]", "_EMBEDDED_CARGA_SINT = ["] + linhas + ["]", ""]
    return "\n".join(src).encode("utf-8"), sx


def _palavras(n, semente):
    """Texto sintético de pouca compressão e sem corrida longa: palavras curtas pseudoaleatórias."""
    rnd = random.Random(semente)
    letras = "abcdefghijklmnopqrstuvwxyz"
    out, tam = [], 0
    while tam < n:
        w = "".join(rnd.choice(letras) for _ in range(rnd.randint(3, 8)))
        out.append(w)
        tam += len(w) + 1
    return (" ".join(out) + "\n").encode("ascii")


def _amostras_cruzadas():
    """O conjunto sintético comum da conferência cruzada (§1.1), montado em tempo de execução (a fonte não traz literal que case)."""
    j = "/".join
    dom = "testflight" + ".apple" + ".com"
    cod = "Zq" + "7Kx2Wp"
    url = "https:" + "//" + j((dom, "join", cod))
    conv = [(url, True), (j((dom, "join", cod)), True), (url.replace("/", "\\/"), True), (url.replace("/", "\\\\\\/"), True),
            (url.replace(":", "%3A").replace("/", "%2F"), True), (url.replace(":", "%253A").replace("/", "%252F"), True),
            ("HTTP:" + "//" + j((dom.upper(), "JOIN", cod.lower())), True), ("veja " + j((dom, "join", cod)) + " hoje", True),
            (j((dom, "join", cod)).replace("/", "%2f"), True), (dom, False), (dom + "/", False), (j((dom, "join", "")), False),
            (j((dom, "joinx", cod)), False), (MASK_CONVITE, False), (dom.replace(".", " ") + " join " + cod, False),
            (dom + "%2F" + "join", False), (dom + "/join " + cod, False)]
    pasta = "BR" + "102099000000-0_SINTETICO"
    cam = []
    for sep in ("/", "\\", "\\\\", "\\/", "%2F", "%252f", "//"):
        for alvo in ("andamentos", "notes", "notas", "Notes"):
            cam.append(("ver " + "patents" + sep + pasta + sep + alvo + sep + "x.md", True))
    cam += [("x" + "patents/" + pasta + "/notas/y", True), ("patents/" + "*/notes/x", False), ("patents/" + "**/notes/x", False),
            ("patents\\" + "*\\notes\\x", False), ("patents/" + pasta + "/andamentos", False), ("patents/" + "notes/x", False),
            ("patents/" + "a:b/notes/x", False), ("patents/" + "a%20b/notes/x", False), ("patents/" + pasta + "/notes_v2/x", False),
            ("patents/" + pasta + "/andamentosX/x", False), ("patent/" + pasta + "/notes/x", False)]
    mem = [("andamentos/x.md", True), ("a/andamentos/x.md", True), ("patents/" + pasta + "/notes/x", True),
           ("patents/" + pasta + "/notas/x", True), (pasta + "/notes/x", True), (pasta + "/notas/", True),
           ("patents/" + pasta + "/andamentos/", True), ("Andamentos/x", True), ("notes/x", False), ("a/b/notes/x", False),
           ("andamentosx/y", False), ("x/andamentos", False), ("patents/" + pasta + "/runner/x.py", False), (pasta + "/selo.json", False)]
    return conv, cam, mem


def _conferencia_cruzada():
    """§1.1 do brief do P0b: lê por AST, em tempo de execução, os padrões do conferir_preparos.py (TF_CONVITE, TF_CONVITE_ERE,
    INTERNO_TEXTO, INTERNO_TEXTO_ERE e INTERNO_MEMBRO) e do mascara_pii.py (CONVITE_TF), e confere num conjunto sintético comum que os
    três casam e não casam igual (as formas ERE, com -i, pela decisão; a máscara e este conferidor, também pelo trecho, que é o que a
    máscara troca). Só fica verde quando as três peças estão prontas. Devolve (verde, detalhes sem valor)."""
    det = []
    outros = {}
    for arq, nomes in ((CONFERIR_PREPAROS, _NOMES_CRUZADOS_CP), (MASCARA, _NOMES_CRUZADOS_MASCARA)):
        try:
            arvore = ast.parse(arq.read_text(encoding="utf-8"))
            ns = _executar_definicoes(arvore, nomes, {"re": re}, arq.name)
            for k in nomes:
                v = ns[k]
                outros[k] = re.compile(v, re.I) if isinstance(v, str) else v
        except (Cego, OSError, SyntaxError, UnicodeDecodeError, re.error, KeyError) as ex:
            det.append("%s: os padrões não se leem (%s)" % (arq.name, type(ex).__name__))
    if det:
        return False, det
    conv, cam, mem = _amostras_cruzadas()
    grupos = (("convite", conv, CONVITE, (("TF_CONVITE", False), ("TF_CONVITE_ERE", False), ("CONVITE_TF", True))),
              ("caminho no texto", cam, CAMINHO_ACOMP, (("INTERNO_TEXTO", False), ("INTERNO_TEXTO_ERE", False))),
              ("nome de membro", mem, ACOMP_MEMBRO, (("INTERNO_MEMBRO", False),)))
    for rot, amostras, meu, deles in grupos:
        for i, (s, esperado) in enumerate(amostras):
            sim = bool(meu.search(s))
            if sim != esperado:
                det.append("%s, amostra %d: este conferidor decide %s" % (rot, i, sim))
            for nome, trecho in deles:
                rx = outros[nome]
                if bool(rx.search(s)) != sim:
                    det.append("%s, amostra %d: %s decide diferente" % (rot, i, nome))
                elif trecho and [m.span() for m in rx.finditer(s)] != [m.span() for m in meu.finditer(s)]:
                    det.append("%s, amostra %d: %s troca outro trecho" % (rot, i, nome))
    return not det, det


_POOL = "abcdefghijkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789"
_CAT = {}


def _categorias():
    if not _CAT:
        _CAT.update({_sc.CATEGORY_DIGIT: "0123456789", _sc.CATEGORY_NOT_DIGIT: "abcXYZ", _sc.CATEGORY_SPACE: " ",
                     _sc.CATEGORY_NOT_SPACE: _POOL, _sc.CATEGORY_WORD: _POOL + "_", _sc.CATEGORY_NOT_WORD: " -.:/"})
    return _CAT


def _gerar_in(itens, rnd):
    neg, ok = False, set()
    for op, av in itens:
        if op is _sc.NEGATE:
            neg = True
        elif op is _sc.LITERAL:
            ok.add(chr(av))
        elif op is _sc.RANGE:
            ok.update(chr(c) for c in range(av[0], min(av[1], av[0] + 400) + 1))
        elif op is _sc.CATEGORY:
            ok.update(_categorias().get(av, ""))
    if neg:
        cands = [c for c in _POOL + " -_.:/=+" if c not in ok]
    else:
        cands = sorted(c for c in ok if c.isprintable()) or sorted(ok)
    return rnd.choice(cands) if cands else "a"


def _gerar(sub, rnd, grupos):
    rep = {_sc.MAX_REPEAT, _sc.MIN_REPEAT} | ({_sc.POSSESSIVE_REPEAT} if hasattr(_sc, "POSSESSIVE_REPEAT") else set())
    out = []
    for op, av in sub:
        if op is _sc.LITERAL:
            out.append(chr(av))
        elif op is _sc.NOT_LITERAL:
            out.append("a" if av != ord("a") else "b")
        elif op is _sc.ANY:
            out.append(rnd.choice(_POOL))
        elif op is _sc.IN:
            out.append(_gerar_in(av, rnd))
        elif op is _sc.BRANCH:
            out.append(_gerar(rnd.choice(av[1]), rnd, grupos))
        elif op is _sc.SUBPATTERN:
            s = _gerar(av[3], rnd, grupos)
            if av[0] is not None:
                grupos[av[0]] = s
            out.append(s)
        elif op in rep:
            lo, hi, p = av
            hi = lo + 6 if hi == _sc.MAXREPEAT else hi
            n = rnd.randint(lo, max(lo, min(hi, lo + 6)))
            out.append("".join(_gerar(p, rnd, grupos) for _ in range(n)))
        elif hasattr(_sc, "ATOMIC_GROUP") and op is _sc.ATOMIC_GROUP:
            out.append(_gerar(av, rnd, grupos))
        elif op is _sc.GROUPREF:
            out.append(grupos.get(av, ""))
        elif op is _sc.GROUPREF_EXISTS:
            out.append(_gerar(av[1] if av[0] in grupos else (av[2] or []), rnd, grupos))
        elif op in (_sc.AT, _sc.ASSERT, _sc.ASSERT_NOT):
            continue
        else:
            raise ValueError("op")
    return "".join(out)


def amostra_de(lista, credencial=False):
    """Um texto que casa um marcador da lista carregada, montado em memória e nunca impresso; None se nenhum der."""
    for i, rx in enumerate(lista):
        try:
            arv = _sp.parse(rx.pattern, rx.flags)
        except Exception:  # noqa: BLE001
            continue
        rnd = random.Random(7919 * (i + 1))
        for _ in range(400):
            try:
                s = _gerar(arv, rnd, {})
            except Exception:  # noqa: BLE001
                break
            for cand in (" " + s + " ", "\n" + s + "\n", s):
                m = rx.search(cand)
                if m and not (credencial and FAKE.search(m.group(0))):
                    return cand
    return None


def _pasta_real():
    try:
        ps = sorted(p.name for p in PATENTS_PRIV.iterdir() if p.is_dir() and p.name.startswith("BR") and "_" in p.name)
    except OSError:
        ps = []
    if not ps:
        raise Cego("nenhuma pasta real de patente para montar os casos plantados")
    return ps[0]


def autoteste(ctx):
    """Monta em memória (e, para os casos que rodam o código dos modos, num TemporaryDirectory) os casos plantados (R4) e os pacotes
    limpos; devolve (casos, limpos). Caso que passa = conferidor cego."""
    with tempfile.TemporaryDirectory(prefix="cpd_autoteste_") as tmp:
        return _autoteste(ctx, Path(tmp))


def _autoteste(ctx, TMP):
    real = _pasta_real()
    slug = real.split("_", 1)[1].lower()
    pid = real.split("_", 1)[0]
    t = copy.copy(ctx)
    t.excecoes = {}
    t._pares = {}
    t._pastas = None
    t.nucleo = W / "nao_existe_nucleo_do_autoteste"     # o autoteste não lê o núcleo real
    t.repo = "repo_do_autoteste"
    t.modo = "autoteste"
    t.exige_pypdf = False
    t.cargas_aceitas = set()
    t.idx_nucleo = None
    # um conteúdo sintético cujo sha256 entra numa CÓPIA da lista dos retirados (o mecanismo; a lista real não muda)
    conteudo_ret = b"".join(("conteudo retirado sintetico do autoteste, linha %03d\n" % i).encode("ascii") for i in range(24))
    sha_ret_sint = _sha(conteudo_ret)
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; ordem da gerência c1): os casos plantados usam uma lista SINTÉTICA no formato
    # novo, montada aqui e validada por validar_retirados: os ids neutros, o nome_privado (sintético; nunca pode sair), um retirado_3 com
    # caminho (também um relativo à patente) e sha256, o so_no_privado; o item do convite é o da lista carregada (o código segue o
    # carregado, nunca impresso). Era: uma CÓPIA da lista carregada, com o sha256 sintético num item de id autoteste:
    #   t.ret = dict(ctx.ret); t.ret["sha"] = set(ctx.ret["sha"]) | {sha_ret_sint}; t.ret["sha_itens"] = dict(ctx.ret["sha_itens"])
    #   t.ret["sha_itens"][sha_ret_sint] = ["autoteste"]
    conteudo_ret3 = b"".join(("conteudo sintetico do terceiro item do autoteste, linha %03d\n" % i).encode("ascii") for i in range(24))
    nomes_privados = ["np_sint_%s_%d" % (x, 7919 * (i + 3)) for i, x in enumerate(("um", "dois", "tres", "extra"))]
    cam_r2, cam_r3, cam_snp = "docs_sint/arquivo_retirado_sint.json", "pasta_sint/item_tres_sint.md", "docs_sint/fala_so_privada_sint.md"
    rel_r3_pat = "retirado_relativo_sint/x.json"        # o caminho do retirado_3 relativo à patente (o retrato do site o vê assim)
    lista_sint = {"schema": "iald.central_publica.retirados_do_ar/v1", "itens": [
        {"id": "retirado_1", "nome_privado": nomes_privados[0], "prefixos": {t.repo: ["prefixo_retirado_sint/"]}, "sha256": [sha_ret_sint]},
        {"id": "retirado_2", "nome_privado": nomes_privados[1], "caminhos": {t.repo: [cam_r2]},
         "sha256": [_sha(b"conteudo sintetico do segundo item do autoteste\n")]},
        {"id": "retirado_3", "nome_privado": nomes_privados[2], "caminhos": {t.repo: [cam_r3, "patents/%s/%s" % (pid, rel_r3_pat)]},
         "sha256": [_sha(conteudo_ret3)]},
        {"id": "so_no_privado", "caminhos": {t.repo: [cam_snp]}, "prefixos": {t.repo: ["reparos_sint/"]}, "sha256": []},
        {"id": "convite_testflight", "padrao": ctx.ret["padrao"].pattern, "codigos": list(ctx.ret["codigos"]), "marcador": MASK_CONVITE}]}
    t.ret = validar_retirados(lista_sint, checar_ordem=False)
    j = "/".join
    runner = {j(("patents", real, "runner", "one_sintetico.py")): b"print('ok')\n",
              j(("Patentes", "Skygrid", "SkyGrid_Piloto", "skygrid_sim", "__init__.py")): b"# piloto\n",
              j(("patents", "_formula_completa", "camada.py")): b"VALOR = None\n",
              j(("patents", real, "components.json")): b'{"ok": true}\n'}
    docket = {j(("patents", real, "docket.yaml")): b"processo: sintetico\n"}
    bundle_limpo = _final_sintetico(real, slug, dict(runner, **docket))
    limpo_membros = dict(runner, **docket)
    limpo_membros[j(("patents", real, slug + "_FINAL.bundle_base64.bak.py"))] = bundle_limpo
    final_limpo = _final_sintetico(real, slug, limpo_membros)
    t.publicados = {j(("patents", real, slug + "_FINAL.py")): _sha(final_limpo)}
    t.publicados_sha = {_sha(final_limpo)}
    bundle_solto = _final_sintetico(real, slug, dict(runner, **{j(("patents", real, "docket.yaml")): b"processo: julho\n"}))
    t.t2 = {j(("patents", real, slug + "_FINAL.bundle_base64.bak.py")): _sha(bundle_solto)}
    t.t2_shas = set(t.t2.values())

    def um_acom_limpo():
        fs = {"tgl/TGL_CORE_MEMORY.md": b"# nucleo sintetico\n", "tgl/forma_canonica.md": b"# forma\n",
              "tgl/um_grande_atrator_manifest.md": b"# manifesto\n", "tgl/CUSTODY_MANIFEST.json": b"{}\n",
              "tgl/fronteira/fronteira_render3d.json": b'{"render": 1}\n', "tgl/fronteira/fronteira_selo.json": b'{"selo": 2}\n',
              "tgl/MANIFESTO.json": b"{}\n", "tgl/LEIA-ME.md": b"# leia\n",
              j((real, slug + "_FINAL.py")): final_limpo, j((real, slug + "_FINAL.manifest.json")): _manifesto_sintetico(final_limpo, real, slug),
              j((real, "selo_rodagem.json")): b'{"verdict": "ok"}\n', j((real, "evidence_verified.json")): b"{}\n",
              j((real, "vinculo_patentario.json")): b"{}\n"}
        return fs

    def indice(fs):
        idx = {}
        for nome, b in fs.items():
            papel, fonte = papel_na_tabela(nome)
            if papel in ("fixo", "final", "manifesto"):
                if isinstance(fonte, tuple):
                    idx[fonte[0] + fonte[1] + "20200101.json"] = {"caminho": "", "sha256": _sha(b"velho"), "bytes": 5}
                    fonte = fonte[0] + fonte[1] + "20261126.json"
                idx[fonte] = {"caminho": fonte, "sha256": _sha(b), "bytes": len(b)}
        return idx

    def rodar_um_acom(fs, idx=None, integridade=True, ctx_=None):
        c = Cont()
        conferir_um_acom(fs, integridade, indice(um_acom_limpo()) if idx is None else idx, ctx_ or t, c)
        return c

    def rodar_bytes(b, nome="sintetico.txt", escopo="completo", estrutura=False, ctx_=None):
        c = Cont()
        examinar(b, nome, 0, ctx_ or t, c, _h(pat=real, membro=nome, escopo=escopo, estrutura=estrutura), nome=nome)
        return c

    def rodar_final(b, pid_=real, sl=slug):
        c = Cont()
        conferir_final(b, "sintetico_FINAL.py", 0, t, c, _h(pat=real, membro="sintetico_FINAL.py"), pid=pid_, slug=sl)
        return c

    def rodar_caminho(rel):
        c = Cont()
        caminho(rel, t, c, _h(pat=_pat_de(rel), membro="(caminho)"))
        return c

    def cego(f):
        try:
            f()
        except Cego:
            return True
        except Exception:  # noqa: BLE001
            return False
        return False

    def falha(f):
        try:
            f()
        except FalhaLeitura:
            return True
        except Exception:  # noqa: BLE001
            return False
        return False

    def zip_com(texto_, nome="dado.txt"):
        return _zip({nome: texto_.encode("utf-8") if isinstance(texto_, str) else texto_})

    def aninhar(b, n):
        for i in range(n):
            b = _zip({"n%d.zip" % i: b})
        return b

    def zip_bomba():
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            with z.open("zeros.bin", "w") as f:
                bloco = b"\0" * (1 << 20)
                for _ in range(TETO // len(bloco) + 2):
                    f.write(bloco)
        return buf.getvalue()

    def zip_cifrado():
        b = bytearray(_zip({"segredo.txt": b"nada"}))
        i = b.find(b"PK\x03\x04")
        b[i + 6] |= 1
        i = b.find(b"PK\x01\x02")
        b[i + 8] |= 1
        return bytes(b)

    def zip_cru(entradas, comentario=b"", comentarios=None):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            for n, d in entradas:
                zi = zipfile.ZipInfo(n, date_time=(2026, 11, 26, 0, 0, 0))
                if n.endswith("/"):
                    zi.external_attr = 0o40775 << 16 | 0x10
                if comentarios and n in comentarios:
                    zi.comment = comentarios[n]
                z.writestr(zi, d)
            if comentario:
                z.comment = comentario
        return buf.getvalue()

    def tar_com(texto_):
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w", format=tarfile.USTAR_FORMAT) as tf:
            d = texto_.encode("utf-8")
            ti = tarfile.TarInfo("dado.txt")
            ti.size = len(d)
            tf.addfile(ti, io.BytesIO(d))
        return buf.getvalue()

    def tar_dir_acomp():
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w", format=tarfile.USTAR_FORMAT) as tf:
            ti = tarfile.TarInfo(j(("patents", real, "andamentos", "2026_item_sintetico")))
            ti.type = tarfile.DIRTYPE
            tf.addfile(ti)
            ti = tarfile.TarInfo("ok.txt")
            d = b"nada\n"
            ti.size = len(d)
            tf.addfile(ti, io.BytesIO(d))
        return buf.getvalue()

    def pseudo(n, semente):
        out, h = b"", semente
        while len(out) < n:
            h = hashlib.sha256(h).digest()
            out += h
        return out[:n]

    def escrever(rel, dados, base):
        p = base / rel.replace("/", os.sep)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(dados)
        return str(p)

    cpf = ".".join("%03d" % x for x in (529, 982, 247)) + "-" + "%02d" % 25
    cnj = "%07d-%02d.%04d.%d.%02d.%04d" % (4321765, 12, 2026, 8, 9, 51)
    cep_rot = "C" + "EP" + ": " + "%02d.%03d-%03d" % (74, 123, 456)
    cep_nr = "fica na quadra, %05d-%03d, perto da praça" % (74123, 456)
    rg = "R" + "G: " + "%d.%03d.%03d" % (12, 345, 678)
    fone = "te" + "l: (" + "62" + ") 9" + "%04d-%04d" % (8123, 4567)
    email = "fulano.teste" + "@" + "gmail" + ".com"
    nasc = "data de " + "nascimento: " + "%02d/%02d/%04d" % (11, 3, 1981)
    rnd_tok = random.Random(1129)
    token = "gh" + "p_" + "".join(rnd_tok.choice("ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789") for _ in range(36))
    valor_atrib = "".join(rnd_tok.choice("ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789") for _ in range(20))
    atrib = "pass" + "word" + ' = "' + valor_atrib + '"'
    endereco = "Qua" + "dra 12, " + "Lo" + "te 7, setor sintetico"
    escrit = "agravo" + " interno"
    acomp = j(("patents", real, PASTAS_ACOMP[0], "nota.md"))
    url = "https:" + "//" + j(("testflight" + ".apple" + ".com", "join", "Zq" + "7Kx2Wp"))
    amostra_cred = amostra_de(t.marc_cred, credencial=True)
    amostra_casa = amostra_de(t.marc_casa)
    amostra_terc = amostra_de([ctx._terc_original])
    if amostra_cred is None or amostra_casa is None or amostra_terc is None:
        raise Cego("não foi possível plantar um marcador %s da lista carregada" % (
            "de credencial" if amostra_cred is None else "da casa" if amostra_casa is None else "de terceiro"))
    # AO LADO (27/11/2026, P0d): o sha256 e o caminho da lista SINTÉTICA (do retirado_1 e do retirado_2). Era: ret_sha =
    # sorted(ctx.ret["sha"])[0] e ret_cam = sorted(t.ret["caminhos"])[0], o primeiro da lista carregada
    ret_sha = sha_ret_sint
    ret_cam = cam_r2
    codigo = t.ret["codigos"][0]
    opaco_b64 = base64.b64encode(pseudo(1200, b"opaco")).decode("ascii")
    opaco_hex = pseudo(600, b"hex").hex()
    opaco_b85 = base64.b85encode(pseudo(1200, b"b85")).decode("ascii")
    opaco_linhas = "\n".join(textwrap_76(base64.b64encode(pseudo(1500, b"linhas")).decode("ascii"))) + "\n"
    fs_limpo = um_acom_limpo()

    # (27/11/2026, P0b; achados I1.2 e CRITICO.6, decisão 3) listas de POUCA entropia, em base64 e em hex: a corrida não é diversa e,
    # mesmo assim, é decodificada e lida
    rnd = random.Random(5)
    lista_cnj = "".join("%07d-%02d.%04d.%d.%02d.%04d\n" % (rnd.randrange(10 ** 7), rnd.randrange(100), 2026, 8, 9, rnd.randrange(10 ** 4))
                        for _ in range(60))
    lista_cpf = "".join("%03d.%03d.%03d-%02d\n" % (rnd.randrange(1000), rnd.randrange(1000), rnd.randrange(1000), rnd.randrange(100))
                        for _ in range(80))
    prosa_cnj = ("O processo %s seguiu o rito comum e foi arquivado depois da audiência de conciliação. " % cnj) * 20

    def bloco_pouco_diverso(texto_, enc):
        dado = base64.b64encode(texto_.encode("ascii")).decode("ascii") if enc == "base64" else texto_.encode("ascii").hex()
        if _classificar_b64(dado) is not None:          # a pré-condição do caso: a corrida NÃO é diversa (o buraco do P0)
            raise Parar("a lista sintética ficou diversa: o caso não exercita o buraco")
        return ('DADO = "' + dado + '"\n').encode("ascii")

    # (I1.7) o mini-preparo, o mini-núcleo e o contêiner de verdade, num TemporaryDirectory
    memo = {}

    def mini_preparo():
        if "preparo" not in memo:
            D = TMP / "preparo_sint"
            final_np = _final_sintetico(real, slug, runner)
            mani = _manifesto_sintetico(final_np, real, slug, final_sha=_sha(b"outro FINAL"))
            rf, rm = j(("patents", real, slug + "_FINAL.py")), j(("patents", real, slug + "_FINAL.manifest.json"))
            escrever(rf, final_np, D)
            escrever(rm, mani, D)
            # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; I1.7 da verificação do P0b): o arquivo com sha da lista passa pelo
            # modo_preparo: um FINAL e um manifesto cujos sha256 entram numa CÓPIA da lista dos retirados; e um FINAL que cita o
            # acompanhamento, isento pela lista de exceções (o repo do preparo, o caminho e o sha256 batem)
            final_ret = _final_sintetico(real, "retsint", runner)
            mani_ret = _manifesto_sintetico(final_ret, real, "retsint")
            final_exc = _final_sintetico(real, "excsint", runner)
            if final_exc.count(b"\r\ndef _bundle()") != 1:
                raise Parar("o FINAL sintético mudou de forma: o caso da exceção no preparo não se monta")
            final_exc = final_exc.replace(b"\r\ndef _bundle()", ("\r\n# as notas: " + acomp + "\r\ndef _bundle()").encode("utf-8"))
            rfr, rmr, rfe = (j(("patents", real, n_)) for n_ in ("retsint_FINAL.py", "retsint_FINAL.manifest.json", "excsint_FINAL.py"))
            novos = ((rfr, final_ret), (rmr, mani_ret), (rfe, final_exc))
            for rel_, dados in novos:
                escrever(rel_, dados, D)
            idx = {"arquivos": [{"caminho": rf, "bytes": len(final_np), "sha256": _sha(final_np)},
                                {"caminho": rm, "bytes": len(mani), "sha256": _sha(b"manifesto antigo")}] +
                               [{"caminho": r_, "bytes": len(d_), "sha256": _sha(d_)} for r_, d_ in novos]}
            bi = json.dumps(idx, ensure_ascii=False, indent=1).encode("utf-8")
            escrever("INDICE_PUBLICO.json", bi, D)
            tp = copy.copy(t)
            tp.repo = D.name
            tp.ret = dict(t.ret)
            tp.ret["sha"] = set(t.ret["sha"]) | {_sha(final_ret), _sha(mani_ret)}
            tp.ret["sha_itens"] = dict(t.ret["sha_itens"])
            for s_ in (_sha(final_ret), _sha(mani_ret)):
                tp.ret["sha_itens"][s_] = ["autoteste"]
            tp.excecoes = {(D.name, rfe): {"repo": D.name, "caminho": rfe, "sha256": _sha(final_exc), "bytes": len(final_exc),
                                           "classes": frozenset({"caminho_acompanhamento"})}}
            c = Cont()
            modo_preparo(D, tp, c)
            memo["preparo"] = (c, _sha(bi), {"final_ret": rfr, "mani_ret": rmr, "final_exc": rfe, "sha_exc": _sha(final_exc)})
        return memo["preparo"]

    def arquivo_retirado():
        p = escrever(j(("retirado", "x.json")), conteudo_ret, TMP / "arvore_sint")
        c = Cont()
        _um_arquivo(p, j(("retirado", "x.json")), t, c, False, "completo")
        return c

    def mini_nucleo():
        if "nucleo" not in memo:
            N = TMP / "nucleo_sint"
            escrever(j(("patents", real, slug + "_FINAL.py")), final_limpo, N)
            escrever("INDICE_PUBLICO.json", b'{"arquivos": []}\n', N)
            tn = copy.copy(t)
            tn.nucleo = N
            tn._pares = {}
            tn._pastas = None
            memo["nucleo"] = tn
        return memo["nucleo"]

    def code_json(manifest, files=None, patent=pid):
        return json.dumps({"patent_id": patent, "available": True, "files": files or [], "final": None, "manifest": manifest}).encode("utf-8")

    def manifesto_obj(final_sha=None):
        return json.loads(_manifesto_sintetico(final_limpo, real, slug, final_sha=final_sha).decode("utf-8"))

    def conteiner(fs):
        return _backend().build(fs, _backend().ONCOLOGIA_KEY)

    def rodar_conteiner(fs, nome):
        p = escrever(nome, conteiner(fs), TMP)
        c = Cont()
        n = modo_um_acom(p, mini_nucleo(), c)
        return c, n, p

    def site_sint(arquivos, rel_alvo):
        S = TMP / ("site_%d" % (len(memo) + 1))
        memo[str(S)] = True
        for rel_, dados in arquivos.items():
            escrever(rel_, dados, S)
        ts = copy.copy(t)
        ts.modo = "site"
        c = Cont()
        _um_arquivo(str(S / rel_alvo.replace("/", os.sep)), rel_alvo, ts, c, True, "completo")
        return c

    def mapa(chaves):
        return json.dumps({"/api/patents/%s/code/file?path=%s" % (pid, k): "api/patents/%s/code/file__q_%08x.txt" % (pid, i)
                           for i, k in enumerate(chaves)}).encode("utf-8")

    # (decisão 4) a carga: aceita e declarada (aberta uma vez, deduplicada), não aceita, aceita sem a declaração na mesma cópia
    tc = copy.copy(t)
    tc.teto, tc.teto_carga = 64 * 1024, 1024 * 1024
    arquivos_carga = {"bancada/a.txt": _palavras(60000, 11), "bancada/b.txt": _palavras(50000, 12) + ("cpf " + cpf + "\n").encode("ascii"),
                      j(("patents", real, "andamentos", "nome_sintetico_da_nota.md")): b"# nota sintetica\n"}
    carga_suja, sx_suja = _carga_sintetica(arquivos_carga)
    carga_limpa, sx_limpa = _carga_sintetica({"bancada/a.txt": _palavras(60000, 21), "bancada/b.txt": _palavras(50000, 22)})
    carga_outra, sx_outra = _carga_sintetica({"bancada/c.txt": _palavras(110000, 31)})
    carga_sem_decl, sx_sem_decl = _carga_sintetica({"bancada/d.txt": _palavras(110000, 41)}, sha_declarado=_sha(b"outra carga"))
    tc.cargas_aceitas = {sx_suja, sx_limpa, sx_sem_decl}

    def rodar_cargas(lista):
        c = Cont()
        base = TMP / ("cargas_%d" % len(memo))
        memo[str(base)] = True
        for i, dados in enumerate(lista):
            rel_ = "copia_%d/um.py" % i
            _um_arquivo(escrever(rel_, dados, base), rel_, tc, c, False, "r5")
        _abrir_cargas(tc, c)
        return c

    def carga_aberta_uma_vez():
        c = rodar_cargas([carga_suja, carga_suja])
        r = c.cargas_xz.get(sx_suja, {})
        anon = not any("nome_sintetico" in k for k in c.por_membro) and not any("nome_sintetico" in x for x in c.fora_da_lista)
        return (r.get("aberta_uma_vez") and r.get("deduplicadas") == 1 and r.get("por_indice") and c.classes.get("carga_deduplicada") == 1
                and c.classes.get("cpf", 0) >= 1 and c.classes.get("membro_acompanhamento", 0) >= 1 and anon
                and not c.classes.get("teto_estourado"))

    # (§1.2) a exceção por arquivo
    tx = copy.copy(t)
    tx.repo = "repo_sint"
    doc_exc = ("especificação: as notas ficam em " + acomp + " e o exemplo " + cnj + ".\n").encode("utf-8")
    doc_so_cam = ("especificação: as notas ficam em " + acomp + ".\n").encode("utf-8")
    tx.excecoes = {("repo_sint", "doc/espec.md"): {"repo": "repo_sint", "caminho": "doc/espec.md", "sha256": _sha(doc_exc),
                                                   "bytes": len(doc_exc), "classes": frozenset({"caminho_acompanhamento"})},
                   ("repo_sint", "doc/so_caminho.md"): {"repo": "repo_sint", "caminho": "doc/so_caminho.md", "sha256": _sha(doc_so_cam),
                                                        "bytes": len(doc_so_cam), "classes": frozenset({"caminho_acompanhamento"})}}

    def rodar_excecao(rel_, dados, ctx_=None):
        c = Cont()
        _um_arquivo(escrever(rel_, dados, TMP / "excecao"), rel_, ctx_ or tx, c, False, "r5")
        return c

    def excecao_isenta_so_a_classe():
        c = rodar_excecao("doc/espec.md", doc_exc)
        return (c.classes.get("caminho_acompanhamento", 0) == 0 and c.classes.get("excecao_aplicada", 0) >= 1 and c.classes.get("cnj", 0) >= 1
                and bool(c.excecoes_aplicadas))

    # (I1.10 e I6.6) o membro do acompanhamento no leiaute do um.acom: contado e anônimo
    def acom_membro_anonimo():
        c = Cont()
        conferir_um_acom({j((real, "andamentos", "2026_nome_sintetico.md")): b"# n\n", j((real, "notes", "outro_sintetico.md")): b"x\n"},
                         True, {}, t, c)
        nomes = list(c.por_membro) + c.fora_da_tabela
        return c.classes.get("membro_acompanhamento") == 2 and not any("sintetico" in x for x in nomes)

    tpdf = copy.copy(t)
    tpdf.teto_pdf = 32 * 1024

    # ── (27/11/2026, claude-site-custodia, C18 v415, P0c) os casos plantados novos, dos achados da verificação do P0b; os valores são
    # montados aqui, em tempo de execução ──
    # (achado IMPORTANTE) o UTF-16 sem BOM, o cp1252 e o corte dos 95% do critério estrito
    rnd16 = random.Random(29)
    nomes16 = ["nome%02d" % i for i in range(12)]
    json_cp1252 = json.dumps([{"nome": ("a" + "çã" + "o" if i == 7 else rnd16.choice(nomes16)),
                               "cpf": "%03d.%03d.%03d-%02d" % (rnd16.randrange(1000), rnd16.randrange(1000), rnd16.randrange(1000),
                                                               rnd16.randrange(100))} for i in range(40)],
                             ensure_ascii=False, separators=(",", ":")).encode("cp1252")
    if len(json_cp1252) % 2:
        json_cp1252 += b" "            # o comprimento par, que o ramo falso do UTF-16 exigia
    b64_cp1252 = base64.b64encode(json_cp1252).decode("ascii")
    prosa_utf8 = "A ação do titular seguiu o rito comum; a cobrança foi concluída e a notícia, publicada. " * 30
    prosa_utf16 = ("O titular de CPF %s compareceu; o processo %s seguiu o rito comum e foi arquivado. " % (cpf, cnj)) * 10
    rnd_ctl = random.Random(23)
    b64_pouco_imprimivel = base64.b64encode(bytes(rnd_ctl.choice(range(1, 127)) for _ in range(1500))).decode("ascii")

    def exige_diverso(dado, rot):
        if _classificar_b64(dado) is None:          # a pré-condição: a corrida é diversa (o binário dela é bloco opaco, não ruído)
            raise Parar("o caso %s ficou pouco diverso: não exercita o bloco opaco" % rot)
        return dado

    def bloco_utf16(texto_, cod, forma):
        raw = texto_.encode(cod)
        dado = base64.b64encode(raw).decode("ascii") if forma == "base64" else raw.hex()
        return ('DADO = "' + dado + '"\n').encode("ascii")

    def lido_utf8(c):
        return c.classes.get("cpf", 0) >= 1 and bool(c.reprova()) and not c.classes.get("utf16_decodificado")

    # (achado MENOR) a carga deduplicada com a exceção de uma cópia só
    carga_cnj, sx_cnj = _carga_sintetica({"bancada/a.txt": _palavras(60000, 51), "bancada/b.txt": ("processo " + cnj + "\n").encode("ascii")})

    def carga_excecao(quais):
        """Duas cópias da MESMA carga (com um CNJ), cada uma num arquivo; a lista de exceções isenta o cnj só nas cópias de quais."""
        te_ = copy.copy(tc)
        te_.cargas_aceitas = set(tc.cargas_aceitas) | {sx_cnj}
        te_.repo = "repo_sint"
        copias = [carga_cnj, carga_cnj + b"# a segunda copia difere so no fim\n"]
        te_.excecoes = {}
        for i_ in quais:
            rel_ = "copia_%d/um.py" % i_
            te_.excecoes[("repo_sint", rel_)] = {"repo": "repo_sint", "caminho": rel_, "sha256": _sha(copias[i_]), "bytes": len(copias[i_]),
                                                 "classes": frozenset({"cnj"})}
        c = Cont()
        base = TMP / ("cargas_exc_%s" % ("_".join(str(x) for x in quais) or "nenhuma"))
        for i_, dados in enumerate(copias):
            rel_ = "copia_%d/um.py" % i_
            _um_arquivo(escrever(rel_, dados, base), rel_, te_, c, False, "r5")
        _abrir_cargas(te_, c)
        return c, [("repo_sint", "copia_%d/um.py" % i_, _sha(copias[i_])) for i_ in quais]

    def carga_excecao_vaza(quais):
        c, _ = carga_excecao(quais)
        r = c.cargas_xz.get(sx_cnj, {})
        return bool(c.classes.get("cnj", 0) >= 1 and c.reprova() and r.get("aberta_uma_vez") and r.get("deduplicadas") == 1)

    def carga_excecao_todas():
        c, chaves = carga_excecao([0, 1])
        r = c.cargas_xz.get(sx_cnj, {})
        por_copia = all(any(tuple(k[:3]) == ch and k[3] == "cnj" for k in c.excecoes_aplicadas) for ch in chaves)
        return bool(not c.classes.get("cnj") and c.classes.get("excecao_aplicada", 0) >= 1 and por_copia and r.get("aberta_uma_vez")
                    and r.get("excecao_isenta") == ["cnj"] and r.get("copias_com_excecao") == 2)

    # (I1.7) o modo_preparo com a exceção; o contêiner cujo sha256 é retirado; a exceção do membro do um.acom
    def preparo_excecao():
        c, _sha_idx, x = mini_preparo()
        pm = c.por_membro.get(x["final_exc"], {})
        return bool(pm.get("excecao_aplicada", 0) >= 1 and not pm.get("caminho_acompanhamento") and any(
            k[1] == x["final_exc"] and k[2] == x["sha_exc"] and k[3] == "caminho_acompanhamento" for k in c.excecoes_aplicadas))

    def conteiner_retirado():
        b = conteiner({"tgl/LEIA-ME.md": b"# leia\n", "tgl/MANIFESTO.json": b"{}\n"})
        p = escrever("conteiner_retirado.acom", b, TMP)
        tn = copy.copy(mini_nucleo())
        tn.ret = dict(t.ret)
        tn.ret["sha"] = set(t.ret["sha"]) | {_sha(b)}
        tn.ret["sha_itens"] = dict(t.ret["sha_itens"])
        tn.ret["sha_itens"][_sha(b)] = ["autoteste"]
        c = Cont()
        modo_um_acom(p, tn, c)
        return c.por_membro.get("(contêiner)", {}).get("retirado_sha_arquivo", 0) >= 1

    def acom_excecao():
        fonte = TABELA_FIXA["tgl/forma_canonica.md"]
        dados = ("# forma\nas notas: " + acomp + "\n").encode("utf-8")
        fs = dict(fs_limpo, **{"tgl/forma_canonica.md": dados})
        te_ = copy.copy(t)
        te_.excecoes = {(t.nucleo.name, fonte): {"repo": t.nucleo.name, "caminho": fonte, "sha256": _sha(dados), "bytes": len(dados),
                                                 "classes": frozenset({"caminho_acompanhamento"})}}
        c = rodar_um_acom(fs, idx=indice(fs), ctx_=te_)
        pm = c.por_membro.get("tgl/forma_canonica.md", {})
        return bool(pm.get("excecao_aplicada", 0) >= 1 and not c.classes.get("caminho_acompanhamento"))

    # (achado MENOR) as regras novas: a exceção com o repo ou o caminho errado; a pasta que não se lista
    tx_repo = copy.copy(tx)
    tx_repo.excecoes = {("outro_repo_sint", "doc/espec.md"): dict(tx.excecoes[("repo_sint", "doc/espec.md")], repo="outro_repo_sint")}
    tx_cam = copy.copy(tx)
    tx_cam.excecoes = {("repo_sint", "doc/outro.md"): dict(tx.excecoes[("repo_sint", "doc/espec.md")], caminho="doc/outro.md")}

    def pasta_que_nao_se_lista():
        """(I1.5) A pasta que não se lista: o os.walk com onerror põe o erro na lista, e cada erro vira falha (o mesmo laço do
        modo_arvore, sem chamá-lo: uma exceção injetada no modo, nos testes de saída, não pode cair no autoteste)."""
        D = TMP / "nao_existe_arvore_do_autoteste"
        erros = []
        for _ in _arquivos(D, erros):
            pass
        c = Cont()
        raiz_ = "\\\\?\\" + str(Path(D).resolve())
        for ex in erros:
            _falha_de_listagem(ex, raiz_, t, c)
        return bool(erros) and bool(c.falhas)

    # (achado MENOR) o retrato do site: o caminho normalizado, a query lida por parse_qs, o files[] de todo dict com a lista files
    qq = urllib.parse.quote

    def mapa_q(queries):
        """O _mapa.json com a query INTEIRA de cada chave (o path= em qualquer posição)."""
        return json.dumps({"/api/patents/%s/code/file?%s" % (pid, q_): "api/patents/%s/code/file__q_%08x.txt" % (pid, 4096 + i)
                           for i, q_ in enumerate(queries)}).encode("utf-8")

    def site_mapa(queries):
        return site_sint({"api/_mapa.json": mapa_q(queries)}, "api/_mapa.json")

    def json_files(obj, nome="api/patents/x/code.json", ctx_=None):
        return rodar_bytes(json.dumps(obj).encode("utf-8"), nome, estrutura=True, ctx_=ctx_)

    def retrato_anonimo():
        """A entrada do acompanhamento no retrato (a chave do _mapa.json, com ./, e o files[] de um code.json sem manifest): contada e
        anônima; o nome não vai a por_membro."""
        nome_ = "nome_sintetico_da_nota.md"
        c1 = site_mapa(["path=" + qq("./andamentos/" + nome_, safe="")])
        c2 = json_files({"patent_id": pid, "files": [{"path": "notas/" + nome_}]})
        nomes_ = list(c1.por_membro) + list(c2.por_membro)
        return (c1.classes.get("arquivo_acompanhamento", 0) >= 1 and c2.classes.get("arquivo_acompanhamento", 0) >= 1
                and not any("nome_sintetico" in x for x in nomes_))

    # ── (27/11/2026, claude-site-custodia, C18 v415, P0d) os casos da ordem dos ids neutros (a lista sintética no formato novo) e dos 4
    # MENORES da A2 da verificação do P0c; os valores são montados aqui, em tempo de execução ──
    def lista_com(sem=(), renomear=None, extra=(), muda=None):
        """Uma cópia da lista sintética: sem os ids de sem, com os ids renomeados, com os itens de extra e com muda = (id, chave, valor)."""
        d_ = copy.deepcopy(lista_sint)
        d_["itens"] = [i for i in d_["itens"] if i["id"] not in sem]
        for i in d_["itens"]:
            if renomear and i["id"] in renomear:
                i["id"] = renomear[i["id"]]
            if muda and i["id"] == muda[0]:
                i[muda[1]] = muda[2]
        d_["itens"].extend(copy.deepcopy(list(extra)))
        return d_

    def cego_dos_ids_neutros(d_):
        """O cego com a mensagem dos ids neutros, exata; ela não cita id nem nome privado da lista."""
        try:
            validar_retirados(d_, checar_ordem=False)
        except Cego as ex:
            return str(ex) == MSG_IDS_NEUTROS and not any(x in str(ex) for x in nomes_privados)
        except Exception:  # noqa: BLE001
            return False
        return False

    def por_item(c, iid, classe):
        """A classe que reprova, contada também no item pelo id neutro."""
        return c.classes.get(classe, 0) >= 1 and c.retirados_por_item.get(iid, {}).get(classe, 0) >= 1 and bool(c.reprova())

    def arquivo_do_retirado_3():
        p = escrever("arvore_sint3/copia_do_tres.bin", conteudo_ret3, TMP)
        c = Cont()
        _um_arquivo(p, "copia_do_tres.bin", t, c, False, "completo")
        return por_item(c, "retirado_3", "retirado_sha_arquivo")

    def nome_privado_nunca_sai():
        """Os três itens retirados com ocorrência (um prefixo do retirado_1, o caminho do retirado_2, o sha256 do retirado_3 num membro):
        o stdout do relatório traz os rótulos [item retirado_N], e nem ele nem o relatório trazem um nome privado da lista."""
        c = rodar_caminho("prefixo_retirado_sint/a.txt")
        c.somar(rodar_caminho(cam_r2))
        c.somar(rodar_bytes(_zip({"dados_sint/c3.json": conteudo_ret3}), "pacote.zip"))
        rel_ = {}
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            _completar_relatorio(rel_, "arquivos", "", t, c, REPROVADO, time.time())
        s_ = buf.getvalue()
        tudo = s_ + json.dumps(rel_, ensure_ascii=False, default=str)
        return (all(("[item %s]" % i) in s_ for i in ("retirado_1", "retirado_2", "retirado_3"))
                and not any(x in tudo for x in nomes_privados))

    def id_fora_do_padrao():
        """Um item a mais com id fora do padrão neutro: lido pelo leitor genérico e posto só pela posição (item_nao_neutro_<n>)."""
        d_ = lista_com(extra=[{"id": nomes_privados[3], "caminhos": {t.repo: ["extra_sint/x.md"]}, "sha256": []}])
        r_ = validar_retirados(d_, checar_ordem=False)
        tq = copy.copy(t)
        tq.ret = r_
        c = Cont()
        caminho("extra_sint/x.md", tq, c, _h(membro="(caminho)"))
        pos_ = "item_nao_neutro_%d" % len(d_["itens"])
        visto = repr((r_["itens"], r_["sha_itens"], r_["prefixos_itens"], r_["caminhos_itens"], r_["agulhas"], dict(c.retirados_por_item)))
        return (set(c.retirados_por_item) == {pos_} and pos_ in r_["itens"] and nomes_privados[3] not in visto
                and _rotulo_item(nomes_privados[3]) == "[item fora do padrão neutro]")

    def rotulo_do_retrato_anonimo():
        """N8: a entrada do files[] que cai numa regra do retrato e traz o convite no nome, e a que sobe acima da raiz: contadas e anônimas;
        nem o código do convite nem o nome vão a por_membro."""
        cod_ = url.rsplit("/", 1)[1]
        c1 = json_files({"patent_id": pid, "available": True, "final": None, "manifest": None,
                         "files": [{"path": "sobras_sint/" + url.split("//", 1)[1] + ".md"}]})
        c2 = json_files({"patent_id": pid, "available": True, "final": None, "manifest": None, "files": [{"path": "../segredo_sint_n8/a.md"}]})
        nomes_ = list(c1.por_membro) + list(c2.por_membro)
        return (c1.classes.get("pasta_sobras", 0) >= 1 and c2.classes.get("retrato_ilegivel", 0) >= 1
                and not any(cod_ in x for x in nomes_) and not any("segredo_sint_n8" in x for x in nomes_))

    # (achado MENOR, o surrogate; regra da gerência c1) a lista de CPF em UTF-16-LE com um surrogate solto no meio (bloco opaco) e com o
    # surrogate truncado só no fim (lida pela tentativa sem o último caractere do base64)
    le16 = lista_cpf.encode("utf-16-le")
    meio16 = (len(le16) // 4) * 2
    u16_solto = le16[:meio16] + b"\x00\xd8" + le16[meio16:]
    u16_truncado = le16 + "\U0001F600".encode("utf-16-le")[:2]

    def bloco_b64_pouco_diverso(raw, rot):
        dado = base64.b64encode(raw).decode("ascii")
        if _classificar_b64(dado) is not None:          # a pré-condição: a corrida NÃO é diversa (não é a diversidade que dá o opaco)
            raise Parar("o caso %s ficou diverso: não exercita o ruído" % rot)
        return ('DADO = "' + dado + '"\n').encode("ascii")

    casos = [
        (1, "membro na pasta do acompanhamento (nome real de patente)", "membro_acompanhamento",
         lambda: rodar_final(_final_sintetico(real, slug, dict(runner, **{acomp: b"# nota\n"})))),
        (2, "caminho do acompanhamento no texto, com barra", "caminho_acompanhamento", lambda: rodar_bytes(("ver " + acomp).encode(), escopo="r5")),
        (2, "caminho do acompanhamento no texto, com barra invertida", "caminho_acompanhamento",
         lambda: rodar_bytes(("ver " + acomp.replace("/", "\\")).encode(), escopo="r5")),
        (2, "caminho do acompanhamento no texto, com barra invertida dupla", "caminho_acompanhamento",
         lambda: rodar_bytes(("ver " + acomp.replace("/", "\\\\")).encode(), escopo="r5")),
        (2, "caminho do acompanhamento no texto, com a barra escapada do JSON", "caminho_acompanhamento",
         lambda: rodar_bytes(json.dumps({"p": acomp}).replace("/", "\\/").encode(), escopo="r5")),
        (2, "caminho do acompanhamento no texto, com %252F", "caminho_acompanhamento",
         lambda: rodar_bytes(("ver " + acomp.replace("/", "%252F")).encode(), escopo="r5")),
        (3, "CNJ dentro de um zip", "cnj", lambda: rodar_bytes(zip_com("processo " + cnj), "pacote.zip")),
        (4, "CEP rotulado dentro de um zip", "cep_rotulado", lambda: rodar_bytes(zip_com(cep_rot), "pacote.zip")),
        (5, "CEP sem rótulo dentro de um zip", "cep_nao_rotulado", lambda: rodar_bytes(zip_com(cep_nr), "pacote.zip")),
        (6, "CPF dentro de um zip", "cpf", lambda: rodar_bytes(zip_com("cpf do titular " + cpf), "pacote.zip")),
        (7, "marcador de credencial da lista carregada (nunca impresso)", "marcador_credencial",
         lambda: rodar_bytes(zip_com(amostra_cred), "pacote.zip")),
        (8, "marcador da casa da lista carregada (nunca impresso)", "marcador_casa", lambda: rodar_bytes(zip_com(amostra_casa), "pacote.zip")),
        (9, "URL do convite", "convite_url", lambda: rodar_bytes(("baixe em " + url).encode(), escopo="r5")),
        (9, "URL do convite, forma escapada do JSON", "convite_url", lambda: rodar_bytes(json.dumps({"u": url}).replace("/", "\\/").encode(), escopo="r5")),
        (9, "URL do convite, forma escapada duas vezes do JSON", "convite_url",
         lambda: rodar_bytes(url.replace("/", "\\\\\\/").encode(), escopo="r5")),
        (9, "URL do convite, forma %2F", "convite_url", lambda: rodar_bytes(url.replace("/", "%2F").replace(":", "%3A").encode(), escopo="r5")),
        (9, "URL do convite, forma %252F", "convite_url",
         lambda: rodar_bytes(url.replace("/", "%252F").replace(":", "%253A").encode(), escopo="r5")),
        (10, "o código do convite sozinho (da lista; nunca impresso)", "convite_codigo",
         lambda: rodar_bytes(("o código é " + codigo + " no app").encode(), escopo="r5")),
        (11, "sha256 retirado citado no texto (informativa: o caso b)", "retirado_sha",
         lambda: rodar_bytes(json.dumps({"sha256": ret_sha}).encode(), escopo="r5")),
        (11, "caminho retirado citado no texto (informativa: o caso b)", "retirado_caminho", lambda: rodar_bytes(("ver " + ret_cam).encode(), escopo="r5")),
        (11, "arquivo num caminho retirado", "retirado_caminho_arquivo", lambda: rodar_caminho(ret_cam)),
        # AO LADO (27/11/2026, P0d): o nome do membro do zip passa a ser neutro
        (11, "membro de zip com o sha256 de um item retirado (I1.4)", "retirado_sha_objeto",
         lambda: rodar_bytes(_zip({"dados_sint/c1.json": conteudo_ret}), "pacote.zip")),
        (11, "bloco base64 que decodifica no conteúdo de um item retirado (I1.4)", "retirado_sha_objeto",
         lambda: rodar_bytes(('D = "' + base64.b64encode(conteudo_ret).decode("ascii") + '"\n').encode("ascii"))),
        (11, "arquivo da árvore com o sha256 retirado, pelo código do modo (I1.7)", "retirado_sha_arquivo", arquivo_retirado),
        (12, "membro do zip de um FINAL fora da lista", "membro_fora_da_lista",
         lambda: rodar_final(_final_sintetico(real, slug, dict(runner, **{j(("patents", real, "outra_coisa.txt")): b"x\n"})))),
        (13, "membro do um.acom fora da tabela", "acom_membro_fora_da_tabela", lambda: rodar_um_acom(dict(fs_limpo, **{"tgl/extra.md": b"# a\n"}))),
        (14, "COMBINED errado", "final_combined_errado", lambda: rodar_final(_final_sintetico(real, slug, runner, combined_errado=True))),
        (15, "manifesto sem par", "manifesto_sem_par",
         lambda: rodar_um_acom(dict(fs_limpo, **{j((real, slug + "_FINAL.manifest.json")):
                                                 _manifesto_sintetico(final_limpo, real, slug, final_sha=_sha(b"outro FINAL"))}))),
        (16, "entrada do acompanhamento num manifesto", "manifesto_entrada_acompanhamento",
         lambda: rodar_bytes(_manifesto_sintetico(final_limpo, real, slug, files=[{"path": acomp, "sha256": _sha(b"n"), "bytes": 1}]),
                             "x_FINAL.manifest.json", estrutura=True)),
        (17, "nível 2 (zip dentro de zip) com CPF", "cpf", lambda: rodar_bytes(_zip({"dentro.zip": zip_com("cpf " + cpf)}), "pacote.zip")),
        (18, "teto: profundidade acima de 3", "teto_estourado", lambda: rodar_bytes(aninhar(zip_com("fundo"), 4), "pacote.zip")),
        (18, "teto: mais de 64 MB descomprimidos", "teto_estourado", lambda: rodar_bytes(zip_bomba(), "bomba.zip")),
        (19, "bloco opaco em base64", "bloco_opaco", lambda: rodar_bytes(('DADO = "' + opaco_b64 + '"\n').encode())),
        (19, "bloco opaco em hex", "bloco_opaco", lambda: rodar_bytes(("h = " + opaco_hex + "\n").encode())),
        (19, "bloco opaco em base85", "bloco_opaco", lambda: rodar_bytes(("b = " + opaco_b85 + "\n").encode())),
        (19, "bloco opaco em base64 de várias linhas", "bloco_opaco", lambda: rodar_bytes(("-----\n" + opaco_linhas).encode())),
        (19, "base64 de uma LISTA de pouca entropia com CNJ (decisão 3, CRITICO.6)", "cnj",
         lambda: rodar_bytes(bloco_pouco_diverso(lista_cnj, "base64"))),
        (19, "base64 de uma lista de CPF (I1.2)", "cpf", lambda: rodar_bytes(bloco_pouco_diverso(lista_cpf, "base64"))),
        (19, "hex de uma lista de CPF (I1.2)", "cpf", lambda: rodar_bytes(bloco_pouco_diverso(lista_cpf, "hex"))),
        (19, "base64 de prosa com CNJ (decisão 3)", "cnj",
         lambda: rodar_bytes(('DADO = "' + base64.b64encode(prosa_cnj.encode("utf-8")).decode("ascii") + '"\n').encode("ascii"))),
        (20, "UTF-16 com BOM e CEP", "cep_rotulado", lambda: rodar_bytes(zip_com(cep_rot.encode("utf-16")), "pacote.zip")),
        (20, "UTF-16 sem BOM e CEP", "cep_rotulado", lambda: rodar_bytes(zip_com(("endereço " + cep_rot).encode("utf-16-le")), "pacote.zip")),
        (21, "docket num FINAL não publicado", "docket_fora_do_tolerado", lambda: rodar_final(_final_sintetico(real, slug, dict(runner, **docket)))),
        (21, "docket solto na árvore", "docket_fora_do_tolerado", lambda: rodar_caminho(j(("patents", real, "docket.yaml")))),
        (21, "docket num zip qualquer", "docket_fora_do_tolerado", lambda: rodar_bytes(_zip(docket), "pacote.zip")),
        (22, "gzip com CPF", "cpf", lambda: rodar_bytes(gzip_bytes(("cpf " + cpf).encode()), "dado.txt.gz")),
        (22, "tar com CPF", "cpf", lambda: rodar_bytes(tar_com("cpf " + cpf), "pacote.tar")),
        (22, "7z", "compactado_nao_verificavel" if not _tem_py7zr() else "compactado_ilegivel",
         lambda: rodar_bytes(b"7z\xbc\xaf\x27\x1c" + pseudo(64, b"7z"), "pacote.7z")),
        (22, "zip ilegível", "compactado_ilegivel", lambda: rodar_bytes(b"PK\x03\x04" + pseudo(200, b"ruim"), "pacote.zip")),
        (22, "membro de zip cifrado", "compactado_cifrado", lambda: rodar_bytes(zip_cifrado(), "pacote.zip")),
        (23, "membro do um.acom diferente do índice do núcleo (C4)", "c4_diferente_do_nucleo",
         lambda: rodar_um_acom(dict(fs_limpo, **{"tgl/forma_canonica.md": b"# outra forma\n"}))),
        (23, "FINAL do um.acom que não é o publicado (D1)", "c4_final_nao_publicado",
         lambda: rodar_um_acom(dict(fs_limpo, **{j((real, slug + "_FINAL.py")): _final_sintetico(real, slug, runner)}))),
        (23, "MANIFEST interno diferente do zip", "final_manifest_difere_do_zip",
         lambda: rodar_final(_final_sintetico(real, slug, runner, manifest=[{"path": "x", "sha256": _sha(b"x")}]))),
        (24, "pasta de sobras", "pasta_sobras", lambda: rodar_caminho(j(("sobras_v415", "a", "b.txt")))),
        (24, "arquivo na pasta do acompanhamento", "arquivo_acompanhamento", lambda: rodar_caminho(acomp)),
        # (27/11/2026, P0b; achado I1.6) cada classe de texto DENTRO de um zip, com valor sintético montado em tempo de execução
        (26, "RG dentro de um zip", "rg", lambda: rodar_bytes(zip_com(rg), "pacote.zip")),
        (26, "telefone dentro de um zip", "telefone", lambda: rodar_bytes(zip_com(fone), "pacote.zip")),
        (26, "e-mail pessoal dentro de um zip", "email_pessoal", lambda: rodar_bytes(zip_com("escreva para " + email), "pacote.zip")),
        (26, "data de nascimento dentro de um zip", "nascimento", lambda: rodar_bytes(zip_com(nasc), "pacote.zip")),
        (26, "credencial pelos TOKENS dentro de um zip", "credencial", lambda: rodar_bytes(zip_com("chave " + token), "pacote.zip")),
        (26, "credencial pelo ATRIB dentro de um zip", "credencial", lambda: rodar_bytes(zip_com(atrib), "pacote.zip")),
        (26, "terceiro da lista carregada dentro de um zip (nunca impresso)", "terceiro", lambda: rodar_bytes(zip_com(amostra_terc), "pacote.zip")),
        (26, "endereço com quadra e lote dentro de um zip", "endereco", lambda: rodar_bytes(zip_com(endereco), "pacote.zip")),
        (26, "acervo do Escritório dentro de um zip", "escritorio", lambda: rodar_bytes(zip_com("houve " + escrit), "pacote.zip")),
        # (27/11/2026, P0b; achado I1.9) o nome antes de is_dir(), a entrada de diretório com bytes, os comentários e a sobra
        (27, "entrada de diretório do zip na pasta do acompanhamento", "membro_acompanhamento",
         lambda: rodar_bytes(zip_cru([(j(("patents", real, "andamentos", "")), b""), ("ok.txt", b"x\n")]), "pacote.zip")),
        (27, "entrada de 'diretório' do zip que traz bytes com CPF", "cpf",
         lambda: rodar_bytes(zip_cru([(j(("patents", real, "runner", "pasta", "")), ("cpf " + cpf).encode())]), "pacote.zip")),
        (27, "diretório de tar na pasta do acompanhamento", "membro_acompanhamento", lambda: rodar_bytes(tar_dir_acomp(), "pacote.tar")),
        (27, "gzip limpo com CPF colado depois do fluxo", "cpf",
         lambda: rodar_bytes(gzip_bytes(b"nada\n") + (" cpf " + cpf + "\n").encode(), "dado.gz")),
        (27, "CPF no comentário do zip", "cpf", lambda: rodar_bytes(zip_cru([("a.txt", b"nada\n")], comentario=("cpf " + cpf).encode()), "x.zip")),
        (27, "CPF no comentário de um membro do zip", "cpf",
         lambda: rodar_bytes(zip_cru([("a.txt", b"nada\n")], comentarios={"a.txt": ("cpf " + cpf).encode()}), "x.zip")),
        # (27/11/2026, P0b; achados I1.10 e I6.6) o membro do acompanhamento no leiaute do um.acom
        (28, "membro do um.acom em <pasta BR>/andamentos e /notes: contado e anônimo", "membro_acompanhamento", acom_membro_anonimo),
        # (27/11/2026, P0b; achado I1.7) o código dos modos, num TemporaryDirectory
        (29, "mini-preparo: FINAL não publicado (modo_preparo)", "c4_final_nao_publicado", lambda: mini_preparo()[0]),
        (29, "mini-preparo: manifesto sem par (modo_preparo)", "manifesto_sem_par", lambda: mini_preparo()[0]),
        (29, "mini-preparo: arquivo diferente do índice (modo_preparo, C4)", "c4_diferente_do_nucleo", lambda: mini_preparo()[0]),
        (29, "mini-preparo: o relatório amarra o sha256 do índice lido (§1.4)", "amarracao",
         lambda: mini_preparo()[0].alvo_sha256 == mini_preparo()[1]),
        (29, "um.acom com a integridade False", "acom_integridade", lambda: rodar_um_acom(fs_limpo, integridade=False)),
        (29, "code.json com manifesto de patente sem FINAL no núcleo (par ausente)", "manifesto_sem_par",
         lambda: rodar_bytes(code_json(manifesto_obj(), patent="BR" + "000000000000-0"), "api/patents/x/code.json", estrutura=True)),
        (29, "code.json com manifesto que não fecha com o FINAL do núcleo", "manifesto_sem_par",
         lambda: rodar_bytes(code_json(manifesto_obj(final_sha=_sha(b"outro"))), "api/patents/x/code.json", estrutura=True, ctx_=mini_nucleo())),
        (29, "um.acom de verdade (montado pelo backend) abre com os membros e o CPF de um deles é lido", "cpf",
         lambda: rodar_conteiner({"tgl/LEIA-ME.md": ("cpf " + cpf + "\n").encode(), "tgl/MANIFESTO.json": b"{}\n"}, "conteiner_cpf.acom")[0]),
        (29, "um.acom de verdade: os membros vêm e o relatório amarra o sha256 do arquivo (§1.4)", "amarracao",
         lambda: (lambda r: r[1] == 2 and r[0].alvo_sha256 == _sha(Path(r[2]).read_bytes()))(
             rodar_conteiner({"tgl/LEIA-ME.md": b"# leia\n", "tgl/MANIFESTO.json": b"{}\n"}, "conteiner_limpo.acom"))),
        (29, "um.acom sem membros é falha de leitura", "falha", lambda: falha(lambda: rodar_conteiner({}, "conteiner_vazio.acom"))),
        # (27/11/2026, P0b; achado I1.8) a forma do aviso do retrato
        (30, "chave manifest sem combined_sha256 (não é manifesto nem aviso)", "manifesto_ilegivel",
         lambda: rodar_bytes(code_json({"patent_id": pid, "slug": slug, "final_sha256": "0" * 64, "files": []}), "api/patents/x/code.json",
                             estrutura=True)),
        (30, "chave manifest que é uma lista", "manifesto_ilegivel",
         lambda: rodar_bytes(code_json([{"path": "a", "sha256": "1" * 64}]), "api/patents/x/code.json", estrutura=True)),
        (30, "aviso com uma chave a mais", "manifesto_ilegivel",
         lambda: rodar_bytes(code_json({"patent_id": pid, "aviso": "x", "files": []}), "api/patents/x/code.json", estrutura=True)),
        (30, "chave manifest sem combined_sha256 com entrada do acompanhamento", "manifesto_entrada_acompanhamento",
         lambda: rodar_bytes(code_json({"patent_id": pid, "final_sha256": "0" * 64, "files": [{"path": acomp, "sha256": "1" * 64}]}),
                             "api/patents/x/code.json", estrutura=True)),
        # (27/11/2026, P0b; achados I1.3 e CRITICO.14) o retrato do site nas formas relativas à patente
        (31, "site: _mapa.json com ?path=docket.yaml", "docket_fora_do_tolerado",
         lambda: site_sint({"api/_mapa.json": mapa(["docket.yaml"])}, "api/_mapa.json")),
        (31, "site: _mapa.json com o path= na pasta andamentos, com a barra codificada", "arquivo_acompanhamento",
         lambda: site_sint({"api/_mapa.json": mapa(["andamentos%2F2026_item.md"])}, "api/_mapa.json")),
        (31, "site: _mapa.json com o path= na pasta notas, com a barra invertida codificada duas vezes", "arquivo_acompanhamento",
         lambda: site_sint({"api/_mapa.json": mapa(["notas%255C2026_item.md"])}, "api/_mapa.json")),
        (31, "site: _mapa.json com uma pasta de sobras", "pasta_sobras",
         lambda: site_sint({"api/_mapa.json": mapa(["sobras_x%2Fa.txt"])}, "api/_mapa.json")),
        (31, "site: code.json com files[] 'andamentos/<item>' (relativo à patente)", "arquivo_acompanhamento",
         lambda: rodar_bytes(code_json(None, files=[{"path": "andamentos/2026-11-20_item.md", "bytes": 10}]), "api/patents/x/code.json",
                             estrutura=True)),
        (31, "site: code.json com files[] 'notas\\<item>'", "arquivo_acompanhamento",
         lambda: rodar_bytes(code_json(None, files=[{"path": "notas\\2026_item.md", "bytes": 10}]), "api/patents/x/code.json", estrutura=True)),
        (31, "site: code.json com files[] 'docket.yaml'", "docket_fora_do_tolerado",
         lambda: rodar_bytes(code_json(None, files=[{"path": "docket.yaml", "bytes": 10}]), "api/patents/x/code.json", estrutura=True)),
        # (27/11/2026, P0b; decisão 4) a carga do um.py
        (32, "carga aceita e declarada: aberta uma vez, deduplicada, por índice, com o CPF e o acompanhamento anônimo dentro", "carga",
         carga_aberta_uma_vez),
        (32, "carga com outro sha256 (não aceita) fica no teto normal e reprova", "teto_estourado", lambda: rodar_cargas([carga_outra])),
        (32, "carga aceita sem a declaração na mesma cópia fica no teto normal e reprova", "teto_estourado",
         lambda: rodar_cargas([carga_sem_decl])),
        # (27/11/2026, P0b; decisão 2 e §1.2) a exceção da lista privada
        (33, "exceção por arquivo isenta só a classe nomeada (o CNJ do mesmo arquivo reprova)", "excecao", excecao_isenta_so_a_classe),
        (33, "exceção com o sha256 diferente não vale", "caminho_acompanhamento",
         lambda: rodar_excecao("doc/espec.md", doc_exc.replace(b"especifica", b"Especifica"))),
        # (27/11/2026, P0b; achado I1.1) o PDF
        (34, "PDF com CPF no fluxo de conteúdo", "cpf", lambda: rodar_bytes(_pdf_sintetico("cpf " + cpf), "x.pdf")),
        (34, "PDF com fluxo Flate que não é zlib", "pdf_fluxo_ilegivel", lambda: rodar_bytes(_pdf_sintetico("nada", ruim=True), "x.pdf")),
        (34, "PDF cujos fluxos fora das imagens estouram o teto", "pdf_fluxos_acima_do_teto",
         lambda: rodar_bytes(_pdf_sintetico("nada", extras=[b"a" * 40000]), "x.pdf", ctx_=tpdf)),
        # (27/11/2026, P0b; §1.1) a conferência cruzada dos padrões canônicos com o conferidor do delta e a máscara
        (35, "padrões canônicos iguais no conferidor do delta e na máscara (§1.1; verde só com as três peças prontas)", "cruzado",
         lambda: _conferencia_cruzada()),
        # ── (27/11/2026, claude-site-custodia, C18 v415, P0c) os casos dos achados da verificação do P0b ──
        # (achado IMPORTANTE) o UTF-16 sem BOM só com o padrão de NUL, decidido antes do UTF-8; o hex sem a leitura base64
        (19, "base64 de um JSON cp1252 com CPF (não é UTF-8 nem UTF-16; diverso): bloco opaco, não texto lido", "bloco_opaco",
         lambda: rodar_bytes(('DADO = "' + exige_diverso(b64_cp1252, "do JSON cp1252") + '"\n').encode("ascii"))),
        (19, "texto estrito: UTF-8 válido com menos de 95% de imprimíveis não é texto (diverso: bloco opaco)", "bloco_opaco",
         lambda: rodar_bytes(('DADO = "' + exige_diverso(b64_pouco_imprimivel, "dos 95%") + '"\n').encode("ascii"))),
        (19, "base85 de uma lista de CPF (decodificado, qualquer que seja a diversidade)", "cpf",
         lambda: rodar_bytes(('DADO = "' + base64.b85encode(lista_cpf.encode("ascii")).decode("ascii") + '"\n').encode("ascii"))),
        (20, "base64 de uma lista de CPF em UTF-16-LE sem BOM", "cpf", lambda: rodar_bytes(bloco_utf16(lista_cpf, "utf-16-le", "base64"))),
        (20, "hex de uma lista de CPF em UTF-16-LE sem BOM", "cpf", lambda: rodar_bytes(bloco_utf16(lista_cpf, "utf-16-le", "hex"))),
        (20, "base64 de uma lista de CPF em UTF-16-BE sem BOM", "cpf", lambda: rodar_bytes(bloco_utf16(lista_cpf, "utf-16-be", "base64"))),
        (20, "hex de uma lista de CPF em UTF-16-BE sem BOM", "cpf", lambda: rodar_bytes(bloco_utf16(lista_cpf, "utf-16-be", "hex"))),
        (20, "hex de uma lista de CPF em UTF-16-LE sem BOM com um byte solto no fim (comprimento ímpar)", "cpf",
         lambda: rodar_bytes(('DADO = "' + (lista_cpf.encode("utf-16-le") + b"\n").hex() + '"\n').encode("ascii"))),
        (20, "base64 de prosa em UTF-16-LE sem BOM com CNJ (diversa): lida, não bloco opaco", "cnj",
         lambda: rodar_bytes(bloco_utf16(prosa_utf16, "utf-16-le", "base64"))),
        (20, "base64 de um texto UTF-8 comum (acentos) com CPF continua lido como UTF-8", "utf8",
         lambda: lido_utf8(rodar_bytes(('DADO = "' + base64.b64encode((prosa_utf8 + "cpf " + cpf + "\n").encode("utf-8")).decode("ascii")
                                        + '"\n').encode("ascii")))),
        # (achado MENOR) a carga deduplicada abre com a interseção das exceções de todas as cópias
        (32, "carga deduplicada com a exceção do CNJ só na 1ª cópia: o CNJ reprova (a 2ª cópia publica o mesmo)", "carga",
         lambda: carga_excecao_vaza([0])),
        (32, "carga deduplicada com a exceção do CNJ só na 2ª cópia: o CNJ reprova", "carga", lambda: carga_excecao_vaza([1])),
        (32, "carga deduplicada com a exceção do CNJ nas duas cópias: isenta e registrada por cópia", "carga", carga_excecao_todas),
        # (I1.7) o arquivo com sha da lista e a exceção pelo modo_preparo; o contêiner com sha da lista; a exceção no um.acom
        (29, "mini-preparo: FINAL com o sha256 de um item retirado (modo_preparo)", "retirado_sha_arquivo",
         lambda: mini_preparo()[0].por_membro.get(mini_preparo()[2]["final_ret"], {}).get("retirado_sha_arquivo", 0) >= 1),
        (29, "mini-preparo: manifesto com o sha256 de um item retirado (modo_preparo)", "retirado_sha_arquivo",
         lambda: mini_preparo()[0].por_membro.get(mini_preparo()[2]["mani_ret"], {}).get("retirado_sha_arquivo", 0) >= 1),
        (29, "mini-preparo: a exceção da lista privada vale no modo_preparo (repo, caminho e sha256; só a classe nomeada)", "excecao",
         preparo_excecao),
        (29, "um.acom cujo sha256 é de um item retirado (o contêiner, pelo modo_um_acom)", "retirado_sha_arquivo", conteiner_retirado),
        (29, "um.acom: a exceção da lista privada vale pela fonte do membro no núcleo", "excecao", acom_excecao),
        # (achado MENOR) as regras novas que o autoteste não exercitava
        (33, "exceção com o sha256 certo e o repo errado não vale", "caminho_acompanhamento",
         lambda: rodar_excecao("doc/espec.md", doc_exc, ctx_=tx_repo)),
        (33, "exceção com o sha256 certo e o caminho errado não vale", "caminho_acompanhamento",
         lambda: rodar_excecao("doc/espec.md", doc_exc, ctx_=tx_cam)),
        (34, "PDF com fluxo de outro filtro (não Flate) fora das imagens", "pdf_fluxo_ilegivel",
         lambda: rodar_bytes(_pdf_sintetico("nada", outro_filtro=True), "x.pdf")),
        (36, "pasta que não se lista (os.walk com onerror): falha de leitura (I1.5)", "falha", pasta_que_nao_se_lista),
        # (achado MENOR) o retrato do site: o caminho normalizado antes das regras; a query por parse_qs; o files[] de todo dict
        (31, "site: _mapa.json com path=./andamentos/<item> (o caminho é normalizado)", "arquivo_acompanhamento",
         lambda: site_mapa(["path=" + qq("./andamentos/2026_item.md", safe="")])),
        (31, "site: _mapa.json com path=/andamentos/<item>", "arquivo_acompanhamento",
         lambda: site_mapa(["path=" + qq("/andamentos/2026_item.md", safe="")])),
        (31, "site: _mapa.json com path=dispositivo/../andamentos/<item>", "arquivo_acompanhamento",
         lambda: site_mapa(["path=" + qq("dispositivo/../andamentos/2026_item.md", safe="")])),
        (31, "site: _mapa.json com path= que sobe acima da raiz da patente", "retrato_ilegivel",
         lambda: site_mapa(["path=" + qq("../outra/a.py", safe="")])),
        (31, "site: _mapa.json com ?raw=1&path=docket.yaml (o path= fora da 1ª posição)", "docket_fora_do_tolerado",
         lambda: site_mapa(["raw=1&path=docket.yaml"])),
        (31, "site: _mapa.json com ?path=docket.yaml&v=2 (outro parâmetro depois)", "docket_fora_do_tolerado",
         lambda: site_mapa(["path=docket.yaml&v=2"])),
        (31, "site: _mapa.json com o path= de um caminho retirado", "retirado_caminho_arquivo",
         lambda: site_mapa(["path=" + qq(ret_cam, safe="")])),
        (31, "site: _mapa.json que não é dicionário", "retrato_ilegivel", lambda: site_sint({"api/_mapa.json": b"[1, 2]\n"}, "api/_mapa.json")),
        (31, "site: code.json sem manifest e sem final, files[] 'andamentos/<item>'", "arquivo_acompanhamento",
         lambda: json_files({"patent_id": pid, "files": [{"path": "andamentos/2026_item.md"}]})),
        (31, "site: code.json sem manifest, files[] 'docket.yaml'", "docket_fora_do_tolerado",
         lambda: json_files({"patent_id": pid, "final": None, "files": [{"path": "docket.yaml"}]})),
        (31, "site: code.json com files[] './notas/<item>' (normalizado)", "arquivo_acompanhamento",
         lambda: rodar_bytes(code_json(None, files=[{"path": "./notas/2026_item.md"}]), "api/patents/x/code.json", estrutura=True)),
        (31, "site: code.json com files[] que sobe acima da raiz da patente", "retrato_ilegivel",
         lambda: rodar_bytes(code_json(None, files=[{"path": "../x/a.py"}]), "api/patents/x/code.json", estrutura=True)),
        (31, "site: code.json com files[] sem path", "retrato_ilegivel",
         lambda: rodar_bytes(code_json(None, files=[{"bytes": 3}]), "api/patents/x/code.json", estrutura=True)),
        (31, "site: code.json com uma entrada string em files[] (não é a forma do retrato)", "retrato_ilegivel",
         lambda: rodar_bytes(code_json(None, files=["dispositivo/a.py"]), "api/patents/x/code.json", estrutura=True)),
        (31, "site: code.json com files que não é lista", "retrato_ilegivel",
         lambda: json_files({"patent_id": pid, "available": True, "final": None, "manifest": None, "files": {"a": 1}})),
        (31, "site: code.json com files[] de um caminho retirado", "retirado_caminho_arquivo",
         lambda: rodar_bytes(code_json(None, files=[{"path": ret_cam}]), "api/patents/x/code.json", estrutura=True)),
        (31, "dict com a lista files que não é o code.json (sem manifest e final), files[] 'andamentos/<item>'", "arquivo_acompanhamento",
         lambda: json_files({"patent_id": pid, "files": [{"path": "andamentos/2026_item.md", "bytes": 1}]},
                            nome="api/patents/x/code/file__q_sint.txt")),
        (31, "dict aninhado com a lista files (numa lista de patentes), files[] 'docket.yaml'", "docket_fora_do_tolerado",
         lambda: json_files({"patentes": [{"patent_id": pid, "files": [{"path": "docket.yaml"}]}]}, nome="api/indice_sint.json")),
        (31, "site: a entrada do acompanhamento no retrato é contada e anônima (o nome não vai ao relatório)", "anonimo", retrato_anonimo),
        # ── (27/11/2026, claude-site-custodia, C18 v415, P0d) a ordem dos ids neutros e o retirado_3, na lista sintética do formato novo ──
        (11, "arquivo num caminho do retirado_3 (o leitor genérico; contado no id neutro)", "retirado",
         lambda: por_item(rodar_caminho(cam_r3), "retirado_3", "retirado_caminho_arquivo")),
        (11, "arquivo da árvore com o sha256 do retirado_3, pelo código do modo", "retirado", arquivo_do_retirado_3),
        (11, "membro de zip com o sha256 do retirado_3", "retirado",
         lambda: por_item(rodar_bytes(_zip({"dados_sint/c3.json": conteudo_ret3}), "pacote.zip"), "retirado_3", "retirado_sha_objeto")),
        (11, "bloco base64 que decodifica no conteúdo do retirado_3", "retirado",
         lambda: por_item(rodar_bytes(('D = "' + base64.b64encode(conteudo_ret3).decode("ascii") + '"\n').encode("ascii")), "retirado_3",
                          "retirado_sha_objeto")),
        (11, "arquivo num prefixo do retirado_1, contado no id neutro", "retirado",
         lambda: por_item(rodar_caminho("prefixo_retirado_sint/b.txt"), "retirado_1", "retirado_caminho_arquivo")),
        (11, "arquivo no caminho do so_no_privado (o leitor genérico)", "retirado",
         lambda: por_item(rodar_caminho(cam_snp), "so_no_privado", "retirado_caminho_arquivo")),
        (37, "o nome privado de um item nunca sai no stdout nem no relatório; o rótulo é [item retirado_N]", "rotulo", nome_privado_nunca_sai),
        (37, "um item a mais com id fora do padrão neutro sai só pela posição (item_nao_neutro_<n>)", "rotulo", id_fora_do_padrao),
        # (os 4 MENORES da A2) B7 e B7b: o code.json de topo com um sha256 do manifesto não é pulado; o manifesto pulado é só o completo
        (31, "site: code.json com final_sha256 no topo e files[] 'andamentos/<item>' (B7)", "arquivo_acompanhamento",
         lambda: json_files({"patent_id": pid, "available": True, "final": None, "manifest": None, "final_sha256": "0" * 64,
                             "files": [{"path": "andamentos/2026_item.md"}]})),
        (31, "site: code.json com combined_sha256 no topo e files[] 'docket.yaml' (B7b)", "docket_fora_do_tolerado",
         lambda: json_files({"patent_id": pid, "available": True, "final": None, "manifest": None, "combined_sha256": "0" * 64,
                             "files": [{"path": "docket.yaml"}]})),
        (31, "site: code.json com as três chaves do manifesto no topo e files[] 'docket.yaml' (o code.json de topo nunca é pulado)",
         "docket_fora_do_tolerado",
         lambda: json_files({"patent_id": pid, "available": True, "final": None, "manifest": None, "final_sha256": "0" * 64,
                             "combined_sha256": "1" * 64, "files": [{"path": "docket.yaml", "sha256": "2" * 64}]})),
        (31, "dict aninhado com só o final_sha256 (não é o manifesto completo) e files[] 'andamentos/<item>'", "arquivo_acompanhamento",
         lambda: json_files({"patent_id": pid, "available": True, "final": None, "manifest": None, "files": [],
                             "extra": {"final_sha256": "0" * 64, "files": [{"path": "andamentos/2026_item.md"}]}})),
        # B6: o JSON de raiz lista, no arquivo e dentro de um bloco base64 lido como texto (as duas guardas do _estrutura_json)
        (31, "JSON de raiz lista com um dict com a lista files, 'andamentos/<item>' (B6)", "arquivo_acompanhamento",
         lambda: json_files([{"patent_id": pid, "files": [{"path": "andamentos/2026_item.md"}]}], nome="api/patents/x/lista_sint.json")),
        (31, "bloco base64 que decodifica num JSON de raiz lista com files[] 'andamentos/<item>' (B6, a guarda do texto já decodificado)",
         "arquivo_acompanhamento",
         lambda: rodar_bytes(('D = "' + base64.b64encode(json.dumps(
             [{"patent_id": pid, "files": [{"path": "dispositivo/m%02d.py" % i_} for i_ in range(30)]},
              {"patent_id": pid, "files": [{"path": "andamentos/2026_item.md"}]}]).encode("utf-8")).decode("ascii") + '"\n').encode("ascii"),
             "api/patents/x/bloco_lista_sint.txt", estrutura=True)),
        # os 7 comportamentos que não tinham caso (N1, N2, N3, N6, N7, N8 e N10 da verificação do P0c)
        (31, "site: _mapa.json com o docket só no 2º path (N1)", "docket_fora_do_tolerado",
         lambda: site_mapa(["path=" + qq("dispositivo/a.py", safe="") + "&path=docket.yaml"])),
        (31, "site: _mapa.json com o retirado só no 2º path (N1)", "retirado_caminho_arquivo",
         lambda: site_mapa(["path=" + qq("dispositivo/a.py", safe="") + "&path=" + qq(ret_cam, safe="")])),
        (31, "dict fora do retrato com uma entrada só com name 'andamentos/<item>' (N2)", "arquivo_acompanhamento",
         lambda: json_files({"patent_id": pid, "files": [{"name": "andamentos/2026_item.md", "bytes": 1}]}, nome="api/patents/x/code/file__q_n2.txt")),
        (31, "dict fora do retrato com uma entrada string 'andamentos/<item>' (N3)", "arquivo_acompanhamento",
         lambda: json_files({"patent_id": pid, "files": ["andamentos/2026_item.md"]}, nome="api/patents/x/code/file__q_n3.txt")),
        (31, "dict fora do retrato com files[] '../andamentos/<item>' (o .. que sobe sai antes das regras; N6)", "arquivo_acompanhamento",
         lambda: json_files({"patent_id": pid, "files": [{"path": "../andamentos/2026_item.md"}]}, nome="api/patents/x/code/file__q_n6.txt")),
        (31, "dict aninhado sem patent_id: o retirado relativo à patente vale pelo patent_id de cima (N7)", "retirado_caminho_arquivo",
         lambda: json_files({"patent_id": pid, "available": True, "final": None, "manifest": None, "files": [],
                             "extra": {"files": [{"path": rel_r3_pat}]}})),
        (31, "site: a entrada que cai numa regra e traz o convite no nome, e a que sobe acima da raiz: anônimas (N8)", "anonimo",
         rotulo_do_retrato_anonimo),
        (31, "site: _mapa.json com path= vazio (N10)", "retrato_ilegivel", lambda: site_mapa(["path="])),
        (31, "site: _mapa.json com path=. (N10)", "retrato_ilegivel", lambda: site_mapa(["path=."])),
        # o UTF-16 com surrogate solto (regra da gerência c1): bloco opaco, falha fechada, nunca ruído
        (20, "base64 (pouco diverso) de uma lista de CPF em UTF-16-LE com um surrogate solto no meio: bloco opaco, não ruído", "bloco_opaco",
         lambda: rodar_bytes(bloco_b64_pouco_diverso(u16_solto, "do surrogate solto"))),
        (20, "hex de uma lista de CPF em UTF-16-LE com um surrogate solto no meio: bloco opaco", "bloco_opaco",
         lambda: rodar_bytes(('DADO = "' + u16_solto.hex() + '"\n').encode("ascii"))),
        (20, "base64 de uma lista de CPF em UTF-16-LE com o surrogate truncado só no fim: lida pela tentativa sem o último (CPF)", "cpf",
         lambda: rodar_bytes(('DADO = "' + base64.b64encode(u16_truncado).decode("ascii") + '"\n').encode("ascii"))),
        # o padrão de NUL do P0c, que o autoteste não exercitava (N4, N5 e N13 do mutar_N da verificação do P0c; o N12 não muda nada que se
        # veja: o corte final de 95% decide sozinho)
        (20, "arquivo com NUL nas duas paridades (não é o padrão do UTF-16) e um CPF em ASCII: lido como UTF-8 (a outra paridade, N4)", "cpf",
         lambda: rodar_bytes(b"A\x00B\x00C\x00D\x00\x00\x00" * 200 + ("cpf " + cpf + "\n").encode("ascii"), "dado.bin")),
        (20, "base64 de 8 KB de uma letra só e de uma lista de CPF em UTF-16-LE: o padrão de NUL conta em todos os bytes do bloco (N5)", "cpf",
         lambda: rodar_bytes(('DADO = "' + base64.b64encode(b"A" * 8192 + (lista_cpf * 3).encode("utf-16-le")).decode("ascii")
                              + '"\n').encode("ascii"))),
        (20, "arquivo com 64 bytes em UTF-16 e o resto em ASCII com CPF: o padrão de NUL do arquivo conta nos primeiros 8 KB (N13)", "cpf",
         lambda: rodar_bytes("cabecalho utf16 sint".ljust(32).encode("utf-16-le") + ("texto comum " * 60 + "cpf " + cpf + "\n").encode("ascii"),
                             "dado.txt")),
    ]
    resultados = []
    for num, desc, classe, f in casos:
        try:
            r = f()
            if isinstance(r, tuple):
                ok, det = bool(r[0]), r[1]
                if not ok and det:
                    desc = desc + " [" + "; ".join(det[:4]) + ("; …" if len(det) > 4 else "") + "]"
            elif isinstance(r, bool) or r is None:
                ok = bool(r)
            else:
                ok = r.classes.get(classe, 0) >= 1 and (classe in INFORMATIVAS or bool(r.reprova()))
        except Exception as ex:  # noqa: BLE001
            ok, desc = False, desc + " [erro %s]" % type(ex).__name__
        resultados.append({"caso": num, "descricao": desc, "esperado": classe, "recusado": ok})
    listas = [
        (25, "lista de marcadores vazia dá cego", lambda: cego(lambda: validar_marcadores({"markers": []}))),
        (25, "lista de marcadores curta (7 de credencial) dá cego",
         lambda: cego(lambda: validar_marcadores({"markers": [{"id": k, "re": "zq%d" % i} for i, k in enumerate(sorted(_IDS_CRED)[:7])]}))),
        (25, "marcadores da casa abaixo do mínimo dão cego",
         lambda: cego(lambda: validar_marcadores({"markers": [{"id": k, "re": "zq%d" % i} for i, k in enumerate(sorted(_IDS_CRED))]}))),
        (25, "lista de retirados sem os códigos dá cego",
         lambda: cego(lambda: validar_retirados({"schema": "iald.central_publica.retirados_do_ar/v1", "itens": []}, checar_ordem=False))),
        (25, "lista de retirados ausente dá cego", lambda: cego(lambda: _carregar_retirados(W / "nao_existe_RETIRADOS.json"))),
        # (27/11/2026, P0d; ordem da gerência c1) os ids neutros: sem um dos exigidos, cego com a mensagem que manda regerar
        (25, "lista sem o retirado_1 dá cego, com a mensagem dos ids neutros", lambda: cego_dos_ids_neutros(lista_com(sem=("retirado_1",)))),
        (25, "lista sem o retirado_2 dá cego, com a mensagem dos ids neutros", lambda: cego_dos_ids_neutros(lista_com(sem=("retirado_2",)))),
        (25, "lista sem o convite_testflight dá cego, com a mensagem dos ids neutros",
         lambda: cego_dos_ids_neutros(lista_com(sem=("convite_testflight",)))),
        (25, "lista com os dois itens nos ids de antes (fora do padrão neutro) dá cego; a mensagem não cita id de lá",
         lambda: cego_dos_ids_neutros(lista_com(renomear={"retirado_1": nomes_privados[0], "retirado_2": nomes_privados[1]}))),
        (25, "retirado_1 sem prefixos dá cego",
         lambda: cego(lambda: validar_retirados(lista_com(muda=("retirado_1", "prefixos", {t.repo: []})), checar_ordem=False))),
        (25, "retirado_2 sem sha256 dá cego",
         lambda: cego(lambda: validar_retirados(lista_com(muda=("retirado_2", "sha256", [])), checar_ordem=False))),
        (25, "lista de exceções com o esquema errado dá cego",
         lambda: cego(lambda: _carregar_excecoes(escrever("exc_ruim.json", b'{"schema": "outro", "entradas": []}', TMP)))),
        (25, "lista de exceções com classe que não se isenta dá cego",
         lambda: cego(lambda: _carregar_excecoes(escrever("exc_classe.json", json.dumps(
             {"schema": "iald.central_publica.excecoes_conferidor/v1", "entradas": [
                 {"repo": "r", "caminho": "a.md", "sha256": "0" * 64, "bytes": 1, "classes": ["cpf"], "motivo": "teste"}]}).encode(), TMP)))),
        (25, "lista de exceções ausente vale como vazia (não é cego)",
         lambda: _carregar_excecoes(TMP / "nao_existe_EXCECOES.json") == ({}, None)),
    ]
    for num, desc, f in listas:
        try:
            ok = bool(f())
        except Exception:  # noqa: BLE001
            ok = False
        resultados.append({"caso": num, "descricao": desc, "esperado": "cego", "recusado": ok})
    limpos = []
    c = rodar_um_acom(fs_limpo)
    limpos.append({"descricao": "um.acom limpo: FINAL publicado com docket e pacote de julho, manifesto do par, C4 igual",
                   "aprovado": not c.reprova() and c.classes.get("docket_tolerado", 0) >= 2 and c.classes.get("manifesto_par_ok", 0) == 1,
                   "docket_tolerado": c.classes.get("docket_tolerado", 0)})
    c = rodar_bytes(bundle_solto, j(("patents", real, slug + "_FINAL.bundle_base64.bak.py")))
    limpos.append({"descricao": "pacote de julho solto igual ao blob do HEAD do núcleo, com docket (D2 ii)",
                   "aprovado": not c.reprova() and c.classes.get("docket_tolerado", 0) >= 1, "docket_tolerado": c.classes.get("docket_tolerado", 0)})
    # controles do falso positivo (R2): corrida de identificador, números compactos e lista de sha256 não são bloco
    veredito = "_".join("TGLQGFINAL%02dPROOFBYNATURE" % (i % 100) for i in range(600))
    numeros = json.dumps([round(0.001 * i * i, 3) for i in range(600)], separators=(",", ":"))
    hashes = "\n".join(_sha(b"%d" % i) for i in range(40)) + "\n"
    caminho_longo = "/".join("pasta%03d" % i for i in range(150))
    hashes_pk = "504b0304" + _sha(b"pk")[8:] + "\n" + hashes
    for desc, dado in (("veredito longo em maiúsculas e sublinhado não é bloco", json.dumps({"verdict": veredito})),
                       ("números compactos sem espaço não são bloco", numeros), ("lista de sha256 em linhas não é bloco", hashes),
                       ("lista de sha256 em linhas que só por acaso começa com a magia do zip é ruído", hashes_pk),
                       ("corrida longa de um símbolo só é ruído, não bloco opaco", "x = '" + "A" * 1500 + "'\n"),
                       ("caminho longo sem espaço é ruído, não bloco opaco", caminho_longo + "\n")):
        c = rodar_bytes(dado.encode("utf-8"), "controle.json")
        limpos.append({"descricao": desc, "aprovado": not c.reprova(), "docket_tolerado": 0})
    # (27/11/2026, P0b) os limpos novos: o texto limpo em base64 é lido e não reprova; o par do code.json com o núcleo; a exceção; a
    # carga limpa aberta uma vez; o PDF com imagem; o _mapa.json sem nada do acompanhamento
    c = rodar_bytes(('DADO = "' + base64.b64encode(("texto limpo e comum, sem dado nenhum. " * 60).encode("ascii")).decode("ascii") + '"\n').encode())
    limpos.append({"descricao": "base64 de um texto limpo é lido (bloco_texto_lido) e não reprova (R2_LITERAL False)",
                   "aprovado": not c.reprova() and c.classes.get("bloco_texto_lido", 0) >= 1, "docket_tolerado": 0})
    c = rodar_bytes(code_json(manifesto_obj()), "api/patents/x/code.json", estrutura=True, ctx_=mini_nucleo())
    limpos.append({"descricao": "code.json com o manifesto que fecha o par com o FINAL do núcleo",
                   "aprovado": not c.reprova() and c.classes.get("manifesto_par_ok", 0) == 1, "docket_tolerado": 0})
    c = rodar_bytes(code_json({"patent_id": pid, "aviso": "o manifesto saiu da cópia pública"}), "api/patents/x/code.json", estrutura=True)
    limpos.append({"descricao": "code.json com o aviso do retrato, exatamente {patent_id, aviso}",
                   "aprovado": not c.reprova() and c.classes.get("manifesto_aviso", 0) == 1, "docket_tolerado": 0})
    c = rodar_excecao("doc/so_caminho.md", doc_so_cam)
    limpos.append({"descricao": "arquivo isento pela lista de exceções (repo, caminho e sha256 batem) não reprova",
                   "aprovado": not c.reprova() and c.classes.get("excecao_aplicada", 0) >= 1, "docket_tolerado": 0})
    c = rodar_cargas([carga_limpa, carga_limpa, carga_limpa])
    r = c.cargas_xz.get(sx_limpa, {})
    limpos.append({"descricao": "carga limpa aceita em três cópias: aberta uma vez, duas deduplicadas, sem teto estourado",
                   "aprovado": not c.reprova() and bool(r.get("aberta_uma_vez")) and r.get("deduplicadas") == 2, "docket_tolerado": 0})
    c = rodar_bytes(_pdf_sintetico("texto comum", imagem=True), "x.pdf")
    limpos.append({"descricao": "PDF limpo com imagem: a imagem fica fora do orçamento (pdf_imagens_nao_lidas)",
                   "aprovado": not c.reprova() and c.classes.get("pdf_imagens_nao_lidas", 0) == 1, "docket_tolerado": 0})
    c = site_sint({"api/_mapa.json": mapa(["dispositivo%2Fa.py", "components.json"])}, "api/_mapa.json")
    limpos.append({"descricao": "site: _mapa.json só com o código da patente", "aprovado": not c.reprova(), "docket_tolerado": 0})
    # (27/11/2026, claude-site-custodia, C18 v415, P0c) os limpos novos: o texto UTF-8 comum em base64 segue lido como UTF-8; o UTF-16
    # sem BOM limpo é lido como UTF-16; o _mapa.json com o path= em outra posição e com ./; o conteúdo exportado que não é o retrato (files
    # de nomes, files que não é lista); o manifesto de topo com o docket no files[] (as regras dele, não as do retrato)
    c = rodar_bytes(('DADO = "' + base64.b64encode(prosa_utf8.encode("utf-8")).decode("ascii") + '"\n').encode("ascii"))
    limpos.append({"descricao": "base64 de um texto UTF-8 comum (acentos) é lido como UTF-8 e não reprova",
                   "aprovado": not c.reprova() and c.classes.get("bloco_texto_lido", 0) >= 1 and not c.classes.get("utf16_decodificado"),
                   "docket_tolerado": 0})
    c = rodar_bytes(bloco_utf16(prosa_utf8, "utf-16-le", "base64"))
    limpos.append({"descricao": "base64 de um texto limpo em UTF-16-LE sem BOM é lido como UTF-16 e não reprova",
                   "aprovado": not c.reprova() and c.classes.get("bloco_texto_lido", 0) >= 1 and c.classes.get("utf16_decodificado", 0) >= 1,
                   "docket_tolerado": 0})
    c = site_mapa(["raw=1&path=" + qq("./dispositivo/a.py", safe=""), "path=components.json&v=2"])
    limpos.append({"descricao": "site: _mapa.json com o path= em outra posição e com ./, só com o código da patente",
                   "aprovado": not c.reprova(), "docket_tolerado": 0})
    c = json_files({"patent_id": pid, "slug": slug, "files": [{"name": "fonte_a.py", "sha256": "0" * 64, "bytes": 1}],
                    "outros": {"files": {"a": 1}}}, nome="api/patents/x/code/file__q_sint.txt")
    limpos.append({"descricao": "conteúdo exportado com files de nomes e files que não é lista (não é o retrato) não reprova",
                   "aprovado": not c.reprova(), "docket_tolerado": 0})
    c = rodar_bytes(_manifesto_sintetico(final_limpo, real, slug), "api/patents/x/code/file__q_man.txt", estrutura=True, ctx_=mini_nucleo())
    limpos.append({"descricao": "manifesto de topo com o docket no files[]: as regras do manifesto, não as do retrato",
                   "aprovado": not c.reprova() and c.classes.get("manifesto_par_ok", 0) == 1, "docket_tolerado": 0})
    return resultados, limpos


def textwrap_76(s):
    return [s[i:i + 76] for i in range(0, len(s), 76)]


def gzip_bytes(b):
    import gzip
    return gzip.compress(b, mtime=0)


def _tem_py7zr():
    try:
        import py7zr  # noqa: F401
        return True
    except ImportError:
        return False


# ── o relatório e a saída ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def _gravar(p, obj):
    p = Path(p)
    tmp = p.with_name(p.name + ".tmp_%d" % os.getpid())
    dados = json.dumps(obj, ensure_ascii=False, indent=1).encode("utf-8")
    with open(tmp, "wb") as f:
        f.write(dados)
    if tmp.stat().st_size != len(dados):
        raise OSError("relatório truncado")
    os.replace(tmp, p)


def _nome_alvo(modo, alvo):
    if modo == "autoteste":
        return "casos"
    p = Path(alvo)
    base = p.parent.name if modo == "um.acom" else p.name
    return re.sub(r"[^A-Za-z0-9._-]", "_", base or "alvo")


def _lista_da_arvore(pares, ctx):
    """A lista caminho:sha256 para o relatório: o nome do acompanhamento, ou com o convite, só contado (o resumo usa os nomes reais)."""
    aux = Cont("A.")
    out = []
    for c, s in sorted(pares):
        out.append({"caminho": _rotulo_seguro(c, ctx, aux, "arquivo protegido") if ctx is not None else c, "sha256": s})
    return out


def _completar_relatorio(rel, modo, alvo, ctx, cont, rc, t0):
    """A amarração do alvo (§1.4), as cargas, as exceções aplicadas, as contagens e o stdout; devolve o exit."""
    if modo in ("um.acom", "preparo"):
        rel["alvo_sha256"] = cont.alvo_sha256
    elif modo in ("arvore", "site", "arquivos") and cont.arvore:
        rel["alvo_sha256"] = resumo_da_arvore(cont.arvore)
        if modo in ("arvore", "site"):
            rel["arvore"] = {"n_arquivos": len(cont.arvore), "resumo_sha256": rel["alvo_sha256"], "arquivos": _lista_da_arvore(cont.arvore, ctx)}
    if modo in ("preparo", "arvore") and alvo:
        rel["alvo_head"] = _head_de(alvo)
    cargas = []
    for sx, rg in sorted(cont.cargas_xz.items()):
        cargas.append({"sha256_xz": sx, "aceita": rg.get("aceita", False),
                       "declarado_ok": rg.get("copias", 0) > 0 and rg.get("copias_declaradas", 0) == rg.get("copias", 0),
                       "aberta_uma_vez": rg.get("aberta_uma_vez", False), "copias": rg.get("copias", 0), "deduplicadas": rg.get("deduplicadas", 0),
                       "fora_da_regra": rg.get("fora_da_regra", 0), "membros": rg.get("membros"), "por_indice": rg.get("por_indice"),
                       "classes": rg.get("classes", {}), "classes_que_reprovam": rg.get("classes_que_reprovam", {}),
                       "excecao_isenta": rg.get("excecao_isenta", []), "copias_com_excecao": rg.get("copias_com_excecao", 0)})
    exc_aplic = [{"repo": k[0], "caminho": k[1], "sha256": k[2], "classe": k[3], "ocorrencias": n} for k, n in sorted(cont.excecoes_aplicadas.items())]
    por_classe = Counter()
    for k, n in cont.excecoes_aplicadas.items():
        por_classe[k[3]] += n
    rel.update({"exit": rc, "aprovado": rc == APROVADO, "segundos": round(time.time() - t0, 1),
                "classes_que_reprovam": dict(sorted(cont.reprova().items())), "informativas": dict(sorted(cont.informa().items())),
                "objetos_com_ocorrencia": dict(sorted(cont.objetos.items())), "objetos_examinados": cont.n_objetos,
                "profundidade_maxima": cont.prof_max,
                "por_patente": {k: dict(sorted(v.items())) for k, v in sorted(cont.por_patente.items())},
                "por_membro": {k: dict(sorted(v.items())) for k, v in sorted(cont.por_membro.items())
                               if any(x in REPROVAM for x in v)} if len(cont.por_membro) <= 5000 else
                              {"(muitos)": "%d objetos; ver por_patente" % len(cont.por_membro)},
                "membros_fora_da_lista": cont.fora_da_lista[:2000], "membros_fora_da_tabela": cont.fora_da_tabela[:2000],
                "blocos_opacos": cont.opacos, "c4": cont.c4[:2000], "falhas_de_leitura": cont.falhas[:2000],
                "cargas": cargas, "excecoes_aplicadas": exc_aplic, "excecoes_aplicadas_por_classe": dict(sorted(por_classe.items())),
                "excecoes_com_sha256_diferente": [{"repo": a, "caminho": b} for a, b in sorted(cont.excecoes_sha_diferente)],
                "retirados_por_item": {k: dict(sorted(v.items())) for k, v in sorted(cont.retirados_por_item.items())},
                "descricao_das_classes": dict(REPROVAM, **INFORMATIVAS),
                "limites": ["PDF: bytes crus e fluxos Flate fora das imagens, com teto de %d MB por PDF (estourar reprova; o fluxo que não se lê "
                            "reprova); dentro de pacote e nos modos site e arquivos, também o texto do pypdf (obrigatório nesses dois modos); "
                            "texto em fonte CID não é lido" % (TETO_PDF // 2 ** 20),
                            "7z só com py7zr; rar não abre (reprova)",
                            "teto de %d MB descomprimidos por objeto de topo e profundidade %d; a carga aceita do um.py, %d MB, aberta uma vez"
                            % (TETO // 2 ** 20, PROF_MAX, TETO_CARGA // 2 ** 20),
                            "R2_LITERAL = %s: o bloco que decodifica em texto (critério estrito) %s" % (
                                R2_LITERAL, "reprova como opaco, e é lido" if R2_LITERAL else "é lido com todas as classes e não reprova por si"),
                            "o docket é tolerado %s (TOLERANCIA_POR_SHA = %s)" % (
                                "por sha256 (o mesmo conteúdo, onde estiver)" if TOLERANCIA_POR_SHA else "só no próprio caminho", TOLERANCIA_POR_SHA),
                            "MIN_CASA %d e MIN_TERCEIROS %d, medidos nas listas reais em 26/11/2026" % (MIN_CASA, MIN_TERCEIROS),
                            "o marcador da casa só conta (CASA_REPROVA = %s); o de credencial reprova" % CASA_REPROVA,
                            "as exceções da lista privada isentam só %s, só no arquivo nomeado" % ", ".join(CLASSES_EXCETUAVEIS),
                            "o UTF-16 é texto com o BOM, ou sem BOM só com o padrão de NUL (mais de 40% de NUL numa paridade e menos "
                            "de 10% na outra), decidido antes do UTF-8 (P0c)",
                            "o retrato do site: o caminho normalizado antes das regras, a query da chave por parse_qs, e o files[] de "
                            "todo dict com a lista files (estrito só no code.json; o manifesto, com as regras dele) (P0c)",
                            "o UTF-16 que o padrão de NUL indica e que não se decodifica no modo estrito é bloco opaco, de qualquer "
                            "diversidade; o retrato pula só o manifesto completo, nunca o code.json de topo, e lê também o JSON de raiz "
                            "lista; os itens da lista dos retirados vão pelo id neutro, [item retirado_N] (P0d)",
                            "o backend da casa (cryptography) tem de importar em todo modo; regiao é só rótulo"]})
    if cont.classes:
        print("  objetos examinados: %d (profundidade máxima %d)" % (cont.n_objetos, cont.prof_max))
        print("  classes que reprovam: %s" % (dict(sorted(cont.reprova().items())) or "nenhuma"))
        print("  informativas: %s" % (dict(sorted(cont.informa().items())) or "nenhuma"))
        for pat, v in sorted(cont.por_patente.items()):
            rr = {k: n for k, n in sorted(v.items()) if k in REPROVAM}
            if rr:
                print("    %s: %s" % (pat, rr))
        for x in cont.fora_da_lista[:50]:
            print("    fora da lista: %s" % x)
        for x in cont.fora_da_tabela[:50]:
            print("    fora da tabela: %s" % x)
    for cg in cargas:
        print("  carga %s: aceita %s, declarada %s, aberta uma vez %s, cópias %d, deduplicadas %d, membros %s | dentro, as que reprovam: %s" % (
            cg["sha256_xz"][:16], cg["aceita"], cg["declarado_ok"], cg["aberta_uma_vez"], cg["copias"], cg["deduplicadas"], cg["membros"],
            cg["classes_que_reprovam"] or "nenhuma"))
    if exc_aplic:
        print("  exceções aplicadas: %s em %d arquivo(s)" % (dict(sorted(por_classe.items())), len({(x["repo"], x["caminho"]) for x in exc_aplic})))
    if cont.retirados_por_item:
        # AO LADO (27/11/2026, P0d; ordem da gerência c1): o rótulo [item retirado_N], e um id fora do padrão neutro nunca sai (o
        # relatório, retirados_por_item, segue com as mesmas chaves, que já são os ids públicos). Era:
        #   print("  retirados por item: %s" % {k: dict(sorted(v.items())) for k, v in sorted(cont.retirados_por_item.items())})
        print("  retirados por item: %s" % "; ".join("%s %s" % (_rotulo_item(k), dict(sorted(v.items())))
                                                    for k, v in sorted(cont.retirados_por_item.items())))
    if cont.falhas:
        print("  falhas de leitura: %d" % len(cont.falhas))
    return rc


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    opts, pos, i = {}, [], 0
    while i < len(argv):
        a = argv[i]
        if a in ("--nucleo", "--retirados", "--marcadores", "--terceiros", "--relatorio-em"):
            if i + 1 >= len(argv):
                print("uso: falta o valor de %s" % a)
                return FALHA
            opts[a[2:]] = argv[i + 1]
            i += 2
            continue
        pos.append(a)
        i += 1
    modos = {"autoteste": 0, "um.acom": 1, "preparo": 1, "arvore": 1, "site": 1, "arquivos": 1}
    if not pos or pos[0] not in modos or len(pos) < 1 + modos[pos[0]] or (pos[0] != "arvore" and len(pos) > 1 + modos[pos[0]]) \
            or (pos[0] == "arvore" and len(pos) > 3) or (pos[0] == "arvore" and len(pos) == 3 and pos[2] != "regiao"):
        print(__doc__.split("\n\n")[1] if "\n\n" in __doc__ else __doc__)
        return FALHA
    modo = pos[0]
    alvo = pos[1] if len(pos) > 1 else ""
    regiao = modo == "arvore" and len(pos) == 3          # (I1.12 b) só rótulo no relatório: não muda nenhuma regra
    t0 = time.time()
    alvo_abs = str(Path(alvo).resolve()) if alvo else ""
    rel = {"schema": "iald.central_publica.conferencia_por_dentro/v1", "modo": modo, "alvo": alvo, "alvo_abs": alvo_abs, "alvo_sha256": None,
           "regiao": regiao, "quando": time.strftime("%Y-%m-%dT%H:%M:%S"), "conferidor": str(Path(__file__).resolve()),
           "conferidor_sha256": _sha(Path(__file__).read_bytes()), "aprovado": False, "exit": FALHA}
    destino = Path(opts.get("relatorio-em") or W) / ("varredura_conferencia_por_dentro_%s_%s.json" % (modo, _nome_alvo(modo, alvo)))
    print("conferir_por_dentro %s %s" % (modo, alvo))
    # AO LADO (27/11/2026, P0b; §1.4 e achados I1.11 e CRITICO.3): nunca fica de pé o relatório de uma rodada anterior com o mesmo nome:
    # antes de tudo, o relatório desta rodada é gravado com aprovado false (e regravado no fim, com o resultado)
    try:
        _gravar(destino, dict(rel, estado="em_andamento"))
    except OSError as ex:
        print("  o relatório preliminar não foi gravado (%s): PARAR" % type(ex).__name__)
        return FALHA
    cont = Cont()
    rc = APROVADO
    ctx = None
    try:
        if modo in ("site", "arquivos"):
            try:
                import pypdf  # noqa: F401
            except ImportError:
                raise FalhaLeitura("pypdf ausente: nos modos site e arquivos o texto dos PDF tem de ser lido (I1.1)")
        pre = {"modo": modo, "exige_pypdf": modo in ("site", "arquivos"),
               "repo": "site" if modo == "site" else (Path(alvo).resolve().name if alvo and modo != "um.acom" else "")}
        ctx = Ctx(opts.get("retirados"), opts.get("marcadores"), opts.get("terceiros"), opts.get("nucleo"), precisa_t2=True, pre=pre)
        rel["listas"] = ctx.resumo()
        r = ctx.resumo()
        print("  listas: retirados %s (%d itens, %d sha, %d códigos) | decisão: %d FINAL publicados | marcadores: credencial %d, casa %d | "
              "terceiros %d | exceções %d | pacotes de julho no HEAD do núcleo %d | carga aceita: %s (%d cópias declaram, %d valores)%s" % (
                  r["retirados_sha256"][:16], r["retirados_itens"], r["retirados_sha"], r["codigos_do_convite"], r["finals_publicados"],
                  r["marcadores_credencial"], r["marcadores_casa"], r["terceiros"], r["excecoes_conferidor"],
                  r["bundles_soltos_no_head_do_nucleo"], (r["cargas_aceitas"]["aceito"] or "nenhuma")[:16],
                  r["cargas_aceitas"]["copias_que_declaram"], r["cargas_aceitas"]["valores_distintos"],
                  " | ATENÇÃO: LISTAS DE TESTE" if ctx.teste else ""))
        casos, limpos = autoteste(ctx)
        rel["autoteste"] = {"casos": casos, "limpos": limpos}
        n_ok = sum(1 for x in casos if x["recusado"])
        l_ok = sum(1 for x in limpos if x["aprovado"])
        print("  autoteste: %d de %d casos plantados recusados; %d de %d pacotes limpos aprovados" % (n_ok, len(casos), l_ok, len(limpos)))
        if n_ok != len(casos) or l_ok != len(limpos):
            for x in casos:
                if not x["recusado"]:
                    print("    PASSOU (cego): caso %d — %s" % (x["caso"], x["descricao"]))
            for x in limpos:
                if not x["aprovado"]:
                    print("    NÃO APROVOU (cego): %s" % x["descricao"])
            raise Cego("o autoteste falhou")
        if modo == "um.acom":
            rel["membros"] = modo_um_acom(alvo, ctx, cont)
        elif modo == "preparo":
            rel["arquivos"] = modo_preparo(alvo, ctx, cont)
        elif modo in ("arvore", "site", "arquivos"):
            if not Path(alvo).is_dir():
                raise FalhaLeitura("pasta ausente: %s" % alvo)
            if modo == "site":
                # (I1.3 e I1.14 d) o retrato do site é lido pelo api/_mapa.json, e o um.acom da pasta tem de existir e abrir
                for falta in ("api/_mapa.json", "um.acom"):
                    if not (Path(alvo) / falta).is_file():
                        raise FalhaLeitura("o site não tem %s" % falta)
            args_ctx = (opts.get("retirados"), opts.get("marcadores"), opts.get("terceiros"), opts.get("nucleo"))
            if modo == "arvore":
                rel["arquivos"] = modo_arvore(alvo, ctx, cont, args_ctx=args_ctx)
            else:
                rel["arquivos"] = modo_arvore(alvo, ctx, cont, estrutura=True, escopo="completo", args_ctx=args_ctx)
        _abrir_cargas(ctx, cont)
        if cont.cego:
            raise Cego("um trabalhador ficou cego (%s)" % cont.cego)
        if cont.falhas:
            rc = FALHA
        elif cont.reprova():
            rc = REPROVADO
        if ctx.teste and rc == APROVADO and modo != "autoteste":
            rc = CEGO
            rel["nota"] = "listas de teste: o conferidor não aprova alvo real"
    except Cego as ex:
        rc = CEGO
        rel["cego"] = str(ex)
        print("  CEGO: %s" % ex)
    except FalhaLeitura as ex:
        rc = _pior(rc, FALHA)
        rel["falha"] = str(ex)
        print("  FALHA DE LEITURA: %s" % ex)
    except Exception as ex:  # noqa: BLE001 — §1.4: qualquer exceção não prevista vira FALHA, com relatório (o tipo, sem a mensagem)
        rc = _pior(rc, FALHA)
        rel["erro"] = type(ex).__name__
        if isinstance(ex, Parar):
            rel["erro_rotulo"] = str(ex)
        print("  FALHA (exceção não prevista): %s" % type(ex).__name__)
    try:
        rc = _completar_relatorio(rel, modo, alvo, ctx, cont, rc, t0)
    except Exception as ex:  # noqa: BLE001 — §1.4: nem a montagem do relatório sai sem relatório
        rc = _pior(rc, FALHA)
        rel.update({"exit": rc, "aprovado": False, "erro": type(ex).__name__})
        print("  FALHA (exceção não prevista ao montar o relatório): %s" % type(ex).__name__)
    try:
        _gravar(destino, rel)
    except OSError as ex:
        print("  o relatório não foi gravado (%s)" % type(ex).__name__)
        rc = _pior(rc, FALHA)
    print("  %s (exit %d) | relatório: %s" % ({0: "APROVADO", 1: "REPROVADO", 2: "CEGO", 3: "FALHA"}[rc], rc, destino))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
