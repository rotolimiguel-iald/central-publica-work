# -*- coding: utf-8 -*-
# (DERIVADO por derivar_incrementais.py em 22/10/2026 — construtor INCREMENTAL: pula o que o preparo já viu e não mudou desde
#  IALD_PUBLICO_DESDE; IALD_PUBLICO_JA_VISTOS = lista JSON dos caminhos já vistos. Tudo o mais é a esteira original, intacta.)
# (AO LADO (26/11/2026, claude-site-custodia, C18 v415): este incremental já não é só a esteira original. Tem regras que
#  o construtor completo não tem, o acompanhamento por patente de 16/11 e o núcleo lido do COMMIT da custódia de 26/11, e não se
#  re-deriva: o derivar_incrementais.py recusa. Edita-se no lugar, com backup de bytes.)
# (AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b): o BASE do MUDOU vem do origem_commit da última publicação (rodar_incremental.py), o convite do TestFlight em
#  PDF ou OLE de Patentes/ tira o original binário, e o FORA_RE barra também notas/ sem diferenciar a caixa.)
"""O NÚCLEO PÚBLICO da Central (repositório github.com/rotolimiguel-iald/central-publica) — ordem do operador, 22/10/2026:
«Quero que o projeto inteiro esteja indexado no github de forma pública e vinculado à minha pasta do the_boundary ... quero liberar todos
os códigos e todos os resultados de tudo, sem exceção» + «segredo são dados pessoais, somente» + «não precisa se tornar público as notas de
aviso pra mim, a exemplo do protocolo do MS e as leituras das patentes» + «mostre o vínculo às patentes».
Copia a árvore RASTREADA da Central privada para uma pasta NOVA (o repositório privado não é tocado), com:
  - FORA: as notas operacionais do operador (andamentos/monitor, pendências, prazos, docket, notas e leituras de patente, prompts
    compilados, protocolo do PCT/EPCT, segurança e deploy da nuvem), a pesquisa jurídica do Escritório, documentos de protocolo e de
    pagamento, PDFs originais cujo texto traga dado pessoal, arquivos que batam nos marcadores privados da casa, > 95 MB;
  - DENTRO: todo o código e todo resultado, com dado pessoal trocado à vista por «[dado pessoal removido]» e, nos .md, as notas
    operacionais omitidas à vista; o vínculo patentário (PATENTES.md); o índice público (INDICE_PUBLICO.json, sha256 de cada arquivo).
Uso: C:\\Python314\\python.exe construir_nucleo_publico.py <pasta_destino_nova>"""
import hashlib, json, os, re, shutil, subprocess, sys, time
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
sys.path.insert(0, r"C:\IALD\Site\tgl\v3.0_bancada\tools")
from mascara_pii import mascarar, mascarar_convites  # noqa: E402  (P0b: mascarar_convites = o padrão canônico do convite, para o binário de Patentes/)
from filtro_operacional import filtrar_markdown  # noqa: E402
import guarda_publica as GP                 # noqa: E402  (22/10/2026: barra só CREDENCIAL e dado pessoal forte onde a máscara não alcança)


def _exige(cond, rotulo):
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): era assert, que some com python -O; agora PARA sempre
    if not cond:
        raise SystemExit("%s — PARAR" % rotulo)


SRC = Path(r"C:\IALD\Central de Patentes")
DST = Path(sys.argv[1])
DESDE = float(os.environ["IALD_PUBLICO_DESDE"])
JA = set(json.loads(Path(os.environ["IALD_PUBLICO_JA_VISTOS"]).read_text(encoding="utf-8")))
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; §1.8): era assert not DST.exists() or not any(DST.iterdir()), "a pasta de destino precisa ser nova ou vazia — PARAR"
_exige(not DST.exists() or not any(DST.iterdir()), "a pasta de destino precisa ser nova ou vazia")
DST.mkdir(parents=True, exist_ok=True)
TXT = {".py", ".lean", ".md", ".json", ".jsonl", ".txt", ".tex", ".csv", ".tsv", ".toml", ".yaml", ".yml", ".js", ".mjs", ".ts", ".tsx",
       ".jsx", ".html", ".css", ".ipynb", ".sh", ".ps1", ".bat", ".cfg", ".ini", ".sql", ".bib", ".sty", ".cls", ".xml", ".svg", ".dat",
       ".log", ".out", ".diff", ".patch", ".spec", ".gitignore", ".gitattributes", ".dockerignore", ".example"}
