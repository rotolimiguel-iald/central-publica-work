# -*- coding: utf-8 -*-
"""CONFERÊNCIA INDEPENDENTE dos preparos públicos (22/10/2026) — quem constrói não é quem aprova: este script NÃO importa a guarda nem a
máscara; reimplementa as checagens e varre o que foi PREPARADO (o que iria ao GitHub). Reprova (exit 1) se achar: pasta de estado/perfil/
login/segredo/sessão; artefato de navegador; credencial; CPF/RG/telefone/e-mail pessoal sem máscara; PDF ou compactado com dado pessoal
forte; nas regiões, PDF de terceiro ou imagem que não é figura de rito; arquivo acima de 95 MB; arquivo fora do índice ou índice sem
arquivo. Relatório: conferencia_<preparo>.json (contagens e caminhos; nunca o valor achado).
AO LADO (26/11/2026, claude-site-custodia, C18 v415): reprova também o acompanhamento interno das patentes (as pastas andamentos, notes e
notas de cada patente: no caminho, no nome de membro de compactado e citado no texto, com qualquer separador e sem depender do número do
pedido), o convite do TestFlight sem máscara (a URL, a barra escapada do JSON e a URL codificada) e o código dele fora da URL, as pastas
de sobras e o que foi retirado do ar por decisão do operador (prefixos, caminhos e sha256 da lista privada RETIRADOS_DO_AR.json, que tem
de existir e estar no formato; senão o conferidor está cego e PARA com exit 2). Dentro dos compactados valem também os terceiros e o
acervo do Escritório, e o bloco base64 de ZIP dentro de um membro é aberto. O índice inteiro, com as referências, passa pelas regras de
caminho. O relatório nunca traz o valor achado nem o nome de arquivo ou de membro do acompanhamento (esses só se contam).
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b): (1) a LISTA PRIVADA DE EXCEÇÕES por arquivo, EXCECOES_CONFERIDOR.json (decisão
2 da gerência c1): a exceção vale só quando batem o preparo (o nome da pasta; sem índice, o site), o caminho e o sha256 dos bytes lidos, e
isenta só as classes nomeadas, nunca o arquivo inteiro: caminho_acompanhamento isenta a regra do caminho citado; cnj, o número de processo
dentro da regra do Escritório (o resto da regra continua valendo); bloco_opaco é só do conferidor por dentro. O relatório conta o tolerado
por sha e nomeia as exceções aplicadas. Lista ausente vale como vazia; presente e fora do esquema, o conferidor está cego (exit 2). (2) Os
padrões do convite, do caminho citado e do nome de membro são os canônicos, os mesmos do conferidor por dentro e da máscara. (3) A lista dos
retirados é lida item a item, sem nome fixo (os três itens de hoje continuam obrigatórios, um a mais é aceito, e o código do convite vem só
do item convite_testflight); o rótulo da regra leva o id do item. (4) O UTF-16 sem BOM é decodificado quando os bytes o indicam (NUL de um
lado só e 90% ou mais de unidades imprimíveis), sem deixar de ler o UTF-8. (5) Sem a lista local de terceiros, o conferidor está cego
(exit 2). As checagens das listas não usam assert, que some com python -O. O relatório se chama varredura_conferencia_<preparo>.json.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; ordem da gerência c1): a lista dos retirados traz os ids NEUTROS. Os exigidos são
retirado_1, retirado_2 e convite_testflight; sem um deles, o conferidor está cego e PARA (exit 2) com «a lista privada não traz os ids
neutros: regerar (P2, passo 1)». so_no_privado, retirado_3 e qualquer outro item vêm pelo leitor genérico. O rótulo da regra é [item
retirado_N]; um id fora do padrão neutro só aparece pela posição (item_nao_neutro_<n>), e o campo nome_privado da lista nunca é lido:
ferramenta pública não nomeia item retirado.
Exits: 0 aprovado; 1 reprovado; 2 conferidor cego.
Uso: C:\\Python314\\python.exe conferir_preparos.py <pasta_do_preparo> [regiao]"""
import base64, binascii, hashlib, io, json, os, re, sys, zipfile
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
import logging
logging.disable(logging.CRITICAL)
from pypdf import PdfReader

D = Path(sys.argv[1])
REGIAO = len(sys.argv) > 2 and sys.argv[2] == "regiao"


class _Cego(Exception):
    """(27/11/2026, C18 v415, P0b; achado I5.2) uma checagem de lista privada falhou: o conferidor está cego (exit 2)."""


def _exige(cond, rotulo):
    """(27/11/2026, C18 v415, P0b; achado I5.2) a checagem que o assert fazia, sem sumir com python -O (nem com PYTHONOPTIMIZE): a falha
    levanta _Cego com um rótulo fixo, que nunca traz valor da lista."""
    if not cond:
        raise _Cego(rotulo)


# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era sem as pastas de sobras, que nunca são públicas (ficam fora inteiras, em
# qualquer nível). Continua UMA atribuição só: a mescla (mesclar_incremento.py) a lê por AST e passa a excluir também. Era:
# PASTA_PROIBIDA = re.compile(r"(?i)^(state|secrets?|profiles?|login|logins|credentials?|cookies?|session_requests?|sessions|memoria_iald|"
#                             r"fontes_externas|vendor|intermediates|leveldb|local storage|indexeddb|kimi-runs)$")
PASTA_PROIBIDA = re.compile(r"(?i)^(state|secrets?|profiles?|login|logins|credentials?|cookies?|session_requests?|sessions|memoria_iald|"
                            r"fontes_externas|vendor|intermediates|leveldb|local storage|indexeddb|kimi-runs|sobras(_[^/]*)?)$")
NAVEGADOR = re.compile(r"(?i)^(cookies|login data|web data|local state|history|preferences|network persistent state|current session|"
                       r"last session|.*\.ldb)$")
TOKENS = re.compile(r"(gh[posu]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-ant-[A-Za-z0-9_-]{20,}|sk-proj-[A-Za-z0-9_-]{20,}|"
                    r"\bsk-[A-Za-z0-9]{32,}|\bhf_[A-Za-z0-9]{30,}|\bAKIA[0-9A-Z]{16}\b|\bAIza[0-9A-Za-z_-]{35}|xox[baprs]-[A-Za-z0-9-]{10,}|"
                    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|eyJ[A-Za-z0-9_-]{20,}\.eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,})")
ATRIB = re.compile(r"(?i)(password|passwd|senha|secret|api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret|bearer|"
                   r"authorization|cookie)[\"']?\s*[:=]\s*[\"']([^\"'\s]{12,})[\"']")
FALSO = re.compile(r"(?i)(errada|fake|synthetic|canary|not_a_secret|example|exemplo|placeholder|changeme|dummy|<|\$\{|x{6,}|\*{6,}|"
                   r"dado pessoal removido|redacted|test|teste|__Host-|__Secure-|_session\b|\.(?:txt|json|md|py|yaml)$|(?-i:^[A-Z0-9_]+$)|_only$|DO_NOT|(?-i:^[0-9a-f]{40,64}$))")   # (nome de cookie não é valor)
# (22/10/2026) o ACERVO DO ESCRITÓRIO (PJ separada): caminho para dentro dele, audiência realizada, número de processo CNJ
ESCRIT = re.compile(r"(?i)[A-Z]:(?:\\\\|\\|/){1,2}Escrit[oó]rio(?:\\\\|\\|/){1,2}(?!(?:CLAUDE|INSTRUCOES)\.md\b)[^\\/\s\"'`|*<>]+(?:\\\\|\\|/)|"
                    r"audi[eê]ncias?\s+realizad|\b\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}\b|"
                    r"\b(?:AREsp|REsp|AgInt|AgRg|RHC|RMS|EDcl)[ _.nº]{0,4}\d{5,7}\b|agravo[ _]interno|\bfilesSTJ\b")
