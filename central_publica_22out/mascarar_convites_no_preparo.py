# -*- coding: utf-8 -*-
"""O CONVITE DO TESTFLIGHT SAI DOS PREPAROS (26/11/2026, claude-site-custodia, C18 da v415; ordem do operador de 26/11: «Tirar os três do
ar»). Reparo único, antes da cadeia, no que JÁ está publicado: a regra permanente (mascara_pii.CONVITE_TF) vale para o que a esteira lê de
novo, e a rodada incremental não relê o que não mudou na origem.

Em cada arquivo do preparo que traz a URL do convite (com ou sem esquema; também com a barra escapada do JSON e com a barra codificada da
URL), troca EM BYTES só a URL pelo marcador mascara_pii.MASK_CONVITE, sem decodificar e sem reaplicar o resto da máscara; o fim de linha
(CRLF ou LF) fica como estava. Cada entrada igual_a cujo original mudou recebe os bytes e o sha256 novos e mantém o igual_a, depois de
conferir que o sha256 velho dela era o velho do original: sem isso, copias_referencia.py restauraria do HEAD, no caminho da cópia, os bytes
antigos, com o convite. O INDICE_PUBLICO.json é gravado inteiro e de forma atômica, com backup de bytes FORA do preparo; no work, as partes
do índice não se tocam (o fatiar_indice as refaz).

Tudo ou nada. PARA, sem gravar nada, se um candidato estiver fora do índice, for entrada igual_a, estiver em manter_versao_publica ou em
fora (ACOMPANHAMENTO_SO_PRIVADO.json), estiver na esteira (central_publica_22out/), tiver bytes diferentes do índice ou do HEAD (o git é o
backup dos arquivos: os bytes antigos trazem o convite e por isso não se copiam para fora do repositório) ou for binário; se uma cópia
igual_a não conferir; se o código do convite (lido da lista privada do que não se publica, nunca impresso) aparecer fora da URL ou em
UTF-16; ou se o que se acha não for o que a lista privada registrou. Conferência final, no disco: 0 URL nas três formas e 0 código; se
reprovar, desfaz. Relatório local, só com contagens: varredura_convites_<preparo>_<AAAAMMDD_HHMMSS>.json, um por rodada, ao lado deste
script, e varredura_convites_<preparo>.json como o mais recente (o prefixo varredura_convites fica fora da esteira). Com --simular, só lê
e só imprime.
AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b): o git grep olha também os arquivos barrados pelo .gitignore (--no-exclude-standard,
achado I2.2: o publicador leva ao git todo caminho físico do índice com git add -f); o padrão é o canônico da custódia (também %252F e %253A,
achado I2.6); uma cópia igual_a em MANTER, FORA ou na esteira faz PARAR (I2.5); o backup nunca cai dentro de central-publica* (I2.7); e o
desfazer que falha diz «gravou e NÃO desfez», com o estado GRAVADO_SEM_DESFAZER e as contagens (I2.3).

Uso: mascarar_convites_no_preparo.py <preparo> [--simular] [--retirados <lista.json>]
     exit 0 = feito ou nada a fazer; 1 = PARAR (nada gravado) ou conferência final reprovada (desfeito); 2 = lista dos retirados ou decisão
     do acompanhamento ausente ou inválida; 3 = falha de leitura, de gravação ou do git (com o estado GRAVADO_SEM_DESFAZER quando o desfazer
     também falhou)."""
import hashlib, json, os, re, subprocess, sys, time
from collections import Counter
from pathlib import Path

W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
from mascara_pii import CONVITE_TF, MASK_CONVITE, mascarar  # noqa: E402