LIM = 95 * 1024 * 1024
EXT_FORA = {".db", ".sqlite", ".sqlite3", ".db-wal", ".db-shm", ".eml", ".msg", ".mbox", ".pst", ".ost", ".vcf", ".ics", ".kdbx",
            ".har"}
FORA_PREFIXO = {"andamentos/": "notas operacionais (monitor, andamentos, sinal)", "EPCT/": "protocolo do PCT/EPCT",
                "compiled_prompts/": "prompts compilados (operacional)", "memory/patents/": "leituras/memórias das patentes (notas ao operador)",
                "backend/data/": "dados vivos (banco, auditoria)", "logs/": "logs", "backups/": "backups"}
FORA_EXATO = {"PENDENCIAS.md": "pendências (notas ao operador)", "SEGURANCA_REMOTA.md": "segurança da nuvem (operacional)",
              "DEPLOY_NUVEM.md": "deploy da nuvem (operacional)", "pjedocs_sm.xml": "pesquisa jurídica do Escritório"}
FORA_RE = [(re.compile(r"^patents/[^/]+/docket\.yaml$"), "docket (prazos e protocolo)"),
           # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado CRITICO.11): era (re.compile(r"^patents/[^/]+/notes/"), "notas de patente (ao operador)"),
           # sem «notas» e sem diferenciar a caixa; o padrão canônico da §1 pega os três nomes de pasta (andamentos, notes, notas)
           (re.compile(r"(?i)^patents/[^/]+/(notes|notas)/"), "notas de patente (ao operador)"),
           (re.compile(r"(?i)(^|/)[^/]*pendenc"), "pendências (notas ao operador)"),
           (re.compile(r"(?i)(^|/)prazos"), "prazos (notas ao operador)"),
           (re.compile(r"Informações sobre o Depósito Internacional PCT/"), "protocolo do PCT/EPCT"),
           # AO LADO (16/11/2026, claude-site-custodia; ordem do operador, verbatim em work\vitrine_postura_13nov\
           # OPERADOR_16nov_pode_fazer_a_correcao_do_commit_da_central_o_controle_por_patente_nao_precisa_ser_publico_verbatim.txt):
           # o acompanhamento por patente (INPI e ePCT) é interno: «isso não precisa ser informação publica»
           # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado CRITICO.11): era r"^patents/[^/]+/andamentos/", sem (?i)
           (re.compile(r"(?i)^patents/[^/]+/andamentos/"), "andamentos por patente (acompanhamento interno do operador)")]
DOC_FORA_NOME = re.compile(r"(?i)(comprovante|recibo|\bgru\b|\bpix\b|procura[cç]|peti[cç]|formul|guia|boleto|pagamento|dep[oó]sito|protocolo|"
                           r"notifica|despacho|exig[eê]ncia|\btaxa|\bfee\b|receipt|invoice|epct)")
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I2.1, parte do núcleo): PDF ou OLE de Patentes/ cujo texto (o normalizado, em vault/normalized_docs) traz o
# convite do TestFlight (o padrão canônico, mascara_pii.mascarar_convites) tem o ORIGINAL binário fora; o texto mascarado vai. Motivo
# próprio, sem o rótulo de dado pessoal
MOTIVO_CONVITE = "convite do TestFlight: o binário fica fora, o texto mascarado vai"
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado do verificador DF): o motivo acima promete «o texto mascarado vai», e isso só é
# verdade para o original de Patentes/ cujo normalizado (vault/normalized_docs) vai com o convite mascarado. O convite sozinho em qualquer outro
# binário, compactado ou carga embutida (a guarda devolve exatamente «convite_testflight», e nenhuma credencial) tem este motivo, sem o rótulo
# de dado pessoal e sem prometer um texto que não vai. Os dois motivos vão ao EXCLUSOES_PUBLICAS.json público
MOTIVO_CONVITE_SOZINHO = "binário com o convite do TestFlight (fica fora)"