CPF = re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|(?i:\bCPF\b[^\n\d]{0,12}\d{11}\b)")
# (22/10/2026) RG com rótulo de documento e no formato real — na TGL «RG» é Relatividade Geral e «identidade» é termo central
RG = re.compile(r"(?i)(\bRG\b|\bR\.G\.|registro geral|(?:carteira|c[ée]dula|documento) de identidade|identidade\s*(?:n\.?\s?[º°]|n[úu]m))"
                r"[\s:.\-nº°]{0,6}\d{1,2}(?:\.\d{3}\.\d{3}|\d{5,6})(?:-[\dXx])?(?![\d.])")
FONE = re.compile(r"(?i)\b(tel|fone|cel|whats|whatsapp|telefone|celular)\b[^\n\d]{0,12}(\+?55\s?)?\(?\d{2}\)?\s?9?\d{4}[-\s]?\d{4}|"
                  r"\+55\s?\(?\d{2}\)?\s?9?\d{4}-?\d{4}|\(\d{2}\)\s?9\d{4}-?\d{4}|\(0\d{2,3}\)\s?\d{4,5}-\d{4}\b")   # (22/10: DDD com zero)
ENDERECO = re.compile(r"(?i)\bCEP\b[^\d]{0,6}\d{2}\.?\d{3}-?\d{3}\b|\b(?:Qd|Quadra)\.?\s*\d+[^\n]{0,30}?\b(?:Lt|Lote)\.?\s*\d+|"
                      r"(data de nascimento|nascid[oa] em)\s*[:\-]?\s*\d{1,2}[/.\-]\d{1,2}[/.\-]\d{2,4}")
EMAIL_PESSOAL = re.compile(r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]++@(hotmail|gmail|icloud|outlook|yahoo|live|uol|bol|terra|msn|me|protonmail|"
                           r"rmiguel\.adv)\.[a-z.]{2,6}", re.I)   # possessiva: linear em trechos longos sem @
CASA = re.compile(r"(?i)(rotoli|\biald\b|luminodin|\bTGL\b|um\.py|haja luz|matplotlib)")
# (22/10/2026) identificadores de pessoas privadas (lista LOCAL ~/.iald_privado/terceiros_privados.json; nunca no código publicado)
_TPP = Path.home() / ".iald_privado" / "terceiros_privados.json"
TERC = (re.compile(r"(?i)(?<![A-Za-zÀ-ú])(?:" + "|".join(json.loads(_TPP.read_text(encoding="utf-8"))["nomes"]) + r")(?![A-Za-zÀ-ú])")
        if _TPP.is_file() else None)
TXT_EXT = {".py", ".lean", ".md", ".json", ".jsonl", ".txt", ".tex", ".csv", ".tsv", ".toml", ".yaml", ".yml", ".js", ".mjs", ".ts", ".tsx",
           ".jsx", ".html", ".css", ".ipynb", ".sh", ".ps1", ".bat", ".cfg", ".ini", ".sql", ".bib", ".sty", ".cls", ".xml", ".svg", ".dat",
           ".log", ".out", ".diff", ".patch", ".spec", ".gitignore", ".gitattributes", ".example", ".r", ".jl", ".c", ".h", ".cpp", ".rs"}
# AO LADO (26/11/2026, claude-site-custodia, C18 v415; condições da gerência c1): o ACOMPANHAMENTO INTERNO das patentes (as pastas
# andamentos, notes e notas dentro de cada patente) nunca é público, e o padrão NÃO depende do número do pedido (os pedidos têm 12
# dígitos; um padrão com o número casava zero num caminho real). Sobre o caminho, com a barra de separador: INTERNO_CAMINHO; sobre o
# nome de membro de compactado, também a pasta andamentos em qualquer nível: INTERNO_MEMBRO; no texto, com qualquer separador (a barra,
# a barra invertida, a dupla do JSON e a barra escapada do JSON): INTERNO_TEXTO. O CONVITE do TestFlight nas três formas (a URL, a
# barra escapada do JSON e a URL codificada), com ou sem esquema: TF_CONVITE. As versões *_ERE são as mesmas regras na sintaxe POSIX,
# para o git grep da árvore inteira em conferir_delta.py (rodado com -i). Nenhuma delas casa com a própria fonte.
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.1 do brief do P0b, achados CRITICO.4 e I5.8): UM padrão só nas três peças
# que o usam (o conferidor por dentro, este e a máscara). O convite: o separador é qualquer número de barras invertidas seguido da barra,
# ou a barra codificada uma ou duas vezes (%2F, %252F), e o esquema opcional entra no casamento (também com os dois-pontos codificados). O
# caminho citado: o separador é uma ou mais barras ou barras invertidas, ou a barra codificada; a pasta não aceita glob (nem * nem ?) nem
# o sinal de por cento. O nome de membro de compactado e de entrada de diretório (com a barra invertida trocada pela barra antes): também a
# pasta de uma patente no primeiro nível, o leiaute do um.acom e o do zip montado a partir da pasta das patentes. O INTERNO_CAMINHO, sobre
# o caminho no índice e na árvore, fica como estava. Cada padrão é UMA atribuição com UMA cadeia literal, sem nome auxiliar, para quem o
# lê por AST. Eram:
# INTERNO_MEMBRO = re.compile(r"(?i)(?:^|/)andamentos/|(?:^|/)patents/[^/]+/(?:notes|notas)/")
# INTERNO_TEXTO = re.compile(r'(?i)patents[\\/]+[^\\/\r\n<>:"|?*]+[\\/]+(?:andamentos|notes|notas)[\\/]')
# TF_CONVITE = re.compile(r"(?i)testflight\.apple\.com(?:\\*/|%(?:25)?2F)join(?:\\*/|%(?:25)?2F)[A-Za-z0-9]+")
# INTERNO_TEXTO_ERE = r'patents[\\/]+[^\\/<>:"|?*]+[\\/]+(andamentos|notes|notas)[\\/]'
INTERNO_CAMINHO = re.compile(r"(?i)(?:^|/)patents/[^/]+/(?:andamentos|notes|notas)/")
INTERNO_MEMBRO = re.compile(r"(?i)(?:^|/)andamentos/|(?:^|/)patents/[^/]+/(?:notes|notas)/|^[^/]+/(?:notes|notas)/")
INTERNO_TEXTO = re.compile(r"(?i)patents(?:[\\/]+|%(?:25)?2[Ff])[^\\/\r\n<>:\"|?*%]{1,200}(?:[\\/]+|%(?:25)?2[Ff])(?:andamentos|notes|notas)"
                           r"(?:[\\/]+|%(?:25)?2[Ff])")
TF_CONVITE = re.compile(r"(?i)(?:https?(?::|%(?:25)?3[Aa])(?:\\*/|%(?:25)?2[Ff])(?:\\*/|%(?:25)?2[Ff]))?testflight\.apple\.com"
                        r"(?:\\*/|%(?:25)?2[Ff])join(?:\\*/|%(?:25)?2[Ff])[A-Za-z0-9]+")