LISTA = Path(r"C:\IALD\Central_publica\_nao_publicar\RETIRADOS_DO_AR.json")
# o backup do índice fica FORA dos preparos (um .bak dentro de um preparo reprova o delta); IALD_REPARO_BACKUP só para o teste sintético
BACKUP = Path(os.environ.get("IALD_REPARO_BACKUP") or r"C:\IALD\Central_publica\_backup_reparo_26nov_v415")
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I2.7): a variável desviava o backup para qualquer pasta, e a guarda só recusava
# o próprio preparo; agora nenhum backup cai sob C:\IALD\Central_publica\central-publica* (os três preparos públicos, ou um futuro irmão deles)
RAIZ_PUBLICA = Path(r"C:\IALD\Central_publica")
ESQUEMA = "iald.central_publica.retirados_do_ar/v1"
TIPO = {"central-publica": "nucleo", "central-publica-work": "work", "central-publica-bancada": "Chatgpt"}
ESTEIRA = "central_publica_22out"
RX = re.compile(CONVITE_TF.pattern.encode("ascii"))       # a mesma regra da máscara, em bytes (maiúsculas e minúsculas só no ASCII)
MB = MASK_CONVITE.encode("ascii")
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achados CRITICO.4 e I2.6): o ERE canônico, o mesmo do conferidor do delta
# (TF_CONVITE_ERE), com -i. Era:  GREP_URL = r"testflight\.apple\.com(\\*/|%2F)join(\\*/|%2F)[A-Za-z0-9]"   (sem o %252F)
GREP_URL = r"testflight\.apple\.com([\\]*/|%(25)?2f)join([\\]*/|%(25)?2f)[a-z0-9]"   # o núcleo da regra no ERE do git grep (com -i)
DOMINIO = "testflight" + "." + "apple" + "." + "com"
# AO LADO (26/11/2026, P0b): era rb"(?i)/|%2F"; sem o %252F, o último pedaço do %252F seria o código inteiro mais o separador
SEP = re.compile(rb"(?i)/|%(?:25)?2F")
FIM_DE_LINHA = (b"\r\n", b"\n", b"\r")
ENV = {**{k: v for k, v in os.environ.items() if k != "GIT_LITERAL_PATHSPECS"}, "GIT_OPTIONAL_LOCKS": "0"}


class Parar(Exception):
    """rc 1 = PARAR, 2 = lista ou decisão ausente ou inválida, 3 = falha de leitura, de gravação ou do git; desfeito = já tinha gravado e
    voltou; sem_desfazer = gravou e o próprio desfazer falhou (GRAVADO_SEM_DESFAZER: o disco ficou com o que foi gravado); parcial = as
    contagens medidas até ali."""
    def __init__(self, rc, motivo, casos=(), parcial=None, desfeito=False, sem_desfazer=False):
        super().__init__(motivo)
        self.rc, self.motivo, self.casos, self.parcial, self.desfeito = rc, motivo, list(casos), parcial or {}, desfeito
        self.sem_desfazer = sem_desfazer


_BASE = {}


def longo(D, rel=""):
    k = str(D)
    if k not in _BASE:
        b = str(Path(D).resolve())
        _BASE[k] = b if b.startswith("\\\\?\\") else "\\\\?\\" + b
    return _BASE[k] if not rel else _BASE[k] + "\\" + rel.replace("/", "\\")


def ler(p):
    with open(p, "rb") as fh:
        return fh.read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def gravar(p, b):
    """Temporário ao lado, relido e conferido, e só então os.replace; numa falha, o temporário não fica."""
    t = p + ".tmp_convite"
    try:
        with open(t, "wb") as fh:
            fh.write(b)
        if ler(t) != b:
            raise OSError("o temporário não confere")
        os.replace(t, p)
    except BaseException:
        try:
            if os.path.lexists(t):
                os.remove(t)
        except OSError:
            pass
        raise


def git(D, *a, entrada=None, ok=(0,)):
    try:
        r = subprocess.run(["git", "--no-optional-locks", "-C", str(D)] + list(a), capture_output=True, env=ENV, input=entrada)
    except OSError as e:
        raise Parar(3, "o git não executou (%s)" % e.__class__.__name__)
    if r.returncode not in ok:
        raise Parar(3, "git %s: rc %d" % (a[0], r.returncode))
    return r


def achar(D, *a, entrada=None):
    """Os arquivos da árvore do preparo (rastreados, não rastreados e os ignorados, binários incluídos) em que o git grep acha.
    AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I2.2): era sem --no-exclude-standard, e o arquivo do índice barrado
    pelo .gitignore (que o publicador leva com git add -f) ficava de fora da busca e da conferência final; o git grep nunca varre o .git."""
    r = git(D, "grep", "-l", "-z", "-a", "--untracked", "--no-exclude-standard", *a, "--", ".", entrada=entrada, ok=(0, 1))
    try:
        return {x.decode("utf-8") for x in r.stdout.split(b"\0") if x}
    except UnicodeDecodeError:
        raise Parar(3, "o git grep devolveu um caminho fora do UTF-8")