def sha(b):
    return hashlib.sha256(b).hexdigest()


# AO LADO (26/11/2026, claude-site-custodia, C18 v415; decisão D4 da gerência): o núcleo público sai do COMMIT da custódia, nunca da
# árvore de trabalho. Antes a lista vinha do índice do git e os bytes da árvore: um arquivo mexido e não commitado ia ao ar, e o pulo
# por mtime deixava preso no ar o que nunca foi commitado. Agora:
#   - o REV é resolvido uma vez: IALD_PUBLICO_REV, se definida; senão o commit mais novo cujo assunto começa por "custodia(v"; senão
#     PARAR (nunca a árvore, nunca o HEAD em silêncio);
#   - a lista vem de git ls-tree -r -l -z REV (só blob regular) e os bytes de um único git cat-file --batch, com oid, tipo e tamanho
#     conferidos no cabeçalho e o oid recalculado dos bytes;
#   - o pulo por mtime só vale fora de SUJOS (git diff-index REV: a árvore difere do REV) e de MUDOU (git diff BASE REV, com BASE =
#     IALD_PUBLICO_REV_BASE ou o último commit antes do DESDE); os bytes vêm do REV, e o mtime fica só como gatilho a mais;
#   - o índice da rodada grava rev, rev_base e origem_commit, e a mescla leva origem_commit ao índice público. Erro de git = PARAR.
# Era:
# tr = subprocess.run(["git", "-C", str(SRC), "ls-files", "-z"], capture_output=True).stdout.decode("utf-8", "replace").split("\0")
# tr = [t for t in tr if t]
def _git(*a):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(SRC)] + list(a), capture_output=True)
    if r.returncode != 0:
        raise SystemExit("git %s falhou (rc=%d) — PARAR: %s" % (a[0], r.returncode, r.stderr.decode("utf-8", "replace").strip()[:300]))
    return r.stdout


def _commit(ref, nome):
    if not ref or ref.startswith("-"):
        raise SystemExit("%s inválido — PARAR: %r" % (nome, ref))
    h = _git("rev-parse", "--verify", "--quiet", "--end-of-options", ref + "^{commit}").decode("ascii", "replace").strip()
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", h):
        raise SystemExit("%s não resolve num commit — PARAR: %r" % (nome, ref))
    return h


REV_DE = "IALD_PUBLICO_REV"
_pedido = os.environ.get("IALD_PUBLICO_REV", "").strip()
if not _pedido:
    REV_DE = "o commit mais novo com assunto custodia(v"
    for _l in _git("log", "--format=%H%x09%s", "--fixed-strings", "--grep=custodia(v").decode("utf-8", "replace").splitlines():
        _h, _, _assunto = _l.partition("\t")
        if _assunto.startswith("custodia(v"):
            _pedido = _h
            break
    if not _pedido:
        raise SystemExit("o commit do núcleo não foi resolvido: sem IALD_PUBLICO_REV e sem commit com assunto custodia(v — PARAR")