INTERNO_TEXTO_ERE = r'patents([\\/]+|%(25)?2f)[^\\/<>:"|?*%]+([\\/]+|%(25)?2f)(andamentos|notes|notas)([\\/]|%(25)?2f)'
TF_CONVITE_ERE = r"testflight\.apple\.com([\\]*/|%(25)?2f)join([\\]*/|%(25)?2f)[a-z0-9]"
# a lista PRIVADA do que não se publica (fora de toda árvore que a cadeia publica; montada pela custódia); lida adiante, com assert
RETIRADOS_DO_AR = Path(r"C:\IALD\Central_publica\_nao_publicar\RETIRADOS_DO_AR.json")
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 2 da gerência c1, §1.2 do brief do P0b, achados I5.3 e CRITICO.4): a
# LISTA PRIVADA DE EXCEÇÕES por arquivo (fora de toda árvore que a cadeia publica; montada pela custódia), lida adiante, sem assert; e o
# que cada classe dela isenta AQUI (os nomes são os do conferidor por dentro)
EXCECOES_CONFERIDOR = Path(r"C:\IALD\Central_publica\_nao_publicar\EXCECOES_CONFERIDOR.json")
_CLASSES_EXCECAO = {"caminho_acompanhamento": "a regra do caminho do acompanhamento interno citado (no texto, no PDF, nos membros e no git grep)",
                    "cnj": "o número de processo CNJ dentro da regra do acervo do Escritório (as outras alternativas da regra continuam valendo)",
                    "bloco_opaco": "nada aqui (a classe é do conferidor por dentro)"}
_CNJ = re.compile(r"\b\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}\b")   # a alternativa do CNJ dentro do ESCRIT, para a classe cnj
achados = defaultdict(list)
cont = Counter()
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b): o tolerado por sha (por classe, o número de arquivos que a lista privada de
# exceções isentou), as exceções aplicadas ((classe, preparo, caminho, sha256) -> ocorrências) e as classes isentas do arquivo que está
# sendo lido, com a chave dele (preparo, caminho, sha256)
cont_tol = Counter()
_exc_aplicadas = {}
_ISENTAS, _ISENTO_EM = frozenset(), None
# (27/11/2026, C18 v415, P0b; achado I5.4) o conferir_delta.py liga: o relatório deste trecho é parcial e nunca diz aprovado
_PARCIAL = False


def marca(cat, rel):
    cont[cat] += 1
    if len(achados[cat]) < 200:
        # AO LADO (26/11/2026, claude-site-custodia, C18 v415): era achados[cat].append(rel). O nome de arquivo ou de membro do
        # acompanhamento interno só se conta: na amostra, do trecho que o nomeia em diante, o caminho vira um marcador
        achados[cat].append(_anon(rel))


def _e_acompanhamento(c):
    """(26/11/2026, C18 v415) o caminho, ou o trecho de caminho, é do acompanhamento interno de uma patente, por qualquer das três
    regras (a união: o que a amostra esconde é sempre também reprovado pela regra do caminho)."""
    return bool(INTERNO_CAMINHO.search(c) or INTERNO_MEMBRO.search(c) or INTERNO_TEXTO.search(c))


def _anon(rel):
    """(26/11/2026, C18 v415) o caminho para o relatório: o trecho (entre os "!") que nomeia o acompanhamento interno, e o que vem
    depois dele (os membros aninhados), vira "<acompanhamento interno>"; o convite e o código dele, se estiverem no próprio caminho,
    viram marcadores (o código nunca vai ao relatório); o resto fica como está."""
    ps = rel.split("!")
    for i, x in enumerate(ps):
        if _e_acompanhamento(x):
            ps = ps[:i] + ["<acompanhamento interno>"]
            break
    return _RET_COD.sub("<código do convite>", TF_CONVITE.sub("<convite do TestFlight>", "!".join(ps)))


def texto_pdf(b):
    try:
        r = PdfReader(io.BytesIO(b))
        return " ".join((pg.extract_text() or "") for pg in r.pages) + " " + " ".join(str(v) for v in (r.metadata or {}).values())
    except Exception:
        return None


def _sem_b64_zip(t):
    """O texto sem os blocos base64 longos que decodificam para ZIP (PK): esses são varridos por dentro por varrer_zip (05/11/2026)."""
    if len(t) < 1000:
        return t

    def _tira(m):
        try:
            bb = base64.b64decode(m.group(0) + "=" * (-len(m.group(0)) % 4))
        except (binascii.Error, ValueError):
            return m.group(0)
        return " " if bb[:2] == b"PK" else m.group(0)
    return re.sub(r"[A-Za-z0-9+/]{1000,}={0,2}", _tira, t)


def pii_forte(t):
    return bool(CPF.search(t) or RG.search(t) or FONE.search(t) or ENDERECO.search(t))


# valores que o OPERADOR declarou não serem credencial (por sha256 do valor, sem repetir o literal): a frase do autoteste do ACOM Crypto
# (acom_crypto_auth.py, _selftest) — «É diferente — publique», resposta do operador em 22/10/2026 à pergunta se era a frase-chave de acesso
# (02/11/2026, custódia v405) rótulo de fluxo do Codex, sem segredo: chave authorization em filmes_v7_20261024/adendo_h_v404 (MEDIA_GO.json, release_media.py); valor lido e aceito pela gerência c1, não pelo operador
APROVADOS = {"c521b24d2889ff6204f5c7b1c76a9524306dc2cdba8cd807c6cd64a69b72d8ab", "d1e00e0d2979f7f78e31b374bb718939733768bc9480b6d9b5ce96a634b4d9e1"}


def cred(t):
    if TOKENS.search(t):
        return True
    # (o rótulo falso se lê no VALOR também: nome de arquivo, constante em maiúsculas, «…_only», «DO_NOT_…»)
    return any(not (FALSO.search(m.group(0)) or FALSO.search(m.group(2))) and hashlib.sha256(m.group(2).encode()).hexdigest() not in APROVADOS
               for m in ATRIB.finditer(t))


def _utf16_sem_bom(b):
    """(27/11/2026, C18 v415, P0b; achado I5.5, com a heurística da §2 A.1 do brief do P0b) o texto em UTF-16 SEM BOM, ou None. Pede NUL de
    um lado só no primeiro MB (nas posições ímpares, LE; nas pares, BE; o outro lado com até 1% das unidades em NUL e com menos de um
    quarto dos NUL do primeiro) e a decodificação estrita em que 90% ou mais das unidades são imprimíveis (isprintable(), a tabulação, o CR
    ou o LF)."""
    a = b[:1 << 20]
    m = len(a) // 2
    if m < 2 or b"\x00" not in a:
        return None
    par, impar = a[0:2 * m:2].count(0), a[1:2 * m:2].count(0)
    for cod, com_nul, sem_nul in (("utf-16-le", impar, par), ("utf-16-be", par, impar)):
        if com_nul < 2 or sem_nul > m // 100 or com_nul < 4 * sem_nul:
            continue
        try:
            t = b[:len(b) - len(b) % 2].decode(cod)
        except UnicodeDecodeError:
            continue
        x = t[:65536]
        if x and sum(1 for ch in x if ch.isprintable() or ch in "\t\r\n") >= 0.9 * len(x):
            return t
    return None


def _texto(b):
    """(26/11/2026, C18 v415) o texto dos bytes: o UTF-16 com BOM é decodificado como UTF-16 antes dos padrões; o resto, UTF-8 com troca.
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I5.5): o UTF-16 sem BOM também, pela heurística de _utf16_sem_bom, e
    o UTF-8 com troca é lido junto (a leitura só soma: o que o UTF-8 achava continua achado). Era, sem BOM: b.decode("utf-8", "replace")."""
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return b.decode("utf-16", "replace")
    t8 = b.decode("utf-8", "replace")
    t16 = _utf16_sem_bom(b)
    return t8 if t16 is None else t16 + "\n" + t8


def _tolera(classe):
    """(27/11/2026, C18 v415, P0b; §1.2) a regra que a lista privada de exceções isenta no arquivo que está sendo lido: conta no tolerado
    por sha (um arquivo por classe) e guarda a exceção aplicada (classe, preparo, caminho, sha256), que vai ao relatório."""
    k = (classe,) + _ISENTO_EM
    if k not in _exc_aplicadas:
        cont_tol[classe] += 1
        _exc_aplicadas[k] = 0
    _exc_aplicadas[k] += 1


def _so_cnj(t):
    """(27/11/2026, C18 v415, P0b; §1.2) todo trecho que o ESCRIT acha no texto é número de processo CNJ (o que a classe cnj isenta)."""
    return all(_CNJ.fullmatch(m.group(0)) for m in ESCRIT.finditer(t))


def _ids_retirado(cl):
    """(27/11/2026, C18 v415, P0b; §1.3) os ids dos itens da lista privada que retiram este caminho (em minúsculas), por caminho exato ou
    por prefixo, em ordem; vazio se nenhum."""
    if cl not in _RET_CAM and not cl.startswith(_RET_PRE):
        return ()
    ids = set(_RET_CAM.get(cl, ()))
    for pfx in _RET_PRE:
        if cl.startswith(pfx):
            ids |= _RET_PRE_IDS[pfx]
    return tuple(sorted(ids))


def _rot_itens(ids):
    """(27/11/2026, C18 v415, P0b; §1.3) o id do item da lista privada (ou os ids) no rótulo da regra.
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; ordem da gerência c1): o id já é o neutro (ou item_nao_neutro_<n>, a posição
    na lista; ver _ler_retirados); qualquer outro vira «fora do padrão neutro»: o rótulo nunca nomeia item retirado. Ex.: [item retirado_1]."""
    return " [%s %s]" % ("item" if len(ids) == 1 else "itens", ", ".join(sorted(
        x if (_ID_NEUTRO.fullmatch(x) or re.fullmatch(r"item_nao_neutro_[0-9]{1,5}", x)) else "fora do padrão neutro" for x in ids)))


def _novas_no_caminho(c, rotulo, pre=""):
    """(26/11/2026, C18 v415) as regras novas sobre um caminho (c, com a barra de separador): o acompanhamento interno, o que foi
    retirado do ar por prefixo ou caminho da lista privada e o convite (ou o código dele) no próprio caminho. rotulo vai à amostra.
    AO LADO (27/11/2026, P0b; §1.3): o rótulo do retirado leva o id do item."""
    if _e_acompanhamento(c):
        marca(pre + "acompanhamento interno (andamentos, notes ou notas de patente)", rotulo)
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b): era
    # cl = c.lower()
    # if cl in _RET_CAM or cl.startswith(_RET_PRE):
    #     marca(pre + "retirado do ar por decisão do operador (prefixo ou caminho)", rotulo)
    ids = _ids_retirado(c.lower())
    if ids:
        marca(pre + "retirado do ar por decisão do operador (prefixo ou caminho)" + _rot_itens(ids), rotulo)
    if TF_CONVITE.search(c) or _RET_COD.search(c):
        marca(pre + "convite do TestFlight no caminho", rotulo)


