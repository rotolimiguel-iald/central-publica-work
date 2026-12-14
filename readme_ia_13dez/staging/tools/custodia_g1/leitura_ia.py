# -*- coding: utf-8 -*-
"""leitura_ia.py — A CAMADA DE LEITURA PARA AS IAs (G1; 13/12/2026, claude-site-custodia).

Ordem do operador (13/12/2026), por bytes em work\\cunhagens_13out\\OPERADOR_13dez_melhorar_o_readme_signo_beta_tgl_anotacao_permanente_indice_
singular_portas_e_leitura_das_ias_teoremas_verbatim.txt (sha16 ce16443033c56c9c): o README como índice singular, com as portas e os mecanismos de
leitura para as IAs, sobretudo para os arquivos que o GitHub não renderiza, e os teoremas lidos por inteiro.

O que gera, DENTRO do espelho (TB), na pasta LEITURA/ (nome fixo, sem acento, pela regra da porta):
  LEITURA/LEIA_PRIMEIRO.md                 o guia: a ordem, os limites medidos dos leitores, a rota de cada arquivo grande, todas as partes
  LEITURA/LEITURA.json                     o resumo de máquina (o README o lê: blocos leitura_ia e teoremas; pinado no PINO_README.json)
  LEITURA/teoremas/MAPA.md                 o kernel na ordem em que entrou no espelho (versão a versão), com as listas do manifesto de provas
  LEITURA/teoremas/modulos/parte_NN.md     um verbete por módulo: caminho, versão, declarações, tamanho, URL raw, a primeira frase da docstring
  LEITURA/teoremas/enunciados/parte_NNN.md cada declaração: a docstring e o ENUNCIADO, com a prova elidida (o kernel prova; aqui se lê o que ele prova)
  LEITURA/avancos/parte_NN.md              os registros do core (um_absoluto.json), na ordem do próprio um.py: veredito, estatuto, diz, não diz, limites
  LEITURA/textos/<id>/parte_NN.md          os textos grandes cortados em partes de até PARTE_MAX bytes, nas quebras de linha, com a faixa de bytes e o
                                           sha256 da fonte: a concatenação do conteúdo das partes é a fonte, byte a byte

A régua: nada digitado. Os caminhos vêm do `git ls-files`; as URLs, do repo_raw_base do PORTA.json + quote; os números, do arquivo; as versões
dos módulos, do commit que os acrescentou ao espelho. Determinístico: as mesmas entradas dão os mesmos bytes (sem carimbo de hora nas partes;
o carimbo é a versão do selo e o sha256 de cada fonte). A extração dos enunciados é TEXTUAL (leitura do fonte .lean), não do kernel: a lista
auditada pelo kernel é o manifesto de provas; a cobertura entre as duas é medida e vai ao LEITURA.json.

Uso:  python leitura_ia.py --espelho <TB> [--saida <pasta>]   (sem --saida, escreve em <TB>/LEITURA)
      python leitura_ia.py --espelho <TB> --verificar         (regenera em memória e confere byte a byte com o disco; rc 1 se difere)
"""
import argparse
import bisect
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

A3 = "Um (absoluto) — Grande Atrator"
KERNEL = A3 + "/Lean/tgl_kernel/"
MANIFESTO = A3 + "/Lean/tgl_kernel_proof_manifest.json"
CORE = A3 + "/um_absoluto.json"
SELO = A3 + "/um_absoluto_selo.json"
PASTA = "LEITURA"
PARTE_MAX = 80000            # bytes de conteúdo por parte: abaixo do corte medido de ~100.000 caracteres por documento (leitor real, 19/09/2026)
LIMITE_GITHUB = 5 * 1024 * 1024
ORDEM_DO_OPERADOR_SHA16 = "ce16443033c56c9c"
CABECA_ATE = "---8<--- conteúdo verbatim da fonte a partir da linha seguinte ---8<---\n"

# Os textos que se cortam em partes, na ordem de leitura. (id, caminho, título EN · PT). O caminho com {v} é o da versão do selo.
TEXTOS = (
    ("estado", "ESTADO_ATUAL.md", "One page from the seal · uma página do selo"),
    ("texto_publico", "TEXTO_PUBLICO_{v}.md", "The public text of this version · o texto público desta versão"),
    ("arvore", A3 + "/A_PROVA_DA_QG_TGL_arvore.md", "The proof tree of quantum gravity, term by term · a árvore da prova"),
    ("forma_canonica", A3 + "/um_absoluto_forma_canonica.md", "The canonical form emitted by the rite · a forma canônica"),
    ("artigo_en", A3 + "/um_absoluto_en.txt", "The article Um: Absoluto, plain text (EN) · o artigo em texto (EN)"),
    ("artigo_pt", A3 + "/um_absoluto_pt.txt", "The article Um: Absoluto, plain text (PT) · o artigo em texto (PT)"),
    ("selo", SELO, "The seal: every sha256, the gate · o selo"),
    ("rito_stdout", A3 + "/rodadas/rodada_{v}_stdout.txt", "The rite of this version, its full transcript · a transcrição do rito"),
    ("fatoracao", "Genesis da Unificação/Artigos_fundadores/The_Factorization_of_Miguels_Constant_v2.tex",
     "The factorization β_TGL = α·√e and the notation α² → β_TGL · a fatoração e a convenção do signo"),
    ("artigo_a_tex", "O Custo Geométrico do Zero Absoluto — Haja Luz/paper_PT.tex", "Article A, LaTeX source · artigo A, fonte"),
    ("artigo_b_tex", "A Ponte-Einstein_Cartan_Miguel/A Ponte Einstein Cartan Miguel.tex", "Article B, LaTeX source · artigo B, fonte"),
    ("ledger", "LEDGER.md", "The ledger, append-only · o livro-razão"),
    ("atlas", A3 + "/memoria/TGL_ATLAS.md", "The Atlas of TGL (the dated memory) · o Atlas"),
)