REV = _commit(_pedido, "o commit do núcleo (REV)")
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I3.1): era
#     _base = os.environ.get("IALD_PUBLICO_REV_BASE", "").strip()
#     if not _base:
#         _base = _git("rev-list", "-1", "--before=%d" % int(DESDE), REV).decode("ascii", "replace").strip()
#         if not _base: raise SystemExit(...)
#     REV_BASE = _commit(_base, "o commit de base (BASE)")
# O BASE do MUDOU é o commit que a ÚLTIMA PUBLICAÇÃO leu: o origem_commit do INDICE_PUBLICO.json do preparo, que o rodar_incremental.py
# passa em IALD_PUBLICO_REV_BASE (a fonte vai em IALD_PUBLICO_REV_BASE_DE). A regra da data lia o commit do PREPARO, que com a D4 é mais
# novo que o REV publicado: o que mudou entre os dois saía do MUDOU e ficava pulado. A regra da data fica só de recurso: quando nenhum
# BASE foi pedido, ou quando o pedido não existe no git da Central.
def _commit_ou_nada(ref):
    # o mesmo rev-parse de _commit(), mas o commit que não existe devolve None; um git que quebra (rc diferente de 0 e 1) PARA
    if not ref or ref.startswith("-"):
        raise SystemExit("o commit de base (BASE) inválido — PARAR: %r" % ref)
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(SRC), "rev-parse", "--verify", "--quiet", "--end-of-options", ref + "^{commit}"],
                       capture_output=True)
    if r.returncode not in (0, 1):
        raise SystemExit("git rev-parse falhou (rc=%d) — PARAR" % r.returncode)
    h = r.stdout.decode("ascii", "replace").strip()
    return h if r.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", h) else None


_base = os.environ.get("IALD_PUBLICO_REV_BASE", "").strip()
REV_BASE, BASE_DE, _base_falta = None, "", ""
if _base:
    REV_BASE = _commit_ou_nada(_base)
    if REV_BASE:
        BASE_DE = os.environ.get("IALD_PUBLICO_REV_BASE_DE", "").strip()[:160] or "IALD_PUBLICO_REV_BASE (ambiente)"
    else:
        _base_falta = "; o commit pedido em IALD_PUBLICO_REV_BASE não existe no git da Central"
if not REV_BASE:
    _base = _git("rev-list", "-1", "--before=%d" % int(DESDE), REV).decode("ascii", "replace").strip()
    if not _base:
        raise SystemExit("o commit de base (o último antes do DESDE) não foi achado — PARAR")
    REV_BASE = _commit(_base, "o commit de base (BASE)")
    BASE_DE = "regra da data (o último commit antes do DESDE)" + _base_falta
SUJOS = {x for x in _git("diff-index", "--name-only", "-z", REV).decode("utf-8", "replace").split("\0") if x}
MUDOU = {x for x in _git("diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", REV_BASE, REV).decode("utf-8", "replace").split("\0")
         if x}
ARV, NAO_REGULAR = {}, Counter()
for _e in _git("ls-tree", "-r", "-l", "-z", "--full-tree", REV).split(b"\0"):
    if not _e:
        continue
    _meta, _tab, _nome = _e.partition(b"\t")
    _campos = _meta.split()
    if not _tab or len(_campos) != 4:
        raise SystemExit("git ls-tree: linha fora do formato — PARAR")
    _modo, _tipo, _oid, _tam = _campos
    try:
        _t = _nome.decode("utf-8")
    except UnicodeDecodeError:
        NAO_REGULAR["caminho que não é UTF-8"] += 1; continue
    if _tipo != b"blob" or _modo not in (b"100644", b"100755"):
        NAO_REGULAR["não é arquivo regular no commit"] += 1; continue
    ARV[_t] = (_oid.decode("ascii"), int(_tam))
if not ARV:
    raise SystemExit("git ls-tree do REV veio vazio — PARAR")
tr = list(ARV)
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achados I3.1 e CRITICO.10): duas linhas estáveis, que o rodar_incremental.py leva ao log da cadeia: o REV e o BASE usados, e de onde vieram
print("REV_USADO %s | fonte: %s" % (REV, REV_DE), flush=True)
print("BASE_USADA %s | fonte: %s" % (REV_BASE, BASE_DE), flush=True)
print("  REV do núcleo: %s (%s) | BASE %s | ls-tree %d | sujos %d | mudados %d" % (REV[:12], REV_DE, REV_BASE[:12], len(tr), len(SUJOS),
                                                                                   len(MUDOU)), flush=True)