def _novas_no_texto(t, rotulo, pre=""):
    """(26/11/2026, C18 v415) as regras novas de texto: o convite do TestFlight sem máscara, o código dele fora da URL (lido da lista
    privada) e o caminho do acompanhamento interno citado (com qualquer separador).
    AO LADO (27/11/2026, P0b; §1.2): o caminho citado, num arquivo que a lista privada de exceções isenta da classe caminho_acompanhamento
    (batem o preparo, o caminho e o sha256 dos bytes), conta no tolerado por sha em vez de reprovar; o convite e o código não têm exceção."""
    tf = TF_CONVITE.search(t)
    if tf:
        marca(pre + "convite do TestFlight sem máscara", rotulo)
    if _RET_COD.search(TF_CONVITE.sub(" ", t) if tf else t):
        marca(pre + "código do convite do TestFlight fora da URL", rotulo)
    if INTERNO_TEXTO.search(t):
        # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b): era marca(pre + "caminho do acompanhamento interno citado", rotulo)
        if "caminho_acompanhamento" in _ISENTAS:
            _tolera("caminho_acompanhamento")
        else:
            marca(pre + "caminho do acompanhamento interno citado", rotulo)


def varrer_zip(b, rel, prof=0):
    try:
        z = zipfile.ZipFile(io.BytesIO(b))
    except zipfile.BadZipFile:
        marca("compactado ilegível", rel); return
    for n in z.namelist():
        # AO LADO (26/11/2026, claude-site-custodia, C18 v415): o NOME de todo membro, o de pasta também, passa antes pelas regras de
        # caminho (o acompanhamento interno, o retirado do ar, o convite e o acervo do Escritório); a barra invertida vale como separador
        _novas_no_caminho(n.replace("\\", "/"), rel + "!" + n, "membro de compactado: ")
        if ESCRIT.search(n):
            marca("membro de compactado: toca o acervo do Escritório", rel + "!" + n)
        if n.endswith("/"):
            continue
        mb = z.read(n)
        # (26/11/2026, C18 v415) os bytes de um arquivo retirado do ar, dentro do pacote. AO LADO (27/11/2026, claude-site-custodia, C18
        # v415, P0b; §1.3): o rótulo leva o id do item. Era: if hashlib.sha256(mb).hexdigest() in _RET_SHA: marca(<o rótulo sem o id>, ...)
        _ids_mb = _RET_SHA.get(hashlib.sha256(mb).hexdigest())
        if _ids_mb:
            marca("membro de compactado: retirado do ar por decisão do operador (sha256)" + _rot_itens(_ids_mb), rel + "!" + n)
        if mb[:2] == b"PK" and prof < 3:
            varrer_zip(mb, rel + "!" + n, prof + 1); continue
        # AO LADO (26/11/2026, claude-site-custodia, C18 v415): era t = texto_pdf(mb) if mb[:4] == b"%PDF" else mb.decode("utf-8", "replace")
        # (o UTF-16 com BOM passa a ser decodificado antes dos padrões)
        t = texto_pdf(mb) if mb[:4] == b"%PDF" else _texto(mb)
        if t is None:
            marca("PDF ilegível dentro de compactado", rel + "!" + n); continue
        t = re.sub(r"<[^>]+>", "", t) if n.lower().endswith(".xml") else t
        if pii_forte(t) or EMAIL_PESSOAL.search(t):
            marca("compactado com dado pessoal", rel + "!" + n)
        if cred(t):
            marca("compactado com credencial", rel + "!" + n)
        # AO LADO (26/11/2026, claude-site-custodia, C18 v415; R3 da gerência c1: dentro dos pacotes valem todas as classes): os
        # terceiros, o acervo do Escritório e as regras novas de texto valem também dentro dos compactados; e o bloco base64 de ZIP
        # dentro de um membro (o bundle de julho dentro do FINAL) é aberto pelas mesmas regras, até a mesma profundidade
        if TERC is not None and TERC.search(t):
            marca("compactado com identificador de terceiro", rel + "!" + n)
        if ESCRIT.search(t):
            # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.2): a classe cnj da lista privada de exceções, no arquivo que
            # ela isenta, tolera só o número de processo. Era: marca("compactado que toca o acervo do Escritório", rel + "!" + n)
            if "cnj" in _ISENTAS and _so_cnj(t):
                _tolera("cnj")
            else:
                marca("compactado que toca o acervo do Escritório", rel + "!" + n)
        _novas_no_texto(t, rel + "!" + n, "compactado com ")
        if prof < 3 and len(t) >= 1000:
            for m in re.finditer(r"[A-Za-z0-9+/]{1000,}={0,2}", t):
                try:
                    bb = base64.b64decode(m.group(0) + "=" * (-len(m.group(0)) % 4))
                except (binascii.Error, ValueError):
                    continue
                if bb[:2] == b"PK":
                    varrer_zip(bb, rel + "!" + n + "!base64", prof + 1)