# A rota de leitura dos arquivos grandes que NÃO se cortam (prefixo ou caminho -> rota EN · PT)
ROTAS = (
    (A3 + "/um.py", "the program itself: read it through what it materializes — the kernel (LEITURA/teoremas), the article (LEITURA/textos/artigo_*), the "
                    "registers of its core (LEITURA/avancos) — and through the function index secoes/um-py-funcoes.tsv (line and byte range of each "
                    "prove_*); whole: raw URL, `git clone` or the tarball · o programa: leia pelo que ele materializa e pelo índice de funções; inteiro: raw ou clone"),
    (CORE, "the world (every computed number): its registers with verdicts are cut in LEITURA/avancos; whole: raw or clone · o mundo: os registros em LEITURA/avancos"),
    (MANIFESTO, "the kernel audit (each name with its axioms): the statements are in LEITURA/teoremas; whole: raw or clone · a auditoria: os enunciados em LEITURA/teoremas"),
    (A3 + "/rodadas/tgl_kernel_", "build/audit logs of the kernel (not reading matter): raw or clone · registros de compilação: raw ou clone"),
    (A3 + "/quantum_pillar/", "GPU data of the quantum pillar: raw or clone · dados da GPU: raw ou clone"),
    (A3 + "/diferencas_", "the diff between two versions (history): raw or clone · a diferença entre versões: raw ou clone"),
    (A3 + "/um_absoluto_manifest.md", "the manifest of inputs: raw or clone · o manifesto de entradas: raw ou clone"),
    (A3 + "/MEMORIA_DA_LINHAGEM.md", "the dated diary of the lineage (history): raw or clone · o diário da linhagem: raw ou clone"),
    ("", "raw URL (PDF is served as application/octet-stream and is not read by chat readers: use the TXT/TeX beside it) · raw"),
)
GERADOS_NO_LACO = ("README.md", "TUNEL.json", "TUNEL.md", "PORTA.json", "PORTA.md", "llms.txt", "PRIMORDIAL.json", "PINO_README.json", "read-brief.md")


class Falha(SystemExit):
    pass


def sha256b(b):
    return hashlib.sha256(b).hexdigest()


def git(tb, *args):
    r = subprocess.run(["git", "-c", "core.quotepath=off", "-C", str(tb)] + list(args), capture_output=True)
    if r.returncode != 0:
        raise Falha("git %s falhou: %s" % (" ".join(args[:3]), r.stderr.decode("utf-8", "replace")[:300]))
    return r.stdout.decode("utf-8")


class Ctx:
    def __init__(self, tb):
        self.tb = Path(tb)
        porta = json.loads((self.tb / "PORTA.json").read_text(encoding="utf-8"))
        self.raw = porta["repo_raw_base"]
        if not self.raw.endswith("/"):
            raise Falha("repo_raw_base do PORTA.json sem a barra final: %r" % self.raw)
        selo = json.loads((self.tb / SELO).read_text(encoding="utf-8"))
        self.versao = selo.get("um_version")                                  # as mesmas chaves que primordial.py lê do selo
        self.pin = (selo.get("sha256") or {}).get("um.py") or ""
        if not re.fullmatch(r"[0-9a-f]{64}", self.pin):
            raise Falha("o sha256 do um.py não foi lido do selo (sha256/um.py)")
        if not (isinstance(self.versao, str) and re.fullmatch(r"v\d{3}", self.versao)):
            raise Falha("a versão do selo não foi lida: %r" % (self.versao,))
        # o índice do git: os arquivos rastreados (e os novos ainda não rastreados, fora de LEITURA/, para a custódia em curso)
        nomes = [x for x in git(self.tb, "ls-files", "-z").split("\0") if x]
        self.rastreados = [x for x in nomes if not x.startswith(PASTA + "/")]

    def url(self, path):
        return self.raw + urllib.parse.quote(path, safe="/")

    def ler(self, path):
        return (self.tb / path).read_bytes()


# ================================================================================================= os textos em partes
def cortar(b, maximo=PARTE_MAX):
    """Faixas [ini, fim) de no máximo `maximo` bytes, quebradas no último \\n da janela; uma linha maior que a janela quebra numa fronteira UTF-8."""
    faixas, i, n = [], 0, len(b)
    while i < n:
        fim = min(i + maximo, n)
        if fim < n:
            k = b.rfind(b"\n", i, fim)
            if k >= i:
                fim = k + 1
            else:
                while fim > i and (b[fim] & 0xC0) == 0x80:      # não cortar no meio de um caractere
                    fim -= 1
        faixas.append((i, fim))
        i = fim
    return faixas


def partes_de_texto(C, tid, path, titulo, saida):
    b = C.ler(path)
    sha = sha256b(b)
    faixas = cortar(b)
    base = "%s/textos/%s" % (PASTA, tid)
    out = {"id": tid, "titulo": titulo, "caminho": path, "url": C.url(path), "bytes": len(b), "sha256": sha, "partes": []}
    if len(faixas) == 1:
        return out, {}                       # cabe inteiro: a rota é a URL da própria fonte
    arqs = {}
    urls = [C.url("%s/parte_%02d.md" % (base, k + 1)) for k in range(len(faixas))]
    for k, (ini, fim) in enumerate(faixas):
        nome = "%s/parte_%02d.md" % (base, k + 1)
        cab = ("<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo %s -->\n"
               "# `%s` — part %d of %d · parte %d de %d\n\n"
               "%s\n\n"
               "- source · fonte: [`%s`](%s) — %d bytes, sha256 `%s`\n"
               "- this part · esta parte: bytes [%d, %d) of the source · da fonte\n"
               "- previous · anterior: %s · next · seguinte: %s · the guide · o guia: %s\n"
               "- the concatenation of the content of all parts, after the marker line below, is the source byte for byte · a concatenação do conteúdo é a fonte\n\n"
               % (C.versao, path.split("/")[-1], k + 1, len(faixas), k + 1, len(faixas), titulo, path, C.url(path), len(b), sha, ini, fim,
                  urls[k - 1] if k else "—", urls[k + 1] if k + 1 < len(faixas) else "—", C.url(PASTA + "/LEIA_PRIMEIRO.md"))) + CABECA_ATE
        conteudo = b[ini:fim]
        arqs[nome] = cab.encode("utf-8") + conteudo
        out["partes"].append({"arquivo": nome, "url": urls[k], "ini": ini, "fim": fim, "bytes_conteudo": fim - ini, "sha256_conteudo": sha256b(conteudo)})
    return out, arqs