def u16(s):
    """O texto ASCII s em UTF-16, como padrão do git grep -P (o mesmo padrão acha as duas ordens de byte)."""
    return r"\x00".join(c if c.isalnum() else "\\" + c for c in s)


def oid(b, n):
    """O oid do blob do git para os bytes b (sha1; sha256 num repositório de objetos sha256)."""
    h = hashlib.sha1() if n == 40 else hashlib.sha256()
    h.update(b"blob %d\0" % len(b))
    h.update(b)
    return h.hexdigest()


def forma(m):
    s = m.lower()
    # AO LADO (26/11/2026, P0b): a barra codificada duas vezes (%252F, %253A) conta como forma própria; era só «url» para o %2F
    if b"%25" in s:
        return "url_dupla"
    return "url" if (b"%2f" in s or b"%3a" in s) else ("json" if b"\\" in s else "simples")


def mostrar(rel, codigos):
    """O caminho para a tela, pela máscara da casa e sem o código (só os motivos de PARAR mostram caminhos; o relatório só conta)."""
    t = mascarar(rel)[0]
    for c in codigos:
        t = t.replace(c, "[código]")
    return t


def ler_lista(p, nome, tipo):
    """A lista privada do que não se publica (nunca impressa): os códigos do convite e o que ela registrou deste preparo."""
    try:
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        o = d["ordem"]
        confere = sha(ler(o["arquivo"])) == o["sha256"]
    except (OSError, ValueError, KeyError, TypeError):
        raise Parar(2, "lista dos retirados ausente ou ilegível, ou sem a fala do operador por arquivo e sha256")
    if d.get("schema") != ESQUEMA:
        raise Parar(2, "lista dos retirados com esquema inesperado")
    if not confere:
        raise Parar(2, "a fala do operador citada na lista dos retirados não confere por sha256")
    its = [i for i in d.get("itens") or [] if isinstance(i, dict) and i.get("id") == "convite_testflight"]
    if len(its) != 1:
        raise Parar(2, "a lista dos retirados não tem um, e só um, item convite_testflight")
    it = its[0]
    cs = it.get("codigos")
    if not isinstance(cs, list) or not cs or not all(isinstance(c, str) and re.fullmatch(r"[A-Za-z0-9]{6,}", c) for c in cs):
        raise Parar(2, "códigos do convite ausentes ou curtos na lista (a conferência ficaria cega)")
    if any(c in MASK_CONVITE for c in cs):
        raise Parar(2, "um código da lista casa o próprio marcador")
    if it.get("marcador") != MASK_CONVITE:
        raise Parar(2, "o marcador da lista não é o da máscara")
    try:
        pad = re.compile(it["padrao"].encode("ascii"))
    except (KeyError, AttributeError, UnicodeError, re.error):
        raise Parar(2, "o padrão do convite falta na lista ou não compila")
    oc, rf = it.get("ocorrencias"), it.get("referencias")
    if not isinstance(oc, dict) or not isinstance(rf, dict):
        raise Parar(2, "a lista não registra as ocorrências e as referências do convite")
    oc_p, rf_p = oc.get(nome, oc.get(tipo)) or {}, rf.get(nome, rf.get(tipo)) or []
    if not isinstance(oc_p, dict) or not isinstance(rf_p, list):
        raise Parar(2, "ocorrências ou referências do convite com formato inesperado na lista")
    return cs, pad, oc_p, set(rf_p)


def ler_decisao(tipo):
    """MANTER e FORA do ACOMPANHAMENTO_SO_PRIVADO.json, com a fala do operador conferida por sha256 (como na mescla)."""
    try:
        d = json.loads((W / "ACOMPANHAMENTO_SO_PRIVADO.json").read_text(encoding="utf-8"))
        vb = Path(d["ordem"]["arquivo"])
        confere = vb.is_file() and sha(vb.read_bytes()) == d["ordem"]["sha256"]
    except (OSError, ValueError, KeyError, TypeError):
        raise Parar(2, "ACOMPANHAMENTO_SO_PRIVADO.json ausente ou ilegível (sem ele, MANTER e FORA ficariam cegos)")
    if not confere:
        raise Parar(2, "ACOMPANHAMENTO_SO_PRIVADO.json: a fala do operador não confere por sha256")
    return (d.get("manter_versao_publica") or {}).get(tipo) or {}, (d.get("fora") or {}).get(tipo) or {}