SEM_INDICE = not (D / "INDICE_PUBLICO.json").is_file()   # 22/10/2026: a pasta central/ do site não tem índice — só as checagens de conteúdo
idx = {"arquivos": []} if SEM_INDICE else json.loads((D / "INDICE_PUBLICO.json").read_text(encoding="utf-8"))
no_indice = {a["caminho"]: a for a in idx["arquivos"]}
vistos = set()
_RAIZ = "\\\\?\\" + str(D.resolve())
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): a LISTA PRIVADA do que não se publica (RETIRADOS_DO_AR.json), lida com assert: os
# prefixos, os caminhos e os sha256 retirados do ar por decisão do operador e o código do convite do TestFlight, de todos os itens e de
# todos os preparos (a união: um caminho de um preparo vale também nos outros). Lista ausente, ilegível ou fora do formato: o conferidor
# está cego, PARAR (exit 2). Nada da lista é impresso nem vai ao relatório; o código, nunca.
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.3 do brief do P0b, achados I5.2 e I5.10): a lista é lida SEM assert (as
# checagens levantam _Cego, que não some com python -O) e item a item, sem nome fixo: a união dos prefixos, dos caminhos e dos sha256 de
# todos os itens e de todos os preparos, cada valor com os ids dos itens que o trazem (o rótulo da regra leva o id). Os três itens de então
# continuavam obrigatórios, e os dois itens retirados (hoje retirado_1 e retirado_2) têm de trazer, eles mesmos, os prefixos e os caminhos;
# um item a mais é aceito (o so_no_privado: os papéis do reparo e o acompanhamento só privado, a segunda trava do fora.work). O código do
# convite vem só do item convite_testflight (código em outro item: cego). Era (26/11/2026):
# (P0d, ordem da gerência c1: ferramenta pública não nomeia item retirado. Neste texto e no Era abaixo, os ids de então dos dois itens
# retirados estão trocados por <id1> e <id2>, hoje retirado_1 e retirado_2; a lista privada guarda o id de então em nome_privado.)
# def _ler_retirados(p):
#     d = json.loads(p.read_text(encoding="utf-8"))
#     assert isinstance(d, dict) and d.get("schema") == "iald.central_publica.retirados_do_ar/v1", "schema"
#     assert isinstance(d.get("ordem"), dict) and re.fullmatch(r"[0-9a-fA-F]{64}", str(d["ordem"].get("sha256", ""))), "ordem"
#     itens = d.get("itens")
#     assert isinstance(itens, list) and itens, "itens"
#     por_id = {}
#     for it in itens:
#         assert isinstance(it, dict) and isinstance(it.get("id"), str) and it["id"] not in por_id, "id"
#         por_id[it["id"]] = it
#     assert {"<id1>", "<id2>", "convite_testflight"} <= set(por_id), "os três itens"
#     pre, cam, sha, cod = set(), set(), set(), set()
#     for it in itens:
#         for chave, alvo in (("prefixos", pre), ("caminhos", cam)):
#             v = it.get(chave, {})
#             assert isinstance(v, dict), chave
#             for lst in v.values():
#                 assert isinstance(lst, list), chave
#                 for x in lst:
#                     assert isinstance(x, str) and x and x.strip() == x and not x.startswith("/") and "\\" not in x, chave
#                     alvo.add(x.lower())
#         assert isinstance(it.get("sha256", []), list) and isinstance(it.get("codigos", []), list), "listas"
#         for s in it.get("sha256", []):
#             assert isinstance(s, str) and re.fullmatch(r"[0-9a-fA-F]{64}", s), "sha256"
#             sha.add(s.lower())
#         for c in it.get("codigos", []):
#             assert isinstance(c, str) and re.fullmatch(r"[A-Za-z0-9]{6,}", c), "código"
#             cod.add(c)
#     assert por_id["<id1>"].get("prefixos") and pre and por_id["<id1>"].get("sha256"), "o <id1>"
#     assert por_id["<id2>"].get("caminhos") and cam and por_id["<id2>"].get("sha256"), "o <id2>"
#     assert por_id["convite_testflight"].get("codigos") and cod, "o código do convite"
#     return tuple(sorted(pre)), frozenset(cam), frozenset(sha), sorted(cod)


# (27/11/2026, claude-site-custodia, C18 v415, P0d; ordem da gerência c1) os ids NEUTROS da lista dos retirados: os exigidos, o padrão do id
# neutro (os dois itens que ficam com o nome, convite_testflight e so_no_privado, entram nele) e a mensagem do cego. Ferramenta pública não
# nomeia item retirado: nem o id de então (a lista privada o guarda em nome_privado, que nunca se lê aqui), nem o que o item é.
_IDS_EXIGIDOS = ("retirado_1", "retirado_2", "convite_testflight")
_ID_NEUTRO = re.compile(r"(?:retirado_[1-9][0-9]{0,3}|convite_testflight|so_no_privado)")
_MSG_IDS_NEUTROS = "a lista privada não traz os ids neutros: regerar (P2, passo 1)"


def _ler_retirados(p):
    """AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d; ordem da gerência c1): exige os ids NEUTROS (_IDS_EXIGIDOS); sem um deles,
    _Cego com _MSG_IDS_NEUTROS, que não cita id nenhum da lista. so_no_privado, retirado_3 e qualquer outro item vêm pelo leitor genérico;
    o retirado_1 traz prefixos e sha256, e o retirado_2, caminhos e sha256 (as checagens de antes, pelo id neutro). Um id fora do padrão
    neutro entra nas regras e nos rótulos só pela posição na lista (item_nao_neutro_<n>); o nome_privado nunca é lido. Era: os três itens
    exigidos pelo id de então."""
    d = json.loads(p.read_text(encoding="utf-8"))
    _exige(isinstance(d, dict) and d.get("schema") == "iald.central_publica.retirados_do_ar/v1", "schema")
    _exige(isinstance(d.get("ordem"), dict) and re.fullmatch(r"[0-9a-fA-F]{64}", str(d["ordem"].get("sha256", ""))), "ordem")
    itens = d.get("itens")
    _exige(isinstance(itens, list) and itens, "itens")
    por_id, publico = {}, {}
    for pos, it in enumerate(itens, 1):
        _exige(isinstance(it, dict) and isinstance(it.get("id"), str) and re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", it["id"])
               and it["id"] not in por_id, "id")
        por_id[it["id"]] = it
        publico[it["id"]] = it["id"] if _ID_NEUTRO.fullmatch(it["id"]) else "item_nao_neutro_%d" % pos
    # AO LADO (27/11/2026, P0d): os ids NEUTROS exigidos, com a mensagem que manda regerar. Era: _exige({<id1>, <id2>,
    # "convite_testflight"} <= set(por_id), "os três itens"), pelos ids de então
    _exige(set(_IDS_EXIGIDOS) <= set(por_id), _MSG_IDS_NEUTROS)
    pre, cam, sha = defaultdict(set), defaultdict(set), defaultdict(set)
    for it in itens:
        for chave, alvo in (("prefixos", pre), ("caminhos", cam)):
            v = it.get(chave, {})
            _exige(isinstance(v, dict), chave)
            for lst in v.values():
                _exige(isinstance(lst, list), chave)
                for x in lst:
                    _exige(isinstance(x, str) and x and x.strip() == x and not x.startswith("/") and "\\" not in x, chave)
                    alvo[x.lower()].add(publico[it["id"]])
        _exige(isinstance(it.get("sha256", []), list) and isinstance(it.get("codigos", []), list), "listas")
        for s in it.get("sha256", []):
            _exige(isinstance(s, str) and re.fullmatch(r"[0-9a-fA-F]{64}", s), "sha256")
            sha[s.lower()].add(publico[it["id"]])
        _exige(it["id"] == "convite_testflight" or not it.get("codigos"), "código fora do item convite_testflight")
    cod = set()
    for c in por_id["convite_testflight"].get("codigos", []):
        _exige(isinstance(c, str) and re.fullmatch(r"[A-Za-z0-9]{6,}", c), "código")
        cod.add(c)
    # AO LADO (27/11/2026, P0d): as mesmas checagens dos dois itens, pelo id neutro. Era: o <id1> com prefixos e sha256 e o <id2> com
    # caminhos e sha256, pelos ids de então
    _exige(any("retirado_1" in v for v in pre.values()) and por_id["retirado_1"].get("sha256"), "o [item retirado_1] sem prefixos ou sem sha256")
    _exige(any("retirado_2" in v for v in cam.values()) and por_id["retirado_2"].get("sha256"), "o [item retirado_2] sem caminhos ou sem sha256")
    _exige(cod, "o código do convite")
    return {"prefixos": {k: frozenset(v) for k, v in pre.items()}, "caminhos": {k: frozenset(v) for k, v in cam.items()},
            "sha256": {k: frozenset(v) for k, v in sha.items()}, "codigos": sorted(cod), "itens": sorted(publico.values())}


try:
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I5.2): era assert RETIRADOS_DO_AR.is_file(), "lista ausente" e
    # _RET_PRE, _RET_CAM, _RET_SHA, _RET_CODIGOS = _ler_retirados(RETIRADOS_DO_AR), em conjuntos sem os ids
    _exige(RETIRADOS_DO_AR.is_file(), "lista ausente")
    _RET = _ler_retirados(RETIRADOS_DO_AR)