# ================================================================================================= o kernel: os enunciados
RX_ITEM = re.compile(r"/-|--|\"")
RX_DECL = re.compile(r"^(?P<ind>[ \t]*)(?P<pre>(?:@\[[^\]\n]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|scoped|local)\s+)*)"
                     r"(?P<kw>theorem|lemma|def|abbrev|structure|class|inductive|instance|axiom|opaque)\b(?P<resto>[^\n]*)$", re.M)
RX_NOME = re.compile(r"\s*((?:«[^»]+»|[^\s:({\[⦃])+)")
RX_NS = re.compile(r"^[ \t]*(namespace|section|noncomputable[ \t]+section|end)\b[ \t]*([^\s-]*)", re.M)


def regioes(t):
    """[(ini, fim, tipo)] dos comentários e strings; tipo: doc (/--), moddoc (/-!), bloco (/-), linha (--), str. Comentários de bloco aninham."""
    out, i, n = [], 0, len(t)
    while True:
        m = RX_ITEM.search(t, i)
        if not m:
            break
        i = m.start()
        s = m.group(0)
        if s == "/-":
            tipo = "moddoc" if t.startswith("/-!", i) else ("doc" if t.startswith("/--", i) and not t.startswith("/--/", i) else "bloco")
            prof, j = 1, i + 2
            while j < n and prof:
                k1, k2 = t.find("/-", j), t.find("-/", j)
                if k2 < 0:
                    j = n
                    break
                if 0 <= k1 < k2:
                    prof += 1
                    j = k1 + 2
                else:
                    prof -= 1
                    j = k2 + 2
            out.append((i, j, tipo))
            i = j
        elif s == "--":
            j = t.find("\n", i)
            j = n if j < 0 else j
            out.append((i, j, "linha"))
            i = j
        else:
            j = i + 1
            while j < n and t[j] != '"':
                j += 2 if t[j] == "\\" else 1
            out.append((i, min(j + 1, n), "str"))
            i = min(j + 1, n)
    return out


class Mascara:
    def __init__(self, regs):
        self.regs = regs
        self.inis = [r[0] for r in regs]

    def dentro(self, pos):
        """True se pos está estritamente DENTRO de um comentário ou string (o início de um comentário não conta)."""
        k = bisect.bisect_right(self.inis, pos) - 1
        return k >= 0 and self.regs[k][0] < pos < self.regs[k][1]

    def regiao_em(self, pos):
        k = bisect.bisect_right(self.inis, pos) - 1
        if k >= 0 and self.regs[k][0] <= pos < self.regs[k][1]:
            return self.regs[k]
        return None


def _fim_assinatura(t, ini, lim, M):
    """A posição do primeiro `:=` ou `where` de nível zero em [ini, lim), fora de comentários e strings; None se não houver."""
    prof, i = 0, ini
    abre, fecha = "([{⟨⦃", ")]}⟩⦄"
    while i < lim:
        r = M.regiao_em(i)
        if r:
            i = r[1]
            continue
        ch = t[i]
        if ch in abre:
            prof += 1
        elif ch in fecha:
            prof = max(0, prof - 1)
        elif prof == 0:
            if t.startswith(":=", i):
                return i
            if t.startswith("where", i) and (i == 0 or not (t[i - 1].isalnum() or t[i - 1] in "_.'")) and (i + 5 >= len(t) or not (t[i + 5].isalnum() or t[i + 5] in "_'")):
                return i
        i += 1
    return None