def desfazer(D, plano, feitos, raw=None, parcial=None):
    """Volta os bytes velhos (e o índice velho, se raw) pelo mesmo caminho de escrita.
    AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I2.3): quando o próprio desfazer falha, sobe Parar(3, ..., sem_desfazer)
    com as contagens medidas e o que já tinha sido gravado, para que a tela e o relatório digam «gravou e NÃO desfez»; era Parar(3) sem
    parcial, e a tela terminava com «nada gravado» com arquivos reparados no disco."""
    try:
        for rel in feitos:
            gravar(longo(D, rel), plano[rel][0])
        if raw is not None:
            gravar(longo(D, "INDICE_PUBLICO.json"), raw)
    except OSError:
        rel_ = dict(parcial or {})
        rel_["gravado_sem_desfazer"] = {"arquivos_gravados": len(feitos), "indice_gravado": raw is not None}
        raise Parar(3, "falha ao desfazer: restaurar o índice do backup e os arquivos do HEAD do git (git checkout, feito à mão)",
                    parcial=rel_, sem_desfazer=True)


def sob_preparo_publico(p, D=None):
    """O caminho p cai dentro de C:\\IALD\\Central_publica\\central-publica* (um dos três preparos públicos) ou dentro de uma pasta irmã do
    preparo D cujo nome comece por central-publica (a mesma regra, onde quer que os preparos estejam)? (achado I2.7)"""
    raizes = [RAIZ_PUBLICA]
    if D is not None:
        raizes.append(Path(D).resolve().parent)
    for raiz in raizes:
        try:
            rel = Path(p).resolve().relative_to(raiz.resolve())
        except (ValueError, OSError):
            continue
        if rel.parts and rel.parts[0].lower().startswith("central-publica"):
            return True
    return False


