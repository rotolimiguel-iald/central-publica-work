# -*- coding: utf-8 -*-
"""A FOTOGRAFIA DO P4 (27/11/2026, claude-site-custodia, C18 v415, P0d, peça G2; desejo da gerência c1).

No P5, com IALD_C18_P5=so_portoes, o C18 só roda os portões, os publicar_*, llms_site, sitemap, manifesto e subir_ensaio: não regera o que
o P4 inspecionou. A fotografia amarra as duas pontas. No fim do P4 ela grava o sha256 dos três INDICE_PUBLICO.json (central-publica,
central-publica-work e central-publica-bancada), o do um.acom de estágio e o do um_acom_info.json do estágio
(v3.0_bancada\\central_publica\\acom\\), e a árvore de v3.0\\central: cada arquivo com o sha256 e o resumo, pela MESMA função das guardas
(resumo_da_arvore do conferidor por dentro, importada de W por caminho, conferida contra o algoritmo da §1.4). No começo do C18 o G1
(publica.py) tira a fotografia de agora e a compara com a gravada: qualquer diferença, ou a fotografia ausente ou ilegível, PARA, e nada roda.

Uso:
  fotografia_c18.py gravar <arquivo>     tira a fotografia e a grava em <arquivo>. Recusa: o arquivo já existe; a pasta dele não existe; ele
                                         fica dentro do que a fotografia tira (os três preparos, o estágio do um.acom, v3.0\\central), do site
                                         (v3.0) ou de W (a esteira o publicaria).
  fotografia_c18.py conferir <arquivo>   tira a fotografia de agora, compara com a gravada e imprime o que mudou.
Raízes: as do G1 (caminhos.py: CEN, PUB, BANC e SITE; G1_RAIZ_<NOME> as troca em ensaios). Só lê, salvo o <arquivo> do gravar.
Exit: 0 gravada, ou igual; 1 mudou; 2 uso errado, fotografia ausente, ilegível ou fora da forma, ou destino recusado; 3 o estado de agora
não se lê (arquivo da fotografia ausente no gravar, pasta que não se lista, link de pasta, conferidor de W que não carrega ou que não dá o
algoritmo da §1.4). Precedência 2 > 3 > 1 > 0.
O que sai na tela e no recibo: as chaves dos itens, sha256, tamanhos e contagens. Os caminhos de v3.0\\central nunca vão ao recibo do G1 (que
é público): lá a árvore vai em contagens (novos, sumidos, mudados). Na tela do conferir saem os caminhos sumidos ou mudados, que já estavam na
fotografia (o P4 os inspecionou), salvo o que casa os padrões canônicos CONVITE ou ACOMP_MEMBRO do conferidor por dentro (§1.1 do brief do
P0b), que sai como «(caminho protegido)»; o arquivo NOVO, que o P4 não viu, só é contado. Para a lista dele, grave outra fotografia numa
pasta privada e compare as duas listas."""
import hashlib
import importlib.util
import json
import logging
import os
import re
import sys
from datetime import datetime
from pathlib import Path

try:
    from .caminhos import Caminhos
except ImportError:                     # rodado como script: o mesmo caminhos.py do pacote, carregado pelo caminho (vale também com python -I)
    _spec = importlib.util.spec_from_file_location("_g1_fotografia_caminhos", str(Path(__file__).resolve().parent / "caminhos.py"))
    _cam = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_cam)
    Caminhos = _cam.Caminhos