def declaracoes(t):
    """Os itens de um arquivo .lean: (tipo, nome_completo, docstring, enunciado, prova_elidida). Leitura textual."""
    regs = regioes(t)
    M = Mascara(regs)
    linhas = [0] + [m.end() for m in re.finditer(r"\n", t)]
    # os inícios de item no nível zero (coluna 0, fora de comentário; o início de um comentário de doc conta como início de item)
    inicios = [o for o in linhas if o < len(t) and not t[o].isspace() and not M.dentro(o)]
    # namespaces
    pilha, eventos = [], []
    for m in RX_NS.finditer(t):
        if not M.dentro(m.start()) and M.regiao_em(m.start()) is None:
            eventos.append((m.start(), m.group(1), m.group(2)))
    ev_i = 0
    docs = [r for r in regs if r[2] == "doc"]
    doc_fins = [r[1] for r in docs]
    out = []
    for m in RX_DECL.finditer(t):
        p = m.start()
        if M.dentro(p) or M.regiao_em(p) is not None:
            continue
        while ev_i < len(eventos) and eventos[ev_i][0] < p:
            _, kw, nm = eventos[ev_i]
            if kw == "namespace":
                pilha.append(nm)
            elif kw.endswith("section"):
                pilha.append(None)
            elif kw == "end" and pilha:
                pilha.pop()
            ev_i += 1
        kw = m.group("kw")
        mn = RX_NOME.match(m.group("resto"))
        nome = mn.group(1) if (mn and kw != "instance") else ""
        if kw == "instance":
            mi = re.match(r"\s*(?:\(priority[^)]*\)\s*)?((?:[A-Za-z_][\w'.]*))\s*(?=:|\(|\[|\{)", m.group("resto"))
            nome = mi.group(1) if mi else "(instance)"
        if nome and nome != "(instance)":
            nome = nome[len("_root_."):] if nome.startswith("_root_.") else ".".join([x for x in pilha if x] + [nome])
        # a docstring imediatamente antes (só espaço e atributos entre elas)
        doc = ""
        k = bisect.bisect_right(doc_fins, p) - 1
        if k >= 0:
            entre = t[docs[k][1]:p]
            if re.fullmatch(r"\s*(?:@\[[^\]]*\]\s*)*", entre):
                doc = t[docs[k][0] + 3:docs[k][1] - 2].strip()
        # o limite do item: o próximo início de item no nível zero depois da linha da declaração
        lfim = t.find("\n", p)
        lfim = len(t) if lfim < 0 else lfim
        j = bisect.bisect_right(inicios, lfim)
        lim = inicios[j] if j < len(inicios) else len(t)
        ind = len(m.group("ind"))
        if ind:                                                 # declaração indentada (mutual, seção indentada): o limite é a próxima linha de indentação ≤
            mm = re.compile(r"\n[ \t]{0,%d}(?=\S)" % ind).search(t, lfim)
            lim = min(lim, mm.start() + 1) if mm else lim
        corpo = t[p:lim].rstrip()
        elidida = False
        if kw in ("theorem", "lemma"):
            f = _fim_assinatura(t, p, lim, M)
            if f is not None:
                corpo, elidida = t[p:f].rstrip() + " := …", True
        elif kw in ("def", "abbrev", "instance", "opaque"):
            if len(corpo) > 900:
                f = _fim_assinatura(t, p, lim, M)
                if f is not None:
                    corpo, elidida = t[p:f].rstrip() + (" := …" if t.startswith(":=", f) else " where …"), True
        if len(corpo) > 4000:
            corpo, elidida = corpo[:4000].rstrip() + " …", True
        out.append((kw, nome or "(anonymous)", doc, corpo, elidida))
    return out


def doc_do_modulo(t):
    for i, j, tipo in regioes(t):
        if tipo == "moddoc":
            return t[i + 3:j - 2].strip()
    return ""


def primeira_frase(s, n=300):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    corte = s.rfind(". ", 0, n)
    return (s[:corte + 1] if corte > 80 else s[:n].rstrip()) + " …"


def versoes_de_entrada(C):
    """{caminho: 'vNNN'} da versão do commit que ACRESCENTOU cada arquivo do kernel ao espelho (o mais antigo); sem versão no assunto: 'antes de v212'."""
    s = git(C.tb, "log", "--diff-filter=A", "--format=@@%s", "--name-only", "--", KERNEL.rstrip("/"))
    out, atual = {}, None
    for linha in s.splitlines():
        if linha.startswith("@@"):
            mv = re.search(r"\bv(\d{3})\b", linha)
            atual = "v" + mv.group(1) if mv else "antes de v212"
        elif linha.strip():
            out[linha.strip()] = atual            # o log vem do mais novo ao mais velho: a última atribuição é o acréscimo mais antigo
    return out


def chave_versao(v):
    m = re.fullmatch(r"v(\d{3})", v)
    return int(m.group(1)) if m else 0


def kernel(C):
    arqs = sorted(x for x in C.rastreados if x.startswith(KERNEL) and x.endswith(".lean"))
    novos = sorted(x for x in (str(p.relative_to(C.tb)).replace("\\", "/") for p in (C.tb / KERNEL).rglob("*.lean")) if x not in set(arqs))
    arqs = sorted(set(arqs) | set(novos))
    ver = versoes_de_entrada(C)
    mods = []
    for a in arqs:
        b = C.ler(a)
        t = b.decode("utf-8", "replace").replace("\r\n", "\n")
        rel = a[len(KERNEL):]
        eh_auditoria = rel == "TGL/Audit.lean"
        decls = [] if eh_auditoria else declaracoes(t)
        mods.append({"caminho": a, "rel": rel, "modulo": rel[:-5].replace("/", "."), "versao": ver.get(a, C.versao), "bytes": len(b), "sha256": sha256b(b),
                     "url": C.url(a), "doc": doc_do_modulo(t), "decls": decls, "auditoria": eh_auditoria})
    mods.sort(key=lambda m: (chave_versao(m["versao"]), m["rel"]))
    return mods


def bloco_md_do_modulo(m):
    linhas = ["### `%s` · %s · %d declarations · [raw](%s)" % (m["modulo"], m["versao"], len(m["decls"]), m["url"]), ""]
    if m["auditoria"]:
        linhas += ["The audit list of the kernel (`#print axioms` for every named declaration): not statements; read it raw. "
                   "· A lista da auditoria do kernel; leia pelo raw.", ""]
    if m["doc"]:
        d = m["doc"] if len(m["doc"]) <= 3000 else m["doc"][:3000].rstrip() + " …"
        linhas += ["> " + x if x.strip() else ">" for x in d.splitlines()] + [""]
    for kw, nome, doc, corpo, elidida in m["decls"]:
        linhas.append("**%s** `%s`%s" % (kw, nome, " (proof elided · prova elidida)" if elidida and kw in ("theorem", "lemma") else ""))
        if doc:
            dd = doc if len(doc) <= 2500 else doc[:2500].rstrip() + " …"
            linhas += ["", "> " + dd.replace("\n", "\n> ")]
        cerca = "````" if "```" in corpo else "```"
        linhas += ["", cerca + "lean", corpo, cerca, ""]
    return "\n".join(linhas) + "\n"