class _Blobs:
    # um único git cat-file --batch para a rodada inteira: cada pedido vai pelo oid do ls-tree, e o cabeçalho tem de devolver o mesmo
    # oid, o tipo blob e o mesmo tamanho; o oid é recalculado dos bytes. O que não confere PARA (a mensagem traz o oid, nunca o caminho)
    def __init__(self):
        self.p = subprocess.Popen(["git", "--no-optional-locks", "-C", str(SRC), "cat-file", "--batch"], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE)
        self.n = 0

    def ler(self, t):
        oid, tam = ARV[t]
        try:
            self.p.stdin.write(oid.encode("ascii") + b"\n")
            self.p.stdin.flush()
            cab = self.p.stdout.readline().split()
            if cab != [oid.encode("ascii"), b"blob", b"%d" % tam]:
                raise SystemExit("git cat-file --batch: o cabeçalho não confere com o ls-tree (oid %s) — PARAR" % oid[:12])
            b = self.p.stdout.read(tam)
            fim = self.p.stdout.read(1)
        except OSError as e:
            raise SystemExit("git cat-file --batch falhou (oid %s) — PARAR: %s" % (oid[:12], e))
        h = (hashlib.sha1 if len(oid) == 40 else hashlib.sha256)(b"blob %d\0" % tam)
        h.update(b)
        if len(b) != tam or fim != b"\n" or h.hexdigest() != oid:
            raise SystemExit("git cat-file --batch: os bytes não conferem com o oid %s — PARAR" % oid[:12])
        self.n += 1
        return b

    def fechar(self):
        self.p.stdin.close()
        if self.p.wait() != 0:
            raise SystemExit("git cat-file --batch terminou com rc=%d — PARAR" % self.p.returncode)


BLOBS = _Blobs()
fora = Counter(); fora_lista = {}
indice = []
masc_total = Counter(); n_md_filtrados = 0
pdf_pii = set()
pdf_convite = set()   # P0b (I2.1): os originais de Patentes/ cujo texto normalizado traz o convite do TestFlight
# os PDFs originais com dado pessoal: decididos pelo texto extraído do próprio documento (vault/normalized_docs/<rel>.txt)
for t in tr:
    if t.startswith("vault/normalized_docs/") and t.endswith(".txt"):
        # AO LADO (26/11/2026, claude-site-custodia, C18 v415): era
        #     _, c = mascarar((SRC / t).read_text(encoding="utf-8", errors="replace"))
        # o texto vem do blob do REV, com o fim de linha traduzido como o read_text traduzia
        # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; I2.1): o texto lido do blob uma vez só; o convite se mede pelo padrão canônico, a parte
        _norm = BLOBS.ler(t).decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n")
        _, c = mascarar(_norm)
        if any(k in c for k in ("cpf", "cpf_rotulado", "rg_rotulado", "telefone")):
            pdf_pii.add(t[len("vault/normalized_docs/"):-4])
        if mascarar_convites(_norm)[1]:
            pdf_convite.add(t[len("vault/normalized_docs/"):-4])


LOCAL_EXCL = {}
CAMINHO_LONGO = "caminho acima do limite do Windows (listado; as fontes pinadas seguem no MAPA_FONTES_PINADAS do the_boundary)"


def fora_(m, x):
    fora[m] += 1
    LOCAL_EXCL.setdefault(m, []).append(x)


def motivo(t):
    for pre, m in FORA_PREFIXO.items():
        if t.startswith(pre):
            return m
    if t in FORA_EXATO:
        return FORA_EXATO[t]
    for rx, m in FORA_RE:
        if rx.search(t):
            return m
    nome = t.rsplit("/", 1)[-1]
    if (t.startswith("Patentes/") or t.startswith("vault/normalized_docs/") or t.startswith("vault/originals_copy/zips/")) and DOC_FORA_NOME.search(nome):
        return "documento de protocolo ou pagamento"
    if t.startswith("Patentes/") and t in pdf_pii:
        return "documento original com dado pessoal (o texto técnico segue nas partes separadas)"
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; I2.1): o original BINÁRIO (PDF, OLE, DOCX...) de Patentes/ cujo texto traz o convite fica fora; o texto mascarado vai
    if t.startswith("Patentes/") and t in pdf_convite and os.path.splitext(nome)[1].lower() not in TXT:
        return MOTIVO_CONVITE
    if t.startswith("vault/normalized_docs/") and t[len("vault/normalized_docs/"):-4] in pdf_pii:
        return "texto de documento com dado pessoal (formulário)"
    if ".bak_" in nome or nome.endswith(".tmp"):
        return "backup de sessão"
    if len(str(DST / t)) > 255:      # 02/11/2026 (v405): nome longo de cunhagem no cofre; o write_bytes falharia e derrubaria a rodada
        return CAMINHO_LONGO
    return None