except Exception as _e:  # noqa: BLE001 — _Cego, OSError, ValueError, KeyError, TypeError: cego, PARAR
    print("RETIRADOS_DO_AR.json ausente, ilegível ou fora do formato (%s%s): o conferidor está cego — PARAR"
          % (type(_e).__name__, (": " + str(_e)) if isinstance(_e, _Cego) else ""), file=sys.stderr)
    sys.exit(2)
_RET_PRE = tuple(sorted(_RET["prefixos"]))   # os prefixos retirados (em minúsculas), para o startswith
_RET_PRE_IDS = _RET["prefixos"]              # prefixo -> ids dos itens que o trazem
_RET_CAM = _RET["caminhos"]                  # caminho retirado (em minúsculas) -> ids dos itens
_RET_SHA = _RET["sha256"]                    # sha256 retirado -> ids dos itens
_RET_CODIGOS = _RET["codigos"]               # o código do convite, só do item convite_testflight; NUNCA impresso
_RET_COD = re.compile(r"(?i)(?<![A-Za-z0-9])(?:" + "|".join(re.escape(c) for c in _RET_CODIGOS) + r")(?![A-Za-z0-9])")
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 2 da gerência c1 e §1.2 do brief do P0b): a LISTA PRIVADA DE EXCEÇÕES
# por arquivo. Cada entrada traz repo (o nome da pasta do preparo; sem índice, o site), caminho (POSIX, relativo à raiz do preparo), sha256
# dos bytes PÚBLICOS, bytes, classes (as de _CLASSES_EXCECAO) e motivo. Ausente vale como vazia; presente e ilegível, malformada ou com
# outro esquema, o conferidor está cego (exit 2). A exceção vale só quando os três batem (o preparo, o caminho e o sha256 dos bytes que o
# conferidor leu) e isenta só as classes nomeadas, só naquele arquivo.


def _ler_excecoes(p):
    if not p.exists():
        return {}
    d = json.loads(p.read_text(encoding="utf-8"))
    _exige(isinstance(d, dict) and d.get("schema") == "iald.central_publica.excecoes_conferidor/v1", "schema")
    ents = d.get("entradas")
    _exige(isinstance(ents, list), "entradas")
    exc = defaultdict(set)
    for e in ents:
        _exige(isinstance(e, dict), "entrada")
        rp_, c, s, nb, cl, mo = (e.get(k) for k in ("repo", "caminho", "sha256", "bytes", "classes", "motivo"))
        _exige(isinstance(rp_, str) and re.fullmatch(r"[A-Za-z0-9._-]{1,100}", rp_), "repo")
        _exige(isinstance(c, str) and c and c.strip() == c and "\\" not in c and not c.startswith("/")
               and all(x not in ("", ".", "..") for x in c.split("/")), "caminho")
        _exige(isinstance(s, str) and re.fullmatch(r"[0-9a-fA-F]{64}", s), "sha256")
        _exige(isinstance(nb, int) and not isinstance(nb, bool) and nb >= 0, "bytes")
        _exige(isinstance(cl, list) and cl and all(isinstance(x, str) and x in _CLASSES_EXCECAO for x in cl), "classes")
        _exige(isinstance(mo, str) and mo.strip(), "motivo")
        exc[(rp_, c, s.lower())].update(cl)
    return {k: frozenset(v) for k, v in exc.items()}


try:
    _EXCECOES = _ler_excecoes(EXCECOES_CONFERIDOR)
except Exception as _e:  # noqa: BLE001 — _Cego, OSError, ValueError: cego, PARAR
    print("EXCECOES_CONFERIDOR.json ilegível ou fora do esquema (%s%s): o conferidor está cego — PARAR"
          % (type(_e).__name__, (": " + str(_e)) if isinstance(_e, _Cego) else ""), file=sys.stderr)
    sys.exit(2)
_REPO = "site" if SEM_INDICE else (D.name or D.resolve().name)   # o preparo da exceção: o nome da pasta; sem índice, o site
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I5.9): sem a lista local de terceiros, a regra deles sumia em silêncio
# (também dentro dos compactados); agora o conferidor está cego e PARA, como sem a lista dos retirados. TERC continua a mesma atribuição
# (o conferidor por dentro a lê por AST), e o prefixo das definições continua rodando sem a lista.
if TERC is None:
    print("lista local de terceiros ausente: o conferidor está cego — PARAR", file=sys.stderr)
    sys.exit(2)
# (11/11/2026, claude-site-custodia) RECONSTRUIR_COPIAS.py: o script que recria as cópias referenciadas num clone (a cópia vira referência)
_RAIZ_NOMES = {"INDICE_PUBLICO.json", "EXCLUSOES_PUBLICAS.json", "README.md", "PATENTES.md", "vinculo_patentario.json", ".gitattributes",
               "llms.txt", "RECONSTRUIR_COPIAS.py"}
def _todos():
    for dp, dns, fns in os.walk(_RAIZ):
        dns[:] = [x for x in dns if x != ".git"]
        for f in fns:
            yield Path(os.path.join(dp, f))