def empacotar(blocos, maximo=PARTE_MAX):
    """Agrupa blocos (texto) em partes de até `maximo` bytes sem partir um bloco (um bloco maior que o máximo fica sozinho, cortado nas linhas)."""
    partes, atual, n = [], [], 0
    for blk in blocos:
        b = len(blk.encode("utf-8"))
        if atual and n + b > maximo:
            partes.append(atual)
            atual, n = [], 0
        if b > maximo:
            bb = blk.encode("utf-8")
            for ini, fim in cortar(bb, maximo):
                partes.append([bb[ini:fim].decode("utf-8")])
            continue
        atual.append(blk)
        n += b
    if atual:
        partes.append(atual)
    return partes


def cobertura(C, mods):
    """Quanto dos nomes do manifesto de provas (auditados pelo kernel) a leitura textual encontrou, e vice-versa. Nomes gerados pelo Lean ficam fora."""
    try:
        rel = json.loads(C.ler(MANIFESTO).decode("utf-8"))["axiom_report"]
    except Exception as e:  # noqa: BLE001
        return {"erro": "manifesto ilegível: %s" % type(e).__name__}
    gerado = re.compile(r"(\._|\.eq_\d|\.match_|\.proof_|_simp|\.inj$|\.injEq$|\.sizeOf_spec|\.rec$|\.recOn$|\.casesOn$|\.noConfusion|\.mk\.|\._sunfold|\.brecOn|\.below|\._unary|\.eq_def|\.induct|\.ctorIdx)")
    aud = {k for k in rel if not gerado.search(k)}
    achados = {nome for m in mods for _, nome, _, _, _ in m["decls"] if not nome.startswith("(")}
    return {"nomes_no_manifesto": len(rel), "nomes_do_manifesto_sem_os_gerados_pelo_lean": len(aud), "nomes_extraidos_do_fonte": len(achados),
            "extraidos_que_estao_no_manifesto": len(achados & aud), "do_manifesto_achados_na_extracao": len(aud & achados),
            "nota": "a extração é textual; o que o kernel audita é o manifesto (axiom_report). Nomes do manifesto que a extração não acha: os de "
                    "instâncias anônimas, os gerados por macro e os de seções com `open ... in`; nomes extraídos fora do manifesto: o que não é auditado "
                    "por nome (privados, provas de exemplo)"}


# ================================================================================================= os avanços: os registros do core
def avancos(C):
    core = json.loads(C.ler(CORE).decode("utf-8"))["core"]
    blocos, n_reg = [], 0
    for k, v in core.items():
        if not isinstance(v, dict) or not isinstance(v.get("verdict"), str):
            continue
        n_reg += 1
        mv = re.search(r"_v(\d{3})\b", k)
        linhas = ["### `%s`%s" % (k, (" · v" + mv.group(1)) if mv else ""), "", "- verdict · veredito: `%s`" % v["verdict"]]
        for campo, rot in (("estatuto", "status · estatuto"), ("status", "status")):
            if isinstance(v.get(campo), str) and v[campo].strip():
                linhas.append("- %s: %s" % (rot, re.sub(r"\s+", " ", v[campo]).strip()))
                break
        for campo, rot in (("diz", "says · diz"), ("nao_diz", "does not say · não diz"), ("limites", "limits · limites")):
            lst = v.get(campo)
            if isinstance(lst, list) and lst:
                linhas.append("- %s:" % rot)
                linhas += ["  - " + re.sub(r"\s+", " ", str(x)).strip() for x in lst]
        blocos.append("\n".join(linhas) + "\n\n")
    return blocos, n_reg


# ================================================================================================= a montagem
def cabecalho_md(C, titulo, k, n, sobre, ant, seg):
    return ("<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo %s -->\n"
            "# %s — part %d of %d · parte %d de %d\n\n%s\n\n- previous · anterior: %s · next · seguinte: %s · the guide · o guia: %s\n\n---\n\n"
            % (C.versao, titulo, k, n, k, n, sobre, ant or "—", seg or "—", C.url(PASTA + "/LEIA_PRIMEIRO.md")))


def serie(C, pasta, titulo, sobre, grupos, largura=2):
    """Escreve uma série de partes .md; devolve (arquivos {nome: bytes}, lista de partes)."""
    n = len(grupos)
    nomes = ["%s/%s/parte_%0*d.md" % (PASTA, pasta, largura, k + 1) for k in range(n)]
    urls = [C.url(x) for x in nomes]
    arqs, lst = {}, []
    for k, g in enumerate(grupos):
        corpo = "".join(g)
        txt = cabecalho_md(C, titulo, k + 1, n, sobre, urls[k - 1] if k else None, urls[k + 1] if k + 1 < n else None) + corpo
        b = txt.encode("utf-8")
        arqs[nomes[k]] = b
        lst.append({"arquivo": nomes[k], "url": urls[k], "bytes": len(b)})
    return arqs, lst


def rota_de(path):
    for pref, rota in ROTAS:
        if pref and (path == pref or path.startswith(pref)):
            return rota
    return ROTAS[-1][1]