def _mtime(p):
    try:
        return os.stat(p).st_mtime
    except OSError:
        return float("inf")          # fora da árvore de trabalho: não pula (os bytes vêm do REV)


t0 = time.time()
for i, t in enumerate(tr):
    p = SRC / t
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415): era
    #     if not p.is_file():
    #         continue
    #     if t in JA and p.stat().st_mtime < DESDE:
    #         continue
    # o ls-tree só lista blob regular do REV, e o pulo por mtime só vale fora de SUJOS e de MUDOU
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado do verificador DF): o original de Patentes/ já publicado e não mudado era pulado
    # mesmo quando o normalizado dele passou a trazer o convite (ou o dado pessoal) depois da publicação, e o original ficava no preparo. Agora o texto
    # do normalizado vale antes do pulo: o original é reavaliado, sai pela lista local e o passo 2 da mescla o tira do índice. Era:
    #     if t in JA and t not in SUJOS and t not in MUDOU and _mtime(p) < DESDE:
    if t in JA and t not in SUJOS and t not in MUDOU and t not in pdf_convite and t not in pdf_pii and _mtime(p) < DESDE:
        continue
    m = motivo(t)
    if m:
        fora_(m, t); fora_lista.setdefault(m, []).append(t); continue
    if GP.arquivo_de_credencial(t.rsplit("/", 1)[-1]):
        fora_("arquivo de credencial", t); continue
    # AO LADO (26/11/2026, claude-site-custodia, C18 v415): era
    #     try:
    #         s = p.stat().st_size
    #         raw = p.read_bytes() if s <= LIM else b""
    #     except OSError:
    #         fora_("ilegível no disco", t); continue
    # o tamanho vem do ls-tree e os bytes do cat-file; um blob que não confere PARA a rodada
    s = ARV[t][1]
    raw = BLOBS.ler(t) if s <= LIM else b""
    if s > LIM:
        fora_("acima de 95 MB (índice apenas)", t); fora_lista.setdefault("acima de 95 MB (índice apenas)", []).append(t); continue
    ext = p.suffix.lower() if p.suffix else ("." + p.name.lstrip(".")).lower()
    if ext in EXT_FORA:
        fora_("correio, banco de dados ou contatos (podem conter dado pessoal)", t); continue
    dst = DST / t
    dst.parent.mkdir(parents=True, exist_ok=True)
    if ext in TXT:
        txt = raw.decode("utf-8", "replace")
        n_cred, pii_blob = GP.avaliar_texto(txt)
        if n_cred:
            fora_("contém credencial", t); continue
        if pii_blob:
            # AO LADO (27/11/2026, P0c; achado do verificador DF): a carga embutida em que a guarda acha só o convite (n_cred já saiu acima: sem
            # credencial) tem o motivo próprio, sem o rótulo de dado pessoal. Era:  fora_("carga embutida com dado pessoal", t); continue
            fora_(MOTIVO_CONVITE_SOZINHO if set(pii_blob) == {"convite_testflight"} else "carga embutida com dado pessoal", t); continue
        txt, c = mascarar(txt)
        if ext == ".md":
            txt, n = filtrar_markdown(txt)
            if n:
                c["notas_operacionais_omitidas"] = n; n_md_filtrados += 1
        # (22/10/2026) a regra do Escritório vale para o que VAI AO AR (depois da máscara e do filtro): o acervo do Escritório,
        # PJ separada, nunca entra; uma nota operacional já omitida não conta
        if GP.toca_escritorio(txt):
            fora_("toca o acervo do Escritório (PJ separada: caminhos internos, audiências, processos)", t); continue
        dst.write_text(txt, encoding="utf-8", newline="")
        for k, v in c.items():
            masc_total[k] += v
        b = txt.encode("utf-8")
    else:
        n_cred, kk = GP.avaliar_bytes(t.rsplit("/", 1)[-1], raw)
        if n_cred or kk:
            m = "documento ou compactado com dado pessoal, protocolo ou credencial"
            # AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; I2.1): o convite sozinho (a guarda devolve «convite_testflight» e nada mais: sem credencial e sem
            # dado pessoal) tem o motivo próprio, sem o rótulo de dado pessoal
            if not n_cred and set(kk) == {"convite_testflight"}:
                # AO LADO (27/11/2026, P0c; achado do verificador DF): o motivo que promete o texto mascarado só vale para o original de Patentes/ com
                # normalizado que o traz mascarado (pdf_convite); fora disso, o motivo do convite sozinho. Era:  m = MOTIVO_CONVITE
                m = MOTIVO_CONVITE if (t.startswith("Patentes/") and t in pdf_convite) else MOTIVO_CONVITE_SOZINHO
            fora_(m, t); fora_lista.setdefault(m, []).append(t); continue
        dst.write_bytes(raw)
        b = raw
    indice.append({"caminho": t, "bytes": len(b), "sha256": sha(b)})
    if i % 5000 == 0:
        print("  ... %d/%d (%.0f s)" % (i, len(tr), time.time() - t0), flush=True)