for p in _todos():
    rel = os.path.relpath(str(p), _RAIZ).replace(os.sep, "/")
    # (23/10/2026) os gerados da raiz e o llms.txt (curadoria à mão, do Kimi) não precisam estar no índice — mas o CONTEÚDO deles passa
    # pelas mesmas checagens de todo o resto (antes, a raiz era pulada inteira)
    raiz_gerada = rel in _RAIZ_NOMES or rel.startswith("INDICE_PUBLICO_PARTES/")   # (11/11/2026, v410) as partes do índice
    vistos.add(rel)
    partes = rel.split("/")
    if any(PASTA_PROIBIDA.match(x) for x in partes[:-1]):
        marca("pasta proibida (estado, perfil, login, segredo, sessão, terceiros)", rel)
    if NAVEGADOR.match(partes[-1]):
        marca("artefato de navegador", rel)
    b = p.read_bytes()
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.2): o sha256 dos bytes lidos, uma vez, e as classes que a lista privada
    # de exceções isenta neste arquivo (só quando batem o preparo, o caminho e esse sha256)
    _sha_b = hashlib.sha256(b).hexdigest()
    _ISENTO_EM = (_REPO, rel, _sha_b)
    _ISENTAS = _EXCECOES.get(_ISENTO_EM, frozenset())
    # AO LADO (11/11/2026, custódia v410): o índice inteiro acima do teto, com as partes no preparo, não vai ao git — as partes vão; o que
    # o isenta aqui é conferido depois do laço (partes = índice, entrada por entrada; o inteiro fora do git), senão reprova
    if len(b) > 95 * 1024 * 1024 and not (rel == "INDICE_PUBLICO.json" and (D / "INDICE_PUBLICO_PARTES" / "PARTES.json").is_file()):
        marca("acima de 95 MB", rel)
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415): o caminho passa pelas regras novas (o acompanhamento interno, o retirado do ar
    # por prefixo ou caminho, o convite) e os bytes pela lista dos sha256 retirados do ar
    _novas_no_caminho(rel, rel)
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.3): o rótulo leva o id do item. Era:
    # if hashlib.sha256(b).hexdigest() in _RET_SHA:
    #     marca("retirado do ar por decisão do operador (sha256)", rel)
    if _sha_b in _RET_SHA:
        marca("retirado do ar por decisão do operador (sha256)" + _rot_itens(_RET_SHA[_sha_b]), rel)
    a = no_indice.get(rel)
    if SEM_INDICE or raiz_gerada:
        pass
    elif a is None:
        marca("arquivo fora do índice", rel)
    elif a.get("igual_a"):                      # (11/11/2026) a cópia referenciada não fica no preparo: o índice aponta o original
        marca("cópia referenciada ainda no preparo", rel)
    elif a["sha256"] != hashlib.sha256(b).hexdigest():
        marca("sha256 diferente do índice", rel)
    e = p.suffix.lower() if p.suffix else ("." + p.name.lstrip(".")).lower()
    if b[:4] == b"%PDF":
        t = texto_pdf(b)
        if t is None:
            marca("PDF ilegível", rel); continue
        if pii_forte(t):
            marca("PDF com dado pessoal forte", rel)
        _novas_no_texto(t, rel, "PDF com ")   # AO LADO (26/11/2026, claude-site-custodia, C18 v415): as regras novas no texto do PDF
        if REGIAO and not CASA.search(t):
            marca("PDF sem marca da casa (possível obra de terceiro)", rel)
        continue
    if b[:2] == b"PK":
        varrer_zip(b, rel); continue
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        if REGIAO and b"matplotlib" not in b[:8192].lower():
            marca("PNG que não é figura de rito", rel)
        continue
    if b[:3] == b"\xff\xd8\xff" or b[:4] in (b"GIF8", b"RIFF"):
        if REGIAO:
            marca("imagem não-PNG em região", rel)
        continue
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415): era `if e in TXT_EXT or b[:1] in (b"{", b"[", b"#"):` e
    # `t = b.decode("utf-8", "replace")`; o texto com BOM de UTF-16 entra no ramo de texto e é decodificado antes dos padrões
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I5.5): entra também o UTF-16 sem BOM que a heurística reconhece,
    # qualquer que seja a extensão. Era: if e in TXT_EXT or b[:1] in (b"{", b"[", b"#") or b[:2] in (b"\xff\xfe", b"\xfe\xff"):
    if e in TXT_EXT or b[:1] in (b"{", b"[", b"#") or b[:2] in (b"\xff\xfe", b"\xfe\xff") or _utf16_sem_bom(b) is not None:
        t = _texto(b)
        # ERRATA AO LADO (05/11/2026, custódia v408, claude-site-custodia, em nome próprio): as cinco regras de PII abaixo liam também o texto
        # cru dos blocos base64 que embutem ZIP, e a regra de quadra/lote casou num trecho aleatório do base64 (8 *_FINAL.py da v408). Esses
        # blocos são varridos POR DENTRO por varrer_zip com as mesmas regras (pii_forte + EMAIL_PESSOAL), logo saem só do texto cru; bloco
        # base64 que não é ZIP segue varrido cru, como antes. TERC, Escritório e credencial não mudam. Antes: as regras liam `t`.
        t_pii = _sem_b64_zip(t)
        if CPF.search(t_pii) or RG.search(t_pii):
            marca("CPF/RG sem máscara", rel)
        if FONE.search(t_pii):
            marca("telefone sem máscara", rel)
        if EMAIL_PESSOAL.search(t_pii):
            marca("e-mail pessoal sem máscara", rel)
        if ENDERECO.search(t_pii):
            marca("endereço, CEP ou nascimento sem máscara", rel)
        if TERC is not None and TERC.search(t):
            marca("identificador de terceiro sem máscara", rel)
        _novas_no_texto(t, rel)   # AO LADO (26/11/2026, claude-site-custodia, C18 v415): o convite, o código e o caminho do acompanhamento
        # os 4 scripts da esteira trazem os PADRÕES da regra e exemplos fictícios (revistos em 22/10/2026) — só eles, só nesta pasta
        esteira = rel.startswith("central_publica_22out/") and partes[-1] in ("aplicar_regra_escritorio.py", "conferir_preparos.py",
                                                                              "guarda_publica.py", "testar_regra_escritorio.py")
        if (ESCRIT.search(t) or ESCRIT.search(rel)) and not esteira:
            # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.2): a classe cnj da lista privada de exceções isenta só o número
            # de processo no TEXTO deste arquivo; o caminho e as outras alternativas da regra continuam reprovando. Era a marca direta:
            # marca("toca o acervo do Escritório", rel)
            if "cnj" in _ISENTAS and not ESCRIT.search(rel) and _so_cnj(t):
                _tolera("cnj")
            else:
                marca("toca o acervo do Escritório", rel)
        fora_b64 = re.sub(r"[A-Za-z0-9+/]{1000,}={0,2}", " ", t) if len(t) >= 1000 else t
        if cred(fora_b64):
            marca("credencial em texto", rel)
        for m in re.finditer(r"[A-Za-z0-9+/]{1000,}={0,2}", t):
            try:
                bb = base64.b64decode(m.group(0) + "=" * (-len(m.group(0)) % 4))
            except (binascii.Error, ValueError):
                continue
            if bb[:2] == b"PK":
                varrer_zip(bb, rel + "!base64")