def reparar(D, simular, lista):
    D = Path(D)
    if D.name not in TIPO:
        raise Parar(1, "preparo desconhecido: a pasta tem de ser uma das três (%s)" % ", ".join(TIPO))
    tipo = TIPO[D.name]
    if not (D / ".git").exists() or not (D / "INDICE_PUBLICO.json").is_file():
        raise Parar(3, "não é um preparo (falta .git ou INDICE_PUBLICO.json)")
    if sob_preparo_publico(BACKUP, D):             # AO LADO (26/11/2026, P0b; I2.7): antes de ler qualquer coisa, também no --simular
        raise Parar(1, "o backup do índice cairia dentro de um dos preparos públicos (central-publica*)")
    codigos, pad_lista, oc_lista, rf_lista = ler_lista(lista, D.name, tipo)
    cb = [c.encode("ascii") for c in codigos]
    manter, fora = ler_decisao(tipo)
    try:
        raw = ler(longo(D, "INDICE_PUBLICO.json"))
        idx = json.loads(raw.decode("utf-8"))
        arquivos = idx["arquivos"]
    except (OSError, ValueError, KeyError, TypeError):
        raise Parar(3, "INDICE_PUBLICO.json ilegível")
    if json.dumps(idx, ensure_ascii=False).encode("utf-8") != raw:
        raise Parar(1, "o INDICE_PUBLICO.json não se regrava idêntico (formato inesperado)")
    por = {}
    for a in arquivos:
        if a["caminho"] in por:
            raise Parar(1, "caminho repetido no INDICE_PUBLICO.json")
        por[a["caminho"]] = a
    head = git(D, "rev-parse", "--verify", "HEAD^{commit}").stdout.decode("ascii").strip()
    arvore = {}
    for l in git(D, "ls-tree", "-r", "-z", "HEAD").stdout.split(b"\0"):
        if l:
            meta, rel = l.split(b"\t", 1)
            modo, tp, o = meta.decode("ascii").split()
            arvore[rel.decode("utf-8")] = (modo, tp, o)

    # a árvore inteira, pelo git grep: a URL (o núcleo da regra), o código (por stdin, nunca na linha de comando), o UTF-16 e o marcador
    entrada_cod = ("\n".join(codigos) + "\n").encode("ascii")
    cand = achar(D, "-i", "-E", "-e", GREP_URL)
    com_codigo = achar(D, "-F", "-f", "-", entrada=entrada_cod)
    u16_url = achar(D, "-i", "-P", "-e", u16(DOMINIO))
    u16_cod = achar(D, "-P", "-f", "-", entrada=("\n".join(u16(c) for c in codigos) + "\n").encode("ascii"))
    com_marca = achar(D, "-F", "-e", MASK_CONVITE)

    parar = []                                  # (motivo, caminho)
    plano = {}                                  # caminho -> (bytes velhos, bytes novos, número de URLs)
    formas, vistos = Counter(), Counter()
    for rel in sorted(cand):
        a, partes = por.get(rel), rel.split("/")
        if a is None:
            parar.append(("candidato fora do índice", rel)); continue
        if "igual_a" in a:
            parar.append(("candidato é entrada igual_a (cópia com arquivo no preparo)", rel)); continue
        if rel in manter:
            parar.append(("candidato em manter_versao_publica", rel)); continue
        if rel in fora:
            parar.append(("candidato em fora (acompanhamento só no privado)", rel)); continue
        if ESTEIRA in partes[:-1]:
            parar.append(("candidato na esteira (%s/)" % ESTEIRA, rel)); continue
        if rel == "INDICE_PUBLICO.json" or partes[0] == "INDICE_PUBLICO_PARTES":
            parar.append(("candidato é o índice ou uma parte dele", rel)); continue
        try:
            b = ler(longo(D, rel))
        except OSError:
            parar.append(("candidato ilegível", rel)); continue
        if len(b) != a["bytes"] or sha(b) != a["sha256"]:
            parar.append(("bytes diferentes do índice", rel)); continue
        t = arvore.get(rel)
        if t is None or t[1] != "blob" or t[0] not in ("100644", "100755") or oid(b, len(t[2])) != t[2]:
            parar.append(("fora do HEAD ou diferente dele (sem a cópia do git para restaurar)", rel)); continue
        if b"\x00" in b:
            parar.append(("binário (byte nulo): a troca em bytes não se faz às cegas", rel)); continue
        ms = [m.group(0) for m in RX.finditer(b)]
        if not ms:
            parar.append(("o git grep acha e a regra da máscara não (padrões divergentes)", rel)); continue
        nb = RX.sub(lambda m: MB, b)
        if any(c in nb for c in cb):
            parar.append(("código do convite fora da URL", rel)); continue
        if (RX.search(nb) or pad_lista.search(nb) or nb.count(MB) != b.count(MB) + len(ms)
                or [nb.count(x) for x in FIM_DE_LINHA] != [b.count(x) for x in FIM_DE_LINHA]):
            parar.append(("depois da troca sobraria convite, ou o fim de linha mudaria", rel)); continue
        for m in ms:
            formas[forma(m)] += 1
            vistos[SEP.split(m)[-1]] += 1
        plano[rel] = (b, nb, len(ms))
    for rel in sorted(com_codigo - cand):
        parar.append(("código do convite fora da URL", rel))
    for rel in sorted(u16_url | u16_cod):
        parar.append(("convite ou código em UTF-16 (a troca em bytes não o alcança)", rel))
    for rel in sorted(com_marca - set(plano)):
        a = por.get(rel)
        try:
            b = ler(longo(D, rel))
        except OSError:
            parar.append(("arquivo com o marcador e ilegível", rel)); continue
        if a is None or "igual_a" in a or len(b) != a["bytes"] or sha(b) != a["sha256"]:
            parar.append(("arquivo com o marcador e bytes diferentes do índice (reparo interrompido?)", rel))

    # as cópias igual_a dos originais que mudam, e nenhum grupo velho sem arquivo (o copias_referencia restauraria o convite do HEAD)
    velho = {rel: (sha(b), len(b)) for rel, (b, _nb, _n) in plano.items()}
    refs = []
    for a in arquivos:
        o = a.get("igual_a")
        if o not in plano:
            continue
        if (a["sha256"], a["bytes"]) != velho[o]:
            parar.append(("cópia igual_a com sha256 velho diferente do velho do original", a["caminho"])); continue
        if os.path.lexists(longo(D, a["caminho"])):
            parar.append(("cópia igual_a com arquivo no preparo", a["caminho"])); continue
        # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I2.5): as paradas do desenho (MANTER, FORA, esteira) valiam só para o
        # candidato; uma cópia igual_a nelas recebia o sha novo sem aviso, e a mescla parava depois (o índice não teria o sha publicado da decisão)
        rc_, pc_ = a["caminho"], a["caminho"].split("/")
        if rc_ in manter:
            parar.append(("cópia igual_a em manter_versao_publica", rc_)); continue
        if rc_ in fora:
            parar.append(("cópia igual_a em fora (acompanhamento só no privado)", rc_)); continue
        if ESTEIRA in pc_[:-1]:
            parar.append(("cópia igual_a na esteira (%s/)" % ESTEIRA, rc_)); continue
        refs.append(a)
    ref_cam = {a["caminho"] for a in refs}
    olds = set(velho.values())
    for a in arquivos:
        if ((a["sha256"], a["bytes"]) in olds and a["caminho"] not in plano and a["caminho"] not in ref_cam
                and a.get("igual_a") not in plano):
            parar.append(("entrada com os bytes velhos de um original reparado sem ser cópia dele (o grupo velho ficaria sem arquivo)",
                          a["caminho"]))

    # o que se acha tem de ser o que a lista privada registrou (o que ela registrou e já não tem o convite só se conta)
    ach = {rel: n for rel, (_b, _nb, n) in plano.items()}
    for rel in sorted(ach):
        if rel not in oc_lista:
            parar.append(("arquivo com o convite fora do registro da lista privada", rel))
        elif oc_lista[rel] != ach[rel]:
            parar.append(("número de URLs diferente do registro da lista privada", rel))
    for rel in sorted(ref_cam - rf_lista):
        parar.append(("referência igual_a fora do registro da lista privada", rel))
    n_fora_da_lista = sum(1 for c in vistos if c.decode("ascii") not in codigos)
    if n_fora_da_lista:
        parar.append(("convite com código que a lista privada não tem (%d código(s))" % n_fora_da_lista, ""))

    cont = {"arquivos_com_convite": len(plano), "urls": sum(ach.values()), "por_forma": dict(sorted(formas.items())),
            "referencias_igual_a": len(refs), "codigos_na_lista": len(codigos), "codigos_distintos_achados": len(vistos),
            "codigos_achados_fora_da_lista": n_fora_da_lista,
            "arquivos_com_codigo_fora_da_url": sum(1 for m, _r in parar if m == "código do convite fora da URL"),
            "arquivos_em_utf16": len(u16_url | u16_cod), "arquivos_ja_com_o_marcador": len(com_marca - set(plano)),
            "registrados_na_lista_e_ja_sem_o_convite": len(set(oc_lista) - set(ach)),
            "referencias_da_lista_nao_achadas": len(rf_lista - ref_cam),
            "bytes_antes": sum(len(b) for b, _nb, _n in plano.values()), "bytes_depois": sum(len(nb) for _b, nb, _n in plano.values())}
    rel_ = {"head": head, "tipo": tipo, "contagens": cont}
    if parar:
        raise Parar(1, "PARAR", [(m, mostrar(r, codigos)) for m, r in parar], parcial=rel_)
    rel_["confere_com_a_lista_privada"] = True
    if not plano:
        rel_["resultado"] = "NADA A FAZER"
        rel_["conferencia_final"] = {"arquivos_com_url": len(cand), "arquivos_com_codigo": len(com_codigo)}
        return rel_
    if simular:
        rel_["resultado"] = "SIMULADO"
        return rel_

    # o índice novo: só as entradas dos reparados e das cópias deles mudam (bytes e sha256), e nada mais
    for rel, (_b, nb, _n) in plano.items():
        por[rel]["bytes"], por[rel]["sha256"] = len(nb), sha(nb)
    for a in refs:
        nb = plano[a["igual_a"]][1]
        a["bytes"], a["sha256"] = len(nb), sha(nb)
    novo_idx = json.dumps(idx, ensure_ascii=False).encode("utf-8")
    antes = json.loads(raw.decode("utf-8"))
    mudadas = {x["caminho"] for x, y in zip(antes["arquivos"], arquivos) if x != y}
    if (len(antes["arquivos"]) != len(arquivos) or mudadas != set(plano) | ref_cam
            or {k: v for k, v in antes.items() if k != "arquivos"} != {k: v for k, v in idx.items() if k != "arquivos"}):
        raise Parar(1, "o índice novo mudaria mais do que o reparo")

    # backup de bytes do índice, fora do preparo, numa pasta nova (duas rodadas no mesmo segundo não se sobrepõem)
    base = BACKUP / ("convites_%s_%s" % (D.name, time.strftime("%Y%m%d_%H%M%S")))
    if D.resolve() == base.resolve() or D.resolve() in base.resolve().parents:
        raise Parar(1, "o backup cairia dentro do preparo")
    try:
        pasta, k = base, 1
        while True:
            try:
                pasta.mkdir(parents=True, exist_ok=False)
                break
            except FileExistsError:
                k += 1
                if k > 99:
                    raise
                pasta = base.with_name("%s_%d" % (base.name, k))
        bk = pasta / "INDICE_PUBLICO.json"
        gravar(str(bk), raw)
        if sha(ler(str(bk))) != sha(raw):
            raise OSError("o backup não confere")
    except OSError as e:
        raise Parar(3, "o backup do índice falhou (%s)" % e.__class__.__name__)
    rel_["backup_do_indice"] = str(bk)           # AO LADO (P0b): o relatório parcial diz onde está o backup, para o restauro à mão

    # os arquivos, depois o índice; e a conferência final, no disco. Qualquer falha no meio desfaz o que já foi gravado
    feitos, indice_gravado = [], False
    try:
        for rel in sorted(plano):
            gravar(longo(D, rel), plano[rel][1])
            feitos.append(rel)
        gravar(longo(D, "INDICE_PUBLICO.json"), novo_idx)
        indice_gravado = True
        ruins = [rel for rel, (_b, nb, _n) in plano.items() if ler(longo(D, rel)) != nb]
        indice_ok = ler(longo(D, "INDICE_PUBLICO.json")) == novo_idx
        resto_url = achar(D, "-i", "-E", "-e", GREP_URL)
        resto_cod = achar(D, "-F", "-f", "-", entrada=entrada_cod)
    except BaseException as e:
        desfazer(D, plano, feitos, raw if indice_gravado else None, rel_)
        if isinstance(e, (OSError, Parar)):
            raise Parar(3, "falha ao gravar ou ao conferir (%s)" % e.__class__.__name__, parcial=rel_, desfeito=True)
        raise
    if ruins or not indice_ok or resto_url or resto_cod:
        desfazer(D, plano, sorted(plano), raw, rel_)
        raise Parar(1, "a conferência final reprovou (%d reparados diferentes, índice %s, %d arquivos com URL, %d com código)"
                    % (len(ruins), "ok" if indice_ok else "diferente", len(resto_url), len(resto_cod)), parcial=rel_, desfeito=True)
    rel_["resultado"] = "FEITO"
    rel_["conferencia_final"] = {"arquivos_com_url": 0, "arquivos_com_codigo": 0, "reparados_relidos": len(plano), "indice_relido": True}
    rel_["indice"] = {"entradas": len(arquivos), "entradas_mudadas": len(mudadas), "sha256_antes": sha(raw), "sha256_depois": sha(novo_idx),
                      "backup": str(bk)}
    return rel_


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    args = list(argv)
    simular = "--simular" in args
    args = [x for x in args if x != "--simular"]
    lista = LISTA
    if "--retirados" in args:
        i = args.index("--retirados")
        if i + 1 >= len(args):
            print("uso: mascarar_convites_no_preparo.py <preparo> [--simular] [--retirados <lista.json>]")
            return 2
        lista = Path(args[i + 1])
        del args[i:i + 2]
    if len(args) != 1:
        print("uso: mascarar_convites_no_preparo.py <preparo> [--simular] [--retirados <lista.json>]")
        return 2
    D = Path(args[0])
    carimbo = time.strftime("%Y%m%d_%H%M%S")      # AO LADO (26/11/2026, P0b; achado I2.4): o carimbo da rodada vai no nome do relatório
    relat = {"schema": "iald.central_publica.varredura_convites/v1", "quando": time.strftime("%Y-%m-%d %H:%M:%S"), "carimbo": carimbo,
             "quem": "mascarar_convites_no_preparo.py", "preparo": D.name, "simulado": simular}
    rc = 0
    try:
        relat.update(reparar(D, simular, lista))
    except Parar as e:
        rc = e.rc
        relat.update(e.parcial)
        relat["resultado"] = ("GRAVADO_SEM_DESFAZER" if e.sem_desfazer else
                              ("DESFEITO" if e.desfeito else "PARAR") if e.rc in (1, 2) else ("FALHA, DESFEITO" if e.desfeito else "FALHA"))
        relat["motivo"] = e.motivo
        relat["parar"] = dict(Counter(m for m, _r in e.casos))
        # AO LADO (P0b; achado I2.3): a tela diz «gravou e NÃO desfez» quando o próprio desfazer falhou (era «nada gravado»)
        print("%s: %s%s; %s%s" % (D.name, "SIMULADO: " if simular else "", e.motivo,
                                  "gravou e NÃO desfez (arquivos e/ou índice novos ficaram no disco; ver o relatório)" if e.sem_desfazer else
                                  "gravou e desfez (o backup do índice fica)" if e.desfeito else "nada gravado",
                                  (" (%d caso(s))" % len(e.casos)) if e.casos else ""))
        por_motivo = {}
        for m, r in e.casos:
            por_motivo.setdefault(m, []).append(r)
        for m, rs in por_motivo.items():
            print("   %s: %d%s" % (m, len(rs), (" | " + " ; ".join(x for x in rs[:10] if x)) if any(rs) else ""))
    except Exception as e:                      # noqa: BLE001 (falha fechado: nada de "ok" falso)
        rc = 3
        relat["resultado"] = "FALHA"
        relat["motivo"] = "erro inesperado (%s)" % e.__class__.__name__
        print("%s: FALHA (%s); ver o relatório" % (D.name, e.__class__.__name__))
    if rc == 0:
        c = relat["contagens"]
        print("%s: %s | %d arquivos com o convite, %d URLs %s | %d referências igual_a | códigos: %d na lista, %d achados | "
              "código fora da URL: %d | UTF-16: %d | já com o marcador: %d | %s" % (
                  D.name, relat["resultado"] + (" (nada gravado)" if simular else ""), c["arquivos_com_convite"], c["urls"],
                  c["por_forma"], c["referencias_igual_a"], c["codigos_na_lista"], c["codigos_distintos_achados"],
                  c["arquivos_com_codigo_fora_da_url"], c["arquivos_em_utf16"], c["arquivos_ja_com_o_marcador"],
                  ("índice %s -> %s | backup %s" % (relat["indice"]["sha256_antes"][:16], relat["indice"]["sha256_depois"][:16],
                                                    relat["indice"]["backup"])) if "indice" in relat else
                  ("conferência: %s" % relat["conferencia_final"]) if "conferencia_final" in relat else
                  "confere com a lista privada; a troca, o índice e a conferência final ficam para a rodada sem --simular"))
    if not simular:
        # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I2.4): era um relatório de nome fixo por preparo, que a rodada
        # seguinte (NADA A FAZER) sobrescrevia, apagando o registro da que gravou (backup, sha256 do índice antes e depois, entradas mudadas).
        # Agora cada rodada grava o seu, com o carimbo no nome (sem sobrescrever outro do mesmo segundo), e o de nome fixo fica como o mais recente.
        try:
            rp, k = W / ("varredura_convites_%s_%s.json" % (D.name, carimbo)), 1
            while rp.exists():
                k += 1
                rp = W / ("varredura_convites_%s_%s_%d.json" % (D.name, carimbo, k))
            corpo = json.dumps(relat, ensure_ascii=False, indent=1).encode("utf-8")
            gravar(str(rp), corpo)
            gravar(str(W / ("varredura_convites_%s.json" % D.name)), corpo)
            print("relatório da rodada: %s" % rp.name)
        except OSError:
            print("o relatório local não foi gravado")
            rc = rc or 3
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