BLOBS.fechar()
LISTAVEIS = {"documento de protocolo ou pagamento", "acima de 95 MB (índice apenas)", "backup de sessão", CAMINHO_LONGO}
exclusoes = {"criterio": "dados pessoais e notas operacionais do operador ficam fora; todo o código e todo resultado ficam",
             "por_motivo": dict(fora), "caminhos_listados_por_motivo": {k: v for k, v in fora_lista.items() if k in LISTAVEIS},
             "nota": "os caminhos dos motivos de dado pessoal, marcador privado e notas operacionais não são listados (os próprios nomes podem ser nota ou dado)",
             "mascaras_de_dado_pessoal": dict(masc_total), "md_com_notas_operacionais_omitidas": n_md_filtrados}
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): o índice da rodada diz de que commit ela saiu (rev, rev_base e origem_commit; a
# mescla PARA sem eles e leva origem_commit ao índice público). Era:
# (DST / "INDICE_PUBLICO.json").write_text(json.dumps({"gerado_em": time.strftime("%Y-%m-%d %H:%M:%S"), "n_arquivos": len(indice),
#                                                       "arquivos": indice}, ensure_ascii=False), encoding="utf-8")
(DST / "INDICE_PUBLICO.json").write_text(json.dumps({"gerado_em": time.strftime("%Y-%m-%d %H:%M:%S"), "rev": REV, "rev_base": REV_BASE,
                                                      "origem_commit": REV, "n_arquivos": len(indice), "arquivos": indice},
                                                     ensure_ascii=False), encoding="utf-8")
(DST / "EXCLUSOES_PUBLICAS.json").write_text(json.dumps(exclusoes, ensure_ascii=False, indent=1), encoding="utf-8")
print("  do commit %s: %d blobs lidos | fora do ls-tree regular: %s" % (REV[:12], BLOBS.n, dict(NAO_REGULAR)))
print("núcleo público: %d arquivos copiados | fora: %s | máscaras: %s | %d .md com notas omitidas | %.0f s" % (
    len(indice), dict(fora), dict(masc_total), n_md_filtrados, time.time() - t0))
(W / ("varredura_exclusoes_%s.json" % DST.name)).write_text(json.dumps(LOCAL_EXCL, ensure_ascii=False, indent=0), encoding="utf-8")