_ISENTAS, _ISENTO_EM = frozenset(), None   # (27/11/2026, P0b) fora do laço, nenhum arquivo está isento
for rel in no_indice:
    if rel not in vistos and not no_indice[rel].get("igual_a") and not os.path.isfile("\\\\?\\" + str((D / rel).resolve())):
        marca("índice sem arquivo", rel)
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): o ÍNDICE INTEIRO, as referências igual_a incluídas (elas não estão no disco, e no
# delta só passaria pelo laço o que mudou): o acompanhamento interno no caminho, a pasta proibida ou de sobras em qualquer nível, o que foi
# retirado do ar (prefixo ou caminho da lista privada; senão, o sha256) e o convite no caminho. O acompanhamento só se conta.
for _ent in idx["arquivos"]:
    _c = _ent["caminho"]
    if _e_acompanhamento(_c):
        marca("índice: acompanhamento interno no caminho", _c)
    for _x in _c.split("/")[:-1]:
        _m = PASTA_PROIBIDA.match(_x)
        if _m:
            marca("índice: pasta de sobras" if _m.group(1).lower().startswith("sobras") else "índice: pasta proibida", _c)
            break
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.3): o rótulo leva o id do item. Era:
    # _cl = _c.lower()
    # if _cl in _RET_CAM or _cl.startswith(_RET_PRE):
    #     marca("índice: retirado do ar por decisão do operador (prefixo ou caminho)", _c)
    # elif str(_ent.get("sha256", "")).lower() in _RET_SHA:
    #     marca("índice: retirado do ar por decisão do operador (sha256)", _c)
    _ids_c = _ids_retirado(_c.lower())
    _sha_e = str(_ent.get("sha256", "")).lower()
    if _ids_c:
        marca("índice: retirado do ar por decisão do operador (prefixo ou caminho)" + _rot_itens(_ids_c), _c)
    elif _sha_e in _RET_SHA:
        marca("índice: retirado do ar por decisão do operador (sha256)" + _rot_itens(_RET_SHA[_sha_e]), _c)
    if TF_CONVITE.search(_c) or _RET_COD.search(_c):
        marca("índice: convite do TestFlight no caminho", _c)
# AO LADO (11/11/2026, claude-site-custodia; decisão do operador: a cópia vira referência, a partir da v411), conferido por conta própria
# (não importa copias_referencia.py): cada entrada com "igual_a" aponta para uma entrada do MESMO índice que não é referência, com os mesmos
# bytes e o mesmo sha256, e o arquivo desse original está no preparo com esse sha256 (cada original lido uma vez); a cópia não é arquivo da
# raiz nem parte do índice; com alguma referência, a raiz traz RECONSTRUIR_COPIAS.py. A cópia física que ficou no preparo é marcada no laço.
_refs = [a for a in idx["arquivos"] if a.get("igual_a")]
if _refs:
    _alvos = {}
    for a in _refs:
        o = no_indice.get(a["igual_a"])
        if (o is None or o.get("igual_a") or a["igual_a"] == a["caminho"] or o["sha256"] != a["sha256"] or o["bytes"] != a["bytes"]
                or a["caminho"] in _RAIZ_NOMES or a["caminho"].startswith("INDICE_PUBLICO_PARTES/")):
            marca("referência de cópia não confere com o original", a["caminho"]); continue
        _alvos[a["igual_a"]] = o["sha256"]
    for _r, _s in sorted(_alvos.items()):
        try:
            _h = hashlib.sha256()
            with open(_RAIZ + "\\" + _r.replace("/", "\\"), "rb") as _f:
                for _bl in iter(lambda: _f.read(1 << 20), b""):
                    _h.update(_bl)
            _ok_o = _h.hexdigest() == _s
        except OSError:
            _ok_o = False
        if not _ok_o:
            marca("original de cópia ausente ou diferente do índice", _r)
    if not (D / "RECONSTRUIR_COPIAS.py").is_file():
        marca("cópias referenciadas sem RECONSTRUIR_COPIAS.py na raiz", "RECONSTRUIR_COPIAS.py")
# AO LADO (11/11/2026, custódia v410, claude-site-custodia): o ÍNDICE EM PARTES, conferido por conta própria (não importa indice_partes.py):
# cada parte com os bytes e o sha256 do cabeçalho, nenhuma acima de 95 MiB, nada além delas na pasta; a lista «arquivos» das partes,
# concatenada na ordem, igual à do índice inteiro, entrada por entrada; e o índice inteiro fora do git (nem rastreado, nem visível ao status)
_PD = D / "INDICE_PUBLICO_PARTES"
if not SEM_INDICE and _PD.exists():
    import subprocess
    _ok_p = True
    try:
        _cab = json.loads((_PD / "PARTES.json").read_text(encoding="utf-8"))
        _uniao, _nomes = [], {"PARTES.json"}
        for _pt in _cab["partes"]:
            _arq = _pt["arquivo"]
            if not re.fullmatch(r"INDICE_PUBLICO_PARTES/parte_\d{3}\.json", _arq):
                _ok_p = False; break
            _pb = (D / _arq).read_bytes()
            if len(_pb) != _pt["bytes"] or len(_pb) > 95 * 1024 * 1024 or hashlib.sha256(_pb).hexdigest() != _pt["sha256"]:
                _ok_p = False
            _uniao += json.loads(_pb.decode("utf-8"))["arquivos"]
            _nomes.add(_arq.split("/")[-1])
        if _uniao != idx["arquivos"] or _cab.get("entradas") != len(idx["arquivos"]) or set(os.listdir(_PD)) != _nomes:
            _ok_p = False
    except Exception:  # noqa: BLE001
        _ok_p = False
    if not _ok_p:
        marca("partes do índice não conferem com o índice", "INDICE_PUBLICO_PARTES/PARTES.json")
    _env = {k: v for k, v in os.environ.items() if k != "GIT_LITERAL_PATHSPECS"}   # check-ignore recusa a magia 'literal' (rc 128)
    _ign = subprocess.run(["git", "-C", str(D), "check-ignore", "-q", "INDICE_PUBLICO.json"], capture_output=True, env=_env).returncode == 0
    _rastr = subprocess.run(["git", "-C", str(D), "ls-files", "--cached", "--", "INDICE_PUBLICO.json"], capture_output=True, text=True, env=_env).stdout.strip()
    if not _ign or _rastr:
        marca("índice inteiro ainda no git (as partes o substituem)", "INDICE_PUBLICO.json")
ok = not any(k for k in cont)
rel_p = Path(__file__).with_name("varredura_conferencia_%s.json" % D.name)
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; §1.2 e achado I5.4): o relatório traz o tolerado por sha (por classe) e as
# exceções aplicadas (classe, preparo, caminho e sha256: caminhos públicos; o do acompanhamento só se conta), e a lista de exceções lida;
# no trecho do delta (parcial), nunca diz aprovado. Era:
# rel_p.write_text(json.dumps({"preparo": str(D), "regiao": REGIAO, "arquivos_varridos": len(vistos), "aprovado": ok, "contagem": dict(cont),
#                              "amostra_de_caminhos": achados}, ensure_ascii=False, indent=1), encoding="utf-8")
# print("%s: %d arquivos varridos | %s | %s" % (D.name, len(vistos), "APROVADO" if ok else "REPROVADO", dict(cont)))
_exc_lista = [{"classe": k[0], "repo": k[1], "caminho": _anon(k[2]), "sha256": k[3], "ocorrencias": n} for k, n in sorted(_exc_aplicadas.items())]
rel_p.write_text(json.dumps({"preparo": str(D), "regiao": REGIAO, "arquivos_varridos": len(vistos), "aprovado": ok and not _PARCIAL,
                             "contagem": dict(cont), "amostra_de_caminhos": achados, "tolerado_por_sha": dict(cont_tol),
                             "excecoes_aplicadas": _exc_lista, "lista_de_excecoes": {"repo": _REPO, "entradas": len(_EXCECOES)},
                             "parcial": _PARCIAL}, ensure_ascii=False, indent=1), encoding="utf-8")
if cont_tol:
    print("%s: tolerado por sha (lista privada de exceções): %s" % (D.name, dict(cont_tol)))
print("%s: %d arquivos varridos | %s | %s" % (D.name, len(vistos), ("APROVADO" if ok else "REPROVADO") if not _PARCIAL else
                                              ("delta sem achado (falta a árvore inteira)" if ok else "REPROVADO no delta"), dict(cont)))
sys.exit(0 if ok else 1)