# AO LADO (27/11/2026, claude-site-custodia, P0d2; MENOR (b) do verificador G2 do P0d): era «.../v1»; a v2 traz as partes do índice
SCHEMA = "iald.custodia_g1.fotografia_c18/v2"
REPOS = ("central-publica", "central-publica-work", "central-publica-bancada")
CHAVE_ARVORE = "arvore/central"
CHAVES = tuple("indice_publico/" + r for r in REPOS) + ("acom_estagio/um.acom", "acom_estagio/um_acom_info.json", CHAVE_ARVORE)
# AO LADO (27/11/2026, claude-site-custodia, P0d2; MENOR (b) do verificador G2 do P0d, ratificado pela gerência c1 para os TRÊS preparos): as
# partes do índice (INDICE_PUBLICO_PARTES/), que são o que o push leva quando o índice é fatiado, entram como árvores OPCIONAIS: a pasta
# ausente é estado legítimo (gravada como ausente); aparecer, sumir ou mudar dá MUDOU.
CHAVES_PARTES = tuple("indice_publico_partes/" + r for r in REPOS)
CHAVES_TODAS = CHAVES + CHAVES_PARTES
# AO LADO (27/11/2026, P0d2; MENOR (a)): a lista BRANCA dos destinos do gravar (nomes da 1ª pasta sob PUB), além do temporário do sistema
RX_DESTINO_PRIVADO = re.compile(r"^(_registros_privados_.+|_nao_publicar)$")
HEX64 = re.compile(r"[0-9a-f]{64}")
OK, MUDOU, CEGO, FALHA = 0, 1, 2, 3
MAX_CAMINHOS_NA_TELA = 200


class FotografiaErro(Exception):
    """A fotografia gravada ausente, ilegível ou fora da forma, ou o destino do gravar recusado (exit 2)."""
    codigo = CEGO

    def __init__(self, motivo):
        super().__init__(motivo)
        self.motivo = motivo


class EstadoIlegivel(FotografiaErro):
    """O estado de agora não se lê (exit 3): nunca vira «igual»."""
    codigo = FALHA