def gerar(C):
    arqs = {}
    # 1. os textos
    textos = []
    for tid, path, tit in TEXTOS:
        p = path.replace("{v}", C.versao)
        if not (C.tb / p).is_file():
            continue
        info, a = partes_de_texto(C, tid, p, tit, None)
        arqs.update(a)
        textos.append(info)
    # 2. o kernel
    mods = kernel(C)
    vers = []
    for m in mods:
        if not vers or vers[-1]["versao"] != m["versao"]:
            vers.append({"versao": m["versao"], "modulos": 0, "declaracoes": 0})
        vers[-1]["modulos"] += 1
        vers[-1]["declaracoes"] += len(m["decls"])
    blocos_mod = ["- `%s` — %s — %d decl. — %s B — [raw](%s)%s\n" % (m["modulo"], m["versao"], len(m["decls"]), format(m["bytes"], ","), m["url"],
                                                                      (" — " + primeira_frase(m["doc"])) if m["doc"] else "") for m in mods]
    g_mod = empacotar(blocos_mod)
    a_mod, l_mod = serie(C, "teoremas/modulos", "The modules of the kernel · os módulos do kernel",
                         "One entry per module, in the order in which the modules entered this mirror (custody version), then by path. "
                         "· Um verbete por módulo, na ordem em que entraram no espelho.", g_mod)
    arqs.update(a_mod)
    blocos_en = [bloco_md_do_modulo(m) for m in mods]
    g_en = empacotar(blocos_en)
    a_en, l_en = serie(C, "teoremas/enunciados", "The statements of the kernel · os enunciados do kernel",
                       "Every declaration of every module: its docstring and its STATEMENT, with the proof elided (`:= …`). The kernel proves; here you read "
                       "what it proves. Textual reading of the .lean sources (the audited list is the proof manifest). · Cada declaração com a docstring e o "
                       "enunciado; a prova elidida.", g_en, largura=3)
    arqs.update(a_en)
    # em que partes cai cada versão
    pos_mod, pos_en, acc_m, acc_e = {}, {}, 0, 0
    for k, g in enumerate(g_mod):
        for _ in g:
            v = mods[acc_m]["versao"]
            pos_mod.setdefault(v, [k + 1, k + 1])[1] = k + 1
            acc_m += 1
    for k, g in enumerate(g_en):
        for _ in g:
            if acc_e < len(mods):
                v = mods[acc_e]["versao"]
                pos_en.setdefault(v, [k + 1, k + 1])[1] = k + 1
            acc_e += 1
    for x in vers:
        x["partes_modulos"] = pos_mod.get(x["versao"])
        x["partes_enunciados"] = pos_en.get(x["versao"])
    por_tipo = {}
    for m in mods:
        for kw, *_ in m["decls"]:
            por_tipo[kw] = por_tipo.get(kw, 0) + 1
    man = json.loads(C.ler(MANIFESTO).decode("utf-8"))
    cob = cobertura(C, mods)
    # 3. os avanços
    blocos_av, n_reg = avancos(C)
    g_av = empacotar(blocos_av)
    a_av, l_av = serie(C, "avancos", "The registers of the core, in um.py's own order · os registros do core",
                       "Every register of `um_absoluto.json` that carries a verdict, in the order in which um.py writes them: the verdict string, the status as "
                       "written, and, where the register has them, what it says, what it does not say and its limits. Read from the core of the seal; nothing "
                       "typed. NOT_FALSIFIED ≠ CONFIRMED. · Os registros com veredito, na ordem do próprio um.py.", g_av)
    arqs.update(a_av)
    # 4. o mapa dos teoremas
    mapa = mapa_md(C, vers, l_mod, l_en, man, cob, por_tipo, len(mods))
    arqs[PASTA + "/teoremas/MAPA.md"] = mapa.encode("utf-8")
    # 5. os grandes
    grandes = []
    tamanhos = {}
    for p in C.rastreados:
        if p in GERADOS_NO_LACO:
            continue
        try:
            tamanhos[p] = (C.tb / p).stat().st_size
        except OSError:
            continue
    cortados = {t["caminho"]: t for t in textos}
    for p, nb in sorted(tamanhos.items(), key=lambda x: (-x[1], x[0])):
        if nb <= 1024 * 1024 and p not in cortados:
            continue
        t = cortados.get(p)
        grandes.append({"caminho": p, "bytes": nb, "url": C.url(p), "renderiza_no_github": nb <= LIMITE_GITHUB,
                        "rota": ("cut in %d parts · cortado em %d partes: LEITURA/textos/%s" % (len(t["partes"]), len(t["partes"]), t["id"])) if t and t["partes"]
                        else ("whole · inteiro (fits one read · cabe numa leitura)" if t else rota_de(p))})
    resumo = {
        "schema": "LEITURA_IA_V1",
        "gerador": "tools/custodia_g1/leitura_ia.py",
        "ordem_do_operador_sha16": ORDEM_DO_OPERADOR_SHA16,
        "versao": C.versao,
        "pin_um_py": C.pin,
        "parte_max_bytes": PARTE_MAX,
        "guia": {"arquivo": PASTA + "/LEIA_PRIMEIRO.md", "url": C.url(PASTA + "/LEIA_PRIMEIRO.md")},
        "limites_medidos": {"corte_por_documento_caracteres": 100000, "recusa_acima_de_bytes": 10 * 1024 * 1024, "github_nao_renderiza_acima_de_bytes": LIMITE_GITHUB,
                            "pdf_raw": "application/octet-stream: não lido por leitores de chat", "medido_em": "19/09/2026 (leitor real); 5 MB do GitHub medido em 03/09/2026"},
        "textos": textos,
        "teoremas": {"mapa": {"arquivo": PASTA + "/teoremas/MAPA.md", "url": C.url(PASTA + "/teoremas/MAPA.md")}, "modulos": len(mods),
                     "arquivos_lean_do_kernel": len(mods), "declaracoes_extraidas": sum(len(m["decls"]) for m in mods), "por_tipo": dict(sorted(por_tipo.items())),
                     "partes_modulos": l_mod, "partes_enunciados": l_en, "versoes": vers, "cobertura": cob,
                     "manifesto": {"declaracoes_auditadas": len(man.get("axiom_report", {})), "incondicionais": man.get("unconditional_kernel_theorems", []),
                                   "condicionais": man.get("conditional_kernel_theorems", []), "conhecidos_externos": man.get("external_known_theorems", []),
                                   "obrigacoes_abertas": man.get("open_witness_obligations", []), "nao_afirmado": man.get("not_claimed", [])}},
        "avancos": {"registros": n_reg, "partes": l_av},
        "grandes": grandes,
    }
    guia = guia_md(C, resumo)
    arqs[PASTA + "/LEIA_PRIMEIRO.md"] = guia.encode("utf-8")
    resumo["arquivos"] = {k: {"bytes": len(v), "sha256": sha256b(v)} for k, v in sorted(arqs.items())}
    arqs[PASTA + "/LEITURA.json"] = (json.dumps(resumo, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    return arqs, resumo


def lk(nome, url):
    return "[%s](%s)" % (nome, url)


def faixa(par, lst):
    if not par:
        return "—"
    a, b = par
    return lk("%d" % a, lst[a - 1]["url"]) if a == b else "%s–%s" % (lk("%d" % a, lst[a - 1]["url"]), lk("%d" % b, lst[b - 1]["url"]))


def mapa_md(C, vers, l_mod, l_en, man, cob, por_tipo, n_mods):
    L = ["<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo %s -->" % C.versao,
         "# The theorems of TGL — the map · os teoremas da TGL — o mapa",
         "",
         "**What this is.** The kernel of `um.py` (Lean 4 + mathlib, materialized in `%s`) in the order in which its modules entered this mirror, "
         "custody by custody: the concatenation of ideas in the order they were proved. Three layers, each readable whole by a chat reader "
         "(every part ≤ %s bytes): the **modules** (one entry each), the **statements** (every declaration with its docstring; proofs elided) and, "
         "beneath them, the `.lean` files themselves (raw). *O kernel na ordem em que entrou no espelho: módulos, enunciados, e os .lean.*"
         % (KERNEL.rstrip("/"), format(PARTE_MAX, ",")),
         "",
         "**Status.** `[REAL]` the kernel audits %s declarations by `#print axioms` (the proof manifest, all in the trio {propext, Classical.choice, "
         "Quot.sound}); this map reads %s `.lean` modules and extracts %s declarations from the source text. PROVED = validity in the kernel; "
         "CONFIRMED is accreditation and is not the machine's word (`TheReservedConfirmation.lean`)."
         % (format(len(man.get("axiom_report", {})), ","), format(n_mods, ","), format(sum(v["declaracoes"] for v in vers), ",")),
         "",
         "Declarations by kind · por tipo: " + " · ".join("%s %s" % (k, format(v, ",")) for k, v in sorted(por_tipo.items(), key=lambda x: -x[1])),
         "",
         "## The kernel version by version · versão a versão",
         "",
         "| entered the mirror in · entrou na | modules | declarations | modules, parts | statements, parts |",
         "|---|---:|---:|---|---|"]
    for v in vers:
        L.append("| %s | %d | %s | %s | %s |" % (v["versao"], v["modulos"], format(v["declaracoes"], ","), faixa(v["partes_modulos"], l_mod), faixa(v["partes_enunciados"], l_en)))
    L += ["", "All parts · todas as partes: modules " + " · ".join(lk("%d" % (k + 1), x["url"]) for k, x in enumerate(l_mod)),
          "", "statements " + " · ".join(lk("%d" % (k + 1), x["url"]) for k, x in enumerate(l_en)), ""]
    for titulo, chave in (("Unconditional kernel theorems (the proof manifest) · teoremas incondicionais", "unconditional_kernel_theorems"),
                          ("Conditional kernel theorems · condicionais", "conditional_kernel_theorems"),
                          ("External theorems known from the literature, named · conhecidos, nomeados [KNOWN]", "external_known_theorems"),
                          ("Open witness obligations · obrigações abertas [OPEN]", "open_witness_obligations"),
                          ("Not claimed · não afirmado", "not_claimed")):
        lst = man.get(chave) or []
        L += ["## " + titulo, ""] + ["- `%s`" % x if re.fullmatch(r"[\w.'«»]+", str(x)) else "- " + str(x) for x in lst] + [""]
    L += ["## How the extraction was measured · a cobertura medida", "", "```json", json.dumps(cob, ensure_ascii=False, indent=1), "```", ""]
    return "\n".join(L)


def guia_md(C, R):
    T = R["teoremas"]
    L = ["<!-- LEITURA · gerado por tools/custodia_g1/leitura_ia.py; não editar · selo %s -->" % C.versao,
         "# How to read all of it · como ler tudo",
         "",
         "**For AI readers and for people.** This repository is read through raw URLs: every link below is absolute, percent-encoded and generated "
         "from `git ls-files` — never guess a folder name. Every file that a chat reader cannot take whole is either **cut in parts** here (each part "
         "≤ %s bytes, cut at line breaks, with its byte range and the sha256 of the source) or given its **route**. *Para leitores de IA e pessoas: "
         "tudo por URL raw; o que não cabe numa leitura está cortado em partes ou tem a sua rota.*" % format(PARTE_MAX, ","),
         "",
         "## The limits of readers, measured · os limites medidos",
         "",
         "- a real chat reader cuts near **100,000 characters per document** and refuses above **10 MB** (measured 19/09/2026);",
         "- GitHub's viewer does not render files above **~5 MB**: the blob page opens (HTTP 200) and looks EMPTY — never conclude that a file is missing; "
         "fetch the raw URL and check its sha256 against the seal;",
         "- PDF on the raw host is served as `application/octet-stream` and chat readers do not read it: read the TXT or TeX beside it;",
         "- GitHub raw and Zenodo honour HTTP `Range` (206): tools that can send headers may read any file in pieces (`curl -r 0-999999 …`).",
         "",
         "## The order · a ordem",
         "",
         "1. the `README.md` (the single index) — and, in it, **the note on the sign**: the coupling is written **β_TGL**; `α²`, `α₂`, `ALPHA2` in older "
         "material are the OLD NAME of the same coupling, never the square of the fine-structure constant;",
         "2. `read-brief.md` and the eight parts in `secoes/` (the theory in short parts, sources verbatim);",
         "3. **the theorems**: %s (version by version), then the modules (%d parts), then the statements (%d parts), then the `.lean` files;"
         % (lk("LEITURA/teoremas/MAPA.md", T["mapa"]["url"]), len(T["partes_modulos"]), len(T["partes_enunciados"])),
         "4. **the advances**: the %d registers of the core with their verdicts, in um.py's own order (%d parts, below);" % (R["avancos"]["registros"], len(R["avancos"]["partes"])),
         "5. the texts below, whole or in parts; 6. `TUNEL.json` for every file of the repository (URL, size, hash).",
         "",
         "## The theorems · os teoremas",
         "",
         "- the map: %s — %d modules, %s declarations extracted from the source; the kernel audits %s names (the proof manifest)."
         % (lk("MAPA.md", T["mapa"]["url"]), T["modulos"], format(T["declaracoes_extraidas"], ","), format(T["manifesto"]["declaracoes_auditadas"], ",")),
         "- modules, parts: " + " · ".join(lk("%d" % (k + 1), x["url"]) for k, x in enumerate(T["partes_modulos"])),
         "- statements, parts: " + " · ".join(lk("%d" % (k + 1), x["url"]) for k, x in enumerate(T["partes_enunciados"])),
         "",
         "## The advances · os avanços (the registers of the core)",
         "",
         "- parts: " + " · ".join(lk("%d" % (k + 1), x["url"]) for k, x in enumerate(R["avancos"]["partes"])),
         "",
         "## The texts · os textos",
         "",
         "| text · texto | source · fonte | size | read it · leia |",
         "|---|---|---:|---|"]
    for t in R["textos"]:
        leia = (" · ".join(lk("%d" % (k + 1), p["url"]) for k, p in enumerate(t["partes"]))) if t["partes"] else lk("whole · inteiro", t["url"])
        L.append("| %s | [`%s`](%s) | %s B | %s |" % (t["titulo"], t["caminho"].split("/")[-1], t["url"], format(t["bytes"], ","), leia))
    L += ["", "## Every file above 1 MB, and its route · todo arquivo acima de 1 MB e a sua rota", "",
          "| file · arquivo | size | GitHub renders? | route · rota |", "|---|---:|:---:|---|"]
    for g in R["grandes"]:
        L.append("| [`%s`](%s) | %s B | %s | %s |" % (g["caminho"], g["url"], format(g["bytes"], ","), "yes" if g["renderiza_no_github"] else "**no**", g["rota"]))
    L += ["", "## Whole, by tools · inteiro, por ferramenta", "",
          "```bash",
          "git clone --depth 1 %s" % ("https://github.com/" + "/".join(C.raw.split("/")[3:5])),
          "curl -L -o um.py \"%s\"" % C.url(A3 + "/um.py"),
          "```",
          "",
          "*Generated by `tools/custodia_g1/leitura_ia.py` from the seal %s (um.py `%s`). NOT_FALSIFIED ≠ CONFIRMED.*" % (C.versao, C.pin[:16]),
          ""]
    return "\n".join(L)


# ================================================================================================= escrever e conferir
def escrever(saida, arqs, raiz_rel=PASTA):
    saida = Path(saida)
    escritos, iguais, removidos = 0, 0, 0
    alvo = {saida / k[len(raiz_rel) + 1:]: v for k, v in arqs.items()}
    for p, b in sorted(alvo.items()):
        p.parent.mkdir(parents=True, exist_ok=True)
        if p.is_file() and p.read_bytes() == b:
            iguais += 1
            continue
        tmp = p.with_name(p.name + ".tmp")
        tmp.write_bytes(b)
        if tmp.stat().st_size != len(b):
            raise Falha("escrita incompleta: %s" % p)
        os.replace(tmp, p)
        escritos += 1
    # o que sobrou de uma geração anterior (uma parte a mais) sai: a pasta é inteira gerada
    if saida.is_dir():
        for p in sorted(saida.rglob("*")):
            if p.is_file() and p not in alvo and p.name not in ("PORTA.md", "PORTA.json"):
                p.unlink()
                removidos += 1
    return escritos, iguais, removidos


def main(argv=None):
    ap = argparse.ArgumentParser(description="a camada de leitura para as IAs (LEITURA/)")
    ap.add_argument("--espelho", required=True)
    ap.add_argument("--saida", help="pasta de saída (padrão: <espelho>/LEITURA)")
    ap.add_argument("--verificar", action="store_true")
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    C = Ctx(a.espelho)
    arqs, R = gerar(C)
    saida = Path(a.saida) if a.saida else C.tb / PASTA
    if a.verificar:
        dif = [k for k, v in arqs.items() if not (saida / k[len(PASTA) + 1:]).is_file() or (saida / k[len(PASTA) + 1:]).read_bytes() != v]
        print("LEITURA %s: %d arquivos, %d diferem" % ("CONFERE" if not dif else "DIFERE", len(arqs), len(dif)))
        for x in dif[:8]:
            print("  ✗ " + x)
        return 0 if not dif else 1
    e, i, r = escrever(saida, arqs)
    T = R["teoremas"]
    print("LEITURA %s: %d arquivos (%d escritos, %d iguais, %d removidos), %s bytes" % (C.versao, len(arqs), e, i, r, format(sum(len(v) for v in arqs.values()), ",")))
    print("  textos: %d (%d cortados, %d partes) · kernel: %d módulos, %s declarações, %d partes de módulos, %d de enunciados · avanços: %d registros, %d partes"
          % (len(R["textos"]), sum(1 for t in R["textos"] if t["partes"]), sum(len(t["partes"]) for t in R["textos"]), T["modulos"],
             format(T["declaracoes_extraidas"], ","), len(T["partes_modulos"]), len(T["partes_enunciados"]), R["avancos"]["registros"], len(R["avancos"]["partes"])))
    print("  cobertura: %s" % json.dumps({k: v for k, v in T["cobertura"].items() if k != "nota"}, ensure_ascii=False))
    print("  LEITURA.json sha16 %s" % sha256b(arqs[PASTA + "/LEITURA.json"])[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main())