def _sha_arquivo(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def _resumo_canonico(pares):
    """O algoritmo da §1.4 do brief do P0b, só para CONFERIR a função importada do conferidor (o resumo da fotografia é sempre o dela)."""
    return hashlib.sha256("\n".join(sorted("%s:%s" % (c, s) for c, s in pares)).encode("utf-8")).hexdigest()


def alvos(c):
    """[(chave, tipo, caminho)] do que a fotografia tira, na ordem de CHAVES; `c` é um Caminhos do G1."""
    acom = Path(c.BANC) / "central_publica" / "acom"
    out = [("indice_publico/" + r, "arquivo", Path(c.PUB) / r / "INDICE_PUBLICO.json") for r in REPOS]
    out += [("acom_estagio/um.acom", "arquivo", acom / "um.acom"), ("acom_estagio/um_acom_info.json", "arquivo", acom / "um_acom_info.json"),
            (CHAVE_ARVORE, "arvore", Path(c.SITE) / "central")]
    out += [("indice_publico_partes/" + r, "partes", Path(c.PUB) / r / "INDICE_PUBLICO_PARTES") for r in REPOS]   # AO LADO (27/11, P0d2)
    return out


def destinos_proibidos(c):
    """As pastas onde a fotografia não pode ser gravada: o que ela tira (gravá-la ali mudaria o próprio estado), o site (sobe ao ar) e W (a esteira
    o publica)."""
    return [Path(c.PUB) / r for r in REPOS] + [Path(c.BANC) / "central_publica" / "acom", Path(c.SITE),
                                              Path(c.CEN) / "work" / "central_publica_22out"]


def _conferidor(c):
    """O módulo W\\conferir_por_dentro.py, importado POR CAMINHO, sem .pyc e sem deixar no processo os efeitos do import dele
    (sys.dont_write_bytecode e logging.disable); a resumo_da_arvore dele tem de dar o algoritmo da §1.4 num conjunto sintético."""
    p = Path(c.CEN) / "work" / "central_publica_22out" / "conferir_por_dentro.py"
    if not p.is_file():
        raise EstadoIlegivel("o conferidor por dentro (%s) não existe em W: o resumo da árvore é o dele" % p.name)
    dwb, nivel = sys.dont_write_bytecode, logging.root.manager.disable
    try:
        sys.dont_write_bytecode = True
        spec = importlib.util.spec_from_file_location("_g1_fotografia_conferir_por_dentro", str(p))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except (Exception, SystemExit) as e:  # noqa: BLE001 — o conferidor que não carrega (ou sai) nunca vira resumo
        raise EstadoIlegivel("o conferidor por dentro (%s) não carregou (%s)" % (p.name, type(e).__name__))
    finally:
        sys.dont_write_bytecode = dwb
        logging.disable(nivel)
    f = getattr(mod, "resumo_da_arvore", None)
    if not callable(f):
        raise EstadoIlegivel("o conferidor por dentro (%s) não tem resumo_da_arvore" % p.name)
    teste = [("b/x.json", "0" * 64), ("a.txt", "f" * 64), ("c/d/ç.md", "1" * 64)]
    try:
        bate = f(list(teste)) == _resumo_canonico(teste)
    except Exception:  # noqa: BLE001 — a função que levanta não dá o algoritmo
        bate = False
    if not bate:
        raise EstadoIlegivel("a resumo_da_arvore do conferidor por dentro não dá o algoritmo da §1.4 (o das guardas): a fotografia não se tira")
    return mod


def _protegido(caminho, mod):
    """True se o caminho casa os padrões canônicos CONVITE ou ACOMP_MEMBRO do conferidor por dentro (§1.1 do brief do P0b, um padrão só); sem
    eles, todo caminho é protegido (falha fechado)."""
    convite, membro = getattr(mod, "CONVITE", None), getattr(mod, "ACOMP_MEMBRO", None)
    if mod is None or convite is None or membro is None:
        return True
    try:
        return bool(convite.search(caminho) or membro.search(caminho.replace("\\", "/")))
    except Exception:  # noqa: BLE001
        return True


def _arvore(raiz):
    """[(caminho POSIX relativo, sha256)] de TODO arquivo sob `raiz`, ordenado: o percurso do conferidor por dentro (_arquivos), sem .git; a
    pasta que não se lista e o link de pasta são EstadoIlegivel (falha fechado, nunca pulados em silêncio)."""
    raiz = Path(raiz)
    if not raiz.is_dir():
        return None
    base = str(raiz.resolve())
    if os.name == "nt" and not base.startswith("\\\\?\\"):
        base = "\\\\?\\" + base
    erros, pares = [], []
    for dp, dns, fns in os.walk(base, onerror=erros.append):
        links = [x for x in dns if os.path.islink(os.path.join(dp, x))]
        if links:
            raise EstadoIlegivel("%d link(s) de pasta sob %s: o percurso não os segue (o conferidor por dentro também os recusa)" % (len(links), raiz.name))
        dns[:] = sorted(x for x in dns if x != ".git")
        for f in sorted(fns):
            full = os.path.join(dp, f)
            try:
                s = _sha_arquivo(full)
            except OSError as e:
                raise EstadoIlegivel("um arquivo sob %s não se lê (%s)" % (raiz.name, type(e).__name__))
            pares.append((os.path.relpath(full, base).replace(os.sep, "/"), s))
    if erros:
        raise EstadoIlegivel("%d pasta(s) sob %s não se listaram (%s)" % (len(erros), raiz.name, type(erros[0]).__name__))
    return sorted(pares)


def tirar(c, mod=None, permitir_ausente=False):
    """A fotografia de agora (dict). `mod` é o conferidor já importado (senão importa). Item que não existe: EstadoIlegivel, salvo
    `permitir_ausente` (o conferir), em que ele entra como {"caminho", "ausente": True}."""
    mod = mod or _conferidor(c)
    itens = {}
    for chave, tipo, p in alvos(c):
        if tipo == "arquivo":
            if not p.is_file():
                if not permitir_ausente:
                    raise EstadoIlegivel("%s não existe: a fotografia não se tira" % chave)
                itens[chave] = {"caminho": str(p), "ausente": True}
                continue
            try:
                itens[chave] = {"caminho": str(p), "sha256": _sha_arquivo(p), "bytes": p.stat().st_size}
            except OSError as e:
                raise EstadoIlegivel("%s não se lê (%s)" % (chave, type(e).__name__))
        elif tipo == "partes":          # AO LADO (27/11/2026, P0d2; MENOR (b)): opcional; a pasta ausente é estado legítimo, nos dois modos
            pares = _arvore(p)
            if pares is None:
                itens[chave] = {"caminho": str(p), "ausente": True}
                continue
            itens[chave] = {"caminho": str(p), "n_arquivos": len(pares), "resumo_sha256": mod.resumo_da_arvore(list(pares)),
                            "arquivos": [{"caminho": a, "sha256": s} for a, s in pares]}
        else:
            pares = _arvore(p)
            if pares is None:
                if not permitir_ausente:
                    raise EstadoIlegivel("%s não existe: a fotografia não se tira" % chave)
                itens[chave] = {"caminho": str(p), "ausente": True}
                continue
            itens[chave] = {"caminho": str(p), "n_arquivos": len(pares), "resumo_sha256": mod.resumo_da_arvore(list(pares)),
                            "arquivos": [{"caminho": a, "sha256": s} for a, s in pares]}
    return {"schema": SCHEMA, "gravada_em": datetime.now().astimezone().isoformat(timespec="seconds"), "itens": itens,
            "resumo_da_arvore": "resumo_da_arvore do conferidor por dentro (W\\conferir_por_dentro.py), importada por caminho"}


def _exige(cond, motivo):
    if not cond:
        raise FotografiaErro(motivo)


def validar(d, mod=None):
    """A fotografia gravada tem a forma do SCHEMA e, com `mod` (o conferidor), é coerente consigo mesma (a árvore dá o resumo que ela diz,
    pela função do conferidor); senão FotografiaErro (fora da forma). Sem `mod`, só a forma (o conferir a confere antes de carregar o
    conferidor, para que a fotografia ruim dê 2 mesmo quando o estado de agora também falharia). Devolve d."""
    _exige(isinstance(d, dict) and d.get("schema") == SCHEMA, "a fotografia não é do esquema %s" % SCHEMA)
    _exige(isinstance(d.get("gravada_em"), str) and d["gravada_em"], "a fotografia não diz quando foi gravada")
    itens = d.get("itens")
    # AO LADO (27/11/2026, P0d2; MENOR (b)): era sorted(CHAVES); a v2 traz também as partes do índice dos três preparos
    _exige(isinstance(itens, dict) and sorted(itens) == sorted(CHAVES_TODAS),
           "a fotografia não traz exatamente os %d itens (%s)" % (len(CHAVES_TODAS), ", ".join(CHAVES_TODAS)))
    for chave in CHAVES_PARTES:
        it = itens[chave]
        _exige(isinstance(it, dict) and isinstance(it.get("caminho"), str) and it["caminho"], "o item %s da fotografia está fora da forma" % chave)
        if it.get("ausente") is not None:
            _exige(it.get("ausente") is True and set(it) == {"caminho", "ausente"}, "o item %s da fotografia está fora da forma" % chave)
            continue
        _validar_arvore(chave, it, mod)
    for chave in CHAVES:
        it = itens[chave]
        _exige(isinstance(it, dict) and isinstance(it.get("caminho"), str) and it["caminho"] and not it.get("ausente"),
               "o item %s da fotografia está fora da forma" % chave)
        if chave == CHAVE_ARVORE:
            arqs = it.get("arquivos")
            _exige(isinstance(arqs, list) and type(it.get("n_arquivos")) is int and it["n_arquivos"] == len(arqs)
                   and isinstance(it.get("resumo_sha256"), str) and HEX64.fullmatch(it["resumo_sha256"]), "o item %s da fotografia está fora da forma" % chave)
            pares = []
            for a in arqs:
                _exige(isinstance(a, dict) and isinstance(a.get("caminho"), str) and a["caminho"] and isinstance(a.get("sha256"), str)
                       and HEX64.fullmatch(a["sha256"]), "uma entrada da árvore da fotografia está fora da forma")
                pares.append((a["caminho"], a["sha256"]))
            _exige(len({c for c, _s in pares}) == len(pares), "a árvore da fotografia repete caminho")
            if mod is not None:
                _exige(mod.resumo_da_arvore(list(pares)) == it["resumo_sha256"], "a árvore da fotografia não dá o resumo que ela mesma diz (adulterada?)")
        else:
            _exige(isinstance(it.get("sha256"), str) and HEX64.fullmatch(it["sha256"]) and type(it.get("bytes")) is int and it["bytes"] >= 0,
                   "o item %s da fotografia está fora da forma" % chave)
    return d


def _validar_arvore(chave, it, mod):
    """AO LADO (27/11/2026, P0d2): a forma de um item árvore (as partes do índice), a mesma da árvore de central/ no validar."""
    arqs = it.get("arquivos")
    _exige(isinstance(arqs, list) and type(it.get("n_arquivos")) is int and it["n_arquivos"] == len(arqs)
           and isinstance(it.get("resumo_sha256"), str) and HEX64.fullmatch(it["resumo_sha256"]), "o item %s da fotografia está fora da forma" % chave)
    pares = []
    for a in arqs:
        _exige(isinstance(a, dict) and isinstance(a.get("caminho"), str) and a["caminho"] and isinstance(a.get("sha256"), str)
               and HEX64.fullmatch(a["sha256"]), "uma entrada da árvore %s da fotografia está fora da forma" % chave)
        pares.append((a["caminho"], a["sha256"]))
    _exige(len({c for c, _s in pares}) == len(pares), "a árvore %s da fotografia repete caminho" % chave)
    if mod is not None:
        _exige(mod.resumo_da_arvore(list(pares)) == it["resumo_sha256"], "a árvore %s da fotografia não dá o resumo que ela mesma diz" % chave)


def ler(arquivo, mod=None):
    """(fotografia validada, sha256 dos bytes do arquivo). Ausente, ilegível ou fora da forma: FotografiaErro."""
    p = Path(arquivo)
    if not p.is_file():
        raise FotografiaErro("a fotografia do P4 não existe: %s" % p.name)
    try:
        b = p.read_bytes()
        d = json.loads(b.decode("utf-8"))
    except (OSError, ValueError) as e:
        raise FotografiaErro("a fotografia do P4 não se lê (%s): %s" % (type(e).__name__, p.name))
    return validar(d, mod), hashlib.sha256(b).hexdigest()


def _mesmo_caminho(a, b):
    return os.path.normcase(os.path.normpath(str(a))) == os.path.normcase(os.path.normpath(str(b)))


def comparar(gravada, agora):
    """(diferenças, detalhe). As diferenças são frases SEGURAS (chave, sha256, tamanhos e contagens; nenhum caminho de central/), na ordem de
    CHAVES; o detalhe traz os caminhos da árvore: {"novos": [...], "sumidos": [...], "mudados": [...]}."""
    difs, det = [], {"novos": [], "sumidos": [], "mudados": []}
    for chave in CHAVES:
        g, a = gravada["itens"][chave], agora["itens"][chave]
        if not _mesmo_caminho(g["caminho"], a["caminho"]):
            difs.append("%s: a fotografia foi tirada de outro caminho (%s; agora %s)" % (chave, g["caminho"], a["caminho"]))
            continue
        if a.get("ausente"):
            difs.append("%s: não existe agora" % chave)
            continue
        if chave == CHAVE_ARVORE:
            ga = {x["caminho"]: x["sha256"] for x in g["arquivos"]}
            aa = {x["caminho"]: x["sha256"] for x in a["arquivos"]}
            det["novos"] = sorted(k for k in aa if k not in ga)
            det["sumidos"] = sorted(k for k in ga if k not in aa)
            det["mudados"] = sorted(k for k in ga if k in aa and ga[k] != aa[k])
            if g["resumo_sha256"] != a["resumo_sha256"] or det["novos"] or det["sumidos"] or det["mudados"]:
                difs.append("%s: resumo %s… (%d arquivos) -> %s… (%d arquivos): %d novo(s), %d sumido(s), %d mudado(s)" % (
                    chave, g["resumo_sha256"][:16], g["n_arquivos"], a["resumo_sha256"][:16], a["n_arquivos"], len(det["novos"]),
                    len(det["sumidos"]), len(det["mudados"])))
        elif g["sha256"] != a["sha256"]:
            difs.append("%s: sha256 %s… (%d bytes) -> %s… (%d bytes)" % (chave, g["sha256"][:16], g["bytes"], a["sha256"][:16], a["bytes"]))
    for chave in CHAVES_PARTES:        # AO LADO (27/11/2026, P0d2; MENOR (b)): as partes do índice, só em contagens
        g, a = gravada["itens"][chave], agora["itens"][chave]
        if not _mesmo_caminho(g["caminho"], a["caminho"]):
            difs.append("%s: a fotografia foi tirada de outro caminho (%s; agora %s)" % (chave, g["caminho"], a["caminho"]))
            continue
        if g.get("ausente") and a.get("ausente"):
            continue
        if bool(g.get("ausente")) != bool(a.get("ausente")):
            difs.append("%s: %s" % (chave, "apareceu depois da fotografia" if g.get("ausente") else "sumiu depois da fotografia"))
            continue
        ga = {x["caminho"]: x["sha256"] for x in g["arquivos"]}
        aa = {x["caminho"]: x["sha256"] for x in a["arquivos"]}
        nov = [k for k in aa if k not in ga]
        sumi = [k for k in ga if k not in aa]
        mud = [k for k in ga if k in aa and ga[k] != aa[k]]
        if g["resumo_sha256"] != a["resumo_sha256"] or nov or sumi or mud:
            difs.append("%s: resumo %s… (%d arquivos) -> %s… (%d arquivos): %d novo(s), %d sumido(s), %d mudado(s)" % (
                chave, g["resumo_sha256"][:16], g["n_arquivos"], a["resumo_sha256"][:16], a["n_arquivos"], len(nov), len(sumi), len(mud)))
    return difs, det


def conferir(arquivo, c):
    """Lê a fotografia gravada (FotografiaErro se ausente, ilegível ou fora da forma), tira a de agora (EstadoIlegivel se não se lê) e compara.
    Devolve {arquivo, sha256, gravada_em, iguais, diferencas, detalhe, itens_gravados, conferidor}; `detalhe` e `conferidor` não vão a recibo."""
    gravada, sha = ler(arquivo)                  # a forma, antes do conferidor (2 > 3)
    mod = _conferidor(c)
    validar(gravada, mod)                        # a coerência da árvore gravada, pela função do conferidor
    agora = tirar(c, mod=mod, permitir_ausente=True)
    difs, det = comparar(gravada, agora)
    return {"arquivo": str(arquivo), "sha256": sha, "gravada_em": gravada["gravada_em"], "iguais": not difs, "diferencas": difs, "detalhe": det,
            "itens_gravados": gravada["itens"], "conferidor": mod}


def para_o_recibo(res):
    """O que vai ao recibo do C18 (público): o nome e o sha256 do arquivo da fotografia, quando foi gravada, o sha256 de cada item (a árvore em
    n_arquivos e resumo) e as diferenças (frases seguras). Nenhum caminho de central/."""
    itens = {}
    for chave in CHAVES:
        it = res["itens_gravados"][chave]
        itens[chave] = ({"n_arquivos": it["n_arquivos"], "resumo_sha256": it["resumo_sha256"]} if chave == CHAVE_ARVORE
                        else {"sha256": it["sha256"], "bytes": it["bytes"]})
    for chave in CHAVES_PARTES:        # AO LADO (27/11/2026, P0d2; MENOR (b))
        it = res["itens_gravados"][chave]
        itens[chave] = {"ausente": True} if it.get("ausente") else {"n_arquivos": it["n_arquivos"], "resumo_sha256": it["resumo_sha256"]}
    return {"arquivo": Path(res["arquivo"]).name, "sha256": res["sha256"], "gravada_em": res["gravada_em"], "itens": itens,
            "iguais": res["iguais"], "diferencas": list(res["diferencas"])}


def _destino_privado(alvo_normcase, c):
    """AO LADO (27/11/2026, P0d2; MENOR (a)): o destino (já resolvido e em normcase) fica sob uma pasta privada da custódia em PUB, ou sob o
    temporário do sistema?"""
    import tempfile
    pub = os.path.normcase(str(Path(c.PUB).resolve())).rstrip("\\/")
    if alvo_normcase.startswith(pub + os.sep):
        primeira = alvo_normcase[len(pub) + 1:].split(os.sep, 1)[0]
        if RX_DESTINO_PRIVADO.match(primeira):
            return True
    tmp = os.path.normcase(str(Path(tempfile.gettempdir()).resolve())).rstrip("\\/")
    return alvo_normcase.startswith(tmp + os.sep)


def gravar(arquivo, c):
    """Tira a fotografia e a grava em `arquivo` (temporário, conferência do tamanho e do sha256, os.replace). Recusa (FotografiaErro) o arquivo
    que já existe, a pasta que não existe e o destino dentro de destinos_proibidos. Devolve (fotografia, sha256 do arquivo)."""
    dst = Path(arquivo)
    if dst.exists():
        raise FotografiaErro("o destino já existe: a fotografia não se sobrescreve (grave noutro arquivo): %s" % dst)
    if not dst.parent.is_dir():
        raise FotografiaErro("a pasta do destino não existe: %s" % dst.parent)
    alvo = os.path.normcase(str(dst.resolve()))
    for proibido in destinos_proibidos(c):
        r = os.path.normcase(str(Path(proibido).resolve()))
        if alvo == r or alvo.startswith(r.rstrip("\\/") + os.sep):
            raise FotografiaErro("o destino fica dentro de %s (o que a fotografia tira, o site ou W): grave numa pasta privada" % proibido)
    # AO LADO (27/11/2026, claude-site-custodia, P0d2; MENOR (a) do verificador G2 do P0d, ratificado pela gerência c1): a fotografia traz cada
    # caminho de v3.0\central com o sha256; gravada numa pasta que alguma esteira publica (CEN\work, por exemplo), ela iria ao público. Lista
    # BRANCA: só uma pasta privada da custódia sob PUB (_registros_privados_* ou _nao_publicar) ou o temporário do sistema (ensaios, testes).
    if not _destino_privado(alvo, c):
        raise FotografiaErro("o destino não é pasta privada da custódia (PUB\\_registros_privados_*, PUB\\_nao_publicar ou o temporário do "
                             "sistema): grave numa delas")
    mod = _conferidor(c)
    foto = tirar(c, mod=mod)
    dados = (json.dumps(foto, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    tmp = dst.with_name(dst.name + ".tmp_" + datetime.now().strftime("%Y%m%d_%H%M%S"))
    try:
        with open(tmp, "xb") as f:
            f.write(dados)
        if tmp.stat().st_size != len(dados) or _sha_arquivo(tmp) != hashlib.sha256(dados).hexdigest():
            raise EstadoIlegivel("o temporário da fotografia não confere: nada gravado")
        if dst.exists():
            raise FotografiaErro("o destino apareceu durante a gravação: a fotografia não se sobrescreve: %s" % dst)
        os.replace(tmp, dst)
    except BaseException:
        if tmp.exists():                 # o temporário da gravação que falhou não fica para trás em silêncio
            try:
                tmp.unlink()
            except OSError as e2:
                raise EstadoIlegivel("a gravação falhou e o temporário %s não se apagou (%s)" % (tmp.name, type(e2).__name__))
        raise
    sha = _sha_arquivo(dst)
    if sha != hashlib.sha256(dados).hexdigest():
        raise EstadoIlegivel("a fotografia gravada não confere com o que se escreveu: %s" % dst)
    validar(json.loads(dst.read_bytes().decode("utf-8")), mod)
    return foto, sha


def _linha_item(chave, it):
    if it.get("ausente"):              # AO LADO (27/11/2026, P0d2): a parte do índice ausente
        return "  %-34s ausente" % chave
    if chave == CHAVE_ARVORE or chave in CHAVES_PARTES:
        return "  %-34s %d arquivos, resumo %s…" % (chave, it["n_arquivos"], it["resumo_sha256"][:16])
    return "  %-34s sha256 %s…, %d bytes" % (chave, it["sha256"][:16], it["bytes"])


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    if len(argv) != 2 or argv[0] not in ("gravar", "conferir"):
        print("uso: fotografia_c18.py gravar <arquivo> | conferir <arquivo>  (exit 2)")
        return CEGO
    acao, arquivo = argv
    c = Caminhos()
    try:
        if acao == "gravar":
            foto, sha = gravar(arquivo, c)
            print("fotografia do P4 gravada: %s (sha256 %s…, %s)" % (arquivo, sha[:16], foto["gravada_em"]))
            for chave in CHAVES_TODAS:   # AO LADO (27/11/2026, P0d2): era CHAVES
                print(_linha_item(chave, foto["itens"][chave]))
            return OK
        res = conferir(arquivo, c)
    except FotografiaErro as e:
        print("fotografia do P4: %s (exit %d)" % (e.motivo, e.codigo))
        return e.codigo
    except Exception as e:  # noqa: BLE001 — falha não prevista: o nome do tipo, nunca a mensagem (pode trazer caminho)
        print("fotografia do P4: falha não prevista (%s) (exit %d)" % (type(e).__name__, FALHA))
        return FALHA
    print("fotografia do P4: %s (sha256 %s…, gravada em %s)" % (Path(arquivo).name, res["sha256"][:16], res["gravada_em"]))
    for chave in CHAVES_TODAS:         # AO LADO (27/11/2026, P0d2): era CHAVES
        print(_linha_item(chave, res["itens_gravados"][chave]))
    if res["iguais"]:
        print("IGUAL: os %d itens conferem com a fotografia (exit 0)" % len(CHAVES_TODAS))
        return OK
    print("MUDOU: %d item(ns) diferem da fotografia:" % len(res["diferencas"]))
    for d in res["diferencas"]:
        print("  - " + d)
    det, mod = res["detalhe"], res["conferidor"]
    for rot in ("sumidos", "mudados"):
        lst = det[rot]
        if lst:
            print("  %s em %s (já estavam na fotografia):" % (rot, CHAVE_ARVORE))
            for k in lst[:MAX_CAMINHOS_NA_TELA]:
                print("     %s" % ("(caminho protegido)" if _protegido(k, mod) else k))
            if len(lst) > MAX_CAMINHOS_NA_TELA:
                print("     … e mais %d" % (len(lst) - MAX_CAMINHOS_NA_TELA))
    if det["novos"]:
        print("  novos em %s: %d (o P4 não os viu: só contados; para a lista, grave outra fotografia numa pasta privada e compare)" % (
            CHAVE_ARVORE, len(det["novos"])))
    print("(exit %d)" % MUDOU)
    return MUDOU


if __name__ == "__main__":
    sys.exit(main())
