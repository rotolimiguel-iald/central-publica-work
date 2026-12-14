# -*- coding: utf-8 -*-
"""Perna 3 — a CENTRAL PÚBLICA (C18): três repositórios, `/central/` do site, `um.acom`. G1 NÃO a reimplementa: chama o encadeador que já existe
(`work\\central_publica_22out\\atualizar_central_publica.py`, 27 passos medidos) e acrescenta o que ele não tem:

  - ORDEM IMPOSTA (ESPEC_ESPELHO §5, L10/L11): a perna 1 INTEIRA (E18 subida verificada e E19 leitor de IA) antes — senão a subida de uma publicaria o
    meio-trabalho da outra, porque o manifesto de ambas cobre o `v3.0` inteiro. A cauda do site do encadeador (llms_site, sitemap, manifesto, subir)
    NÃO é removida: o `/central/` e o `um.acom` mudam arquivos do site que só ESTA subida leva ao ar. O que G1 faz é partir a chamada em duas
    — até o ensaio da subida e, depois do CONJUNTO ESPERADO conferido, a subida —, para não subir o que não se esperava;
  - as pré-condições que ficavam fora da cadeia (L15): `frontend\\dist_publica` mais novo que `frontend\\src` e o backend local em 127.0.0.1:8765 respondendo;
  - o passo `estado_do_organismo` é do C19 (quadro), não daqui.
Ato para fora (push nos repositórios públicos, subida): só com --publicar.

AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c, peça G; condição da gerência c1): A CHAVE DO P5. A variável de ambiente IALD_C18_P5
muda a lista de passos que o C18 manda ao encadeador na chamada até o ensaio (ver _passos_da_chamada): ausente ou vazia, a de hoje;
`sem_incrementais` (a forma ratificada pela gerência) tira os três incrementais e a esteira; `so_portoes` (proposta da custódia; a gerência
escolhe) tira também o que regera conteúdo já inspecionado no P4 e deixa só os portões, os publicar_*, llms_site, sitemap, manifesto e
subir_ensaio; qualquer outro valor PARA. O valor vai ao recibo do C18. A subida (r2, `--so subir`) não muda.

AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d, peça G2; desejo da gerência c1 e a palavra D5): A FOTOGRAFIA DO P4 E A GUARDA ANTES
DO r2. Com IALD_C18_P5=so_portoes o C18 exige IALD_C18_FOTOGRAFIA=<arquivo> (gravado por fotografia_c18.py gravar no fim do P4) e a confere
ANTES de tudo (do --listar, do reaproveitamento e do r1) e de novo antes do r2: qualquer diferença, a fotografia ausente ou ilegível, ou o
estado de agora que não se lê, PARA com a lista do que mudou, e nada roda. A fotografia e a comparação vão ao recibo. A IALD_C18_FOTOGRAFIA
definida sem o so_portoes também PARA. Antes do r2, o G1 confere as quatro condições do subir_com_guarda.py sobre o MESMO manifesto que o r2
sobe (o passo subir da cadeia confere as mesmas): nada sobe central/ sem elas, ainda que o passo subir da cadeia mude. O comando do r2 não
muda."""
import os
import re
import urllib.request
from datetime import datetime

from . import util
from .motor import Passo, aplicado, falta, superado_rel, indeterminado
from .util import Parar

ESPERADOS_PERNA3 = (r"^central/", r"^llms\.txt$", r"^llms-full\.txt$", r"^sitemap\.xml$", r"^linhas-de-pesquisa\.html$", r"^index\.html$", r"^index\.md$", r"^read-brief\.md$",
                    r"^\.htaccess$", r"^secoes/")
FORA_DA_CHAMADA = ("estado_do_organismo",)

# AO LADO (27/11/2026, P0c, peça G): a chave do P5. Os nomes são os do --listar do encadeador (§1.5 do brief do P0b), um a um: um nome que
# sumir do --listar PARA (o encadeador mudou), em vez de deixar o passo rodar em silêncio.
CHAVE_P5 = "IALD_C18_P5"
REPOS_DA_CADEIA = ("central-publica", "central-publica-work", "central-publica-bancada")
TIRA_SEM_INCREMENTAIS = ("incremental_nucleo", "incremental_work", "incremental_Chatgpt", "esteira_no_work")
TIRA_SO_PORTOES = (TIRA_SEM_INCREMENTAIS + tuple("referenciar_copias_" + r for r in REPOS_DA_CADEIA) + ("retrato", "acom_anterior", "acom", "readmes")
                   + tuple("indexar_raiz_" + r for r in REPOS_DA_CADEIA) + tuple("fatiar_indice_" + r for r in REPOS_DA_CADEIA)
                   + ("vincular", "central_extra", "montar"))
FICAM_SO_PORTOES = (("conferir_retrato", "conferir_acom", "conferir_readme_acom") + tuple("conferir_delta_" + r for r in REPOS_DA_CADEIA)
                    + ("conferir_por_dentro_nucleo", "conferir_central", "conferir_por_dentro_site") + tuple("publicar_" + r for r in REPOS_DA_CADEIA)
                    + ("llms_site", "sitemap", "manifesto", "subir_ensaio"))
MODOS_P5 = {"": (), "sem_incrementais": TIRA_SEM_INCREMENTAIS, "so_portoes": TIRA_SO_PORTOES}
# AO LADO (27/11/2026, P0d, peça G2): a fotografia do P4 (fotografia_c18.py), exigida com so_portoes
CHAVE_FOTOGRAFIA = "IALD_C18_FOTOGRAFIA"


def _modo_p5():
    """O valor da chave IALD_C18_P5: '' (ausente ou vazia: a lista de hoje), 'sem_incrementais' ou 'so_portoes', exatamente. Qualquer outro
    valor (espaço, caixa diferente, erro de grafia) PARA: nunca vira, em silêncio, a cadeia inteira que regera o que o P4 inspecionou."""
    v = os.environ.get(CHAVE_P5)
    if v is None or v == "":
        return ""
    if v in MODOS_P5:
        return v
    raise Parar("a chave %s=%r não é um valor aceito (ausente ou vazia, sem_incrementais, so_portoes): o C18 não roda" % (CHAVE_P5, v[:60]))


def _fotografia_do_p4(ctx, modo, quando):
    """AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0d, peça G2; desejo da gerência c1): A FOTOGRAFIA DO P4. Com so_portoes o C18 não
    regera o que o P4 inspecionou e exige IALD_C18_FOTOGRAFIA=<arquivo>: a fotografia de agora (os três INDICE_PUBLICO.json, o um.acom e o
    um_acom_info.json do estágio, a árvore de v3.0\\central pelo resumo das guardas) tem de ser igual à gravada. A fotografia ausente,
    ilegível ou fora da forma, o estado de agora que não se lê e qualquer diferença dão Parar, com a lista do que mudou (as chaves, os sha256
    e as contagens; nenhum caminho de central/, porque o recibo é público), e nada roda. Sem so_portoes: «não exigida», salvo a
    IALD_C18_FOTOGRAFIA definida, que PARA (a cadeia inteira regeraria o que a fotografia tirou). Devolve o que vai ao recibo."""
    arq = os.environ.get(CHAVE_FOTOGRAFIA)
    if modo != "so_portoes":
        if arq:
            raise Parar("%s: %s está definida, mas %s não é so_portoes: a fotografia do P4 só se confere com so_portoes (a cadeia inteira regeraria o "
                        "que ela tirou): o C18 não roda" % (quando, CHAVE_FOTOGRAFIA, CHAVE_P5))
        return "não exigida (%s)" % (("%s=%s" % (CHAVE_P5, modo)) if modo else ("%s ausente ou vazia" % CHAVE_P5))
    if not arq:
        raise Parar("%s: com %s=so_portoes o C18 exige %s=<arquivo> (a fotografia do P4, gravada por tools\\custodia_g1\\fotografia_c18.py "
                    "gravar): nada roda" % (quando, CHAVE_P5, CHAVE_FOTOGRAFIA))
    if not os.path.isabs(arq):
        raise Parar("%s: %s tem de ser um caminho absoluto (o relativo dependeria da pasta de onde o G1 roda): nada roda" % (quando, CHAVE_FOTOGRAFIA))
    from . import fotografia_c18 as F
    try:
        res = F.conferir(arq, ctx.c)
    except F.FotografiaErro as e:
        raise Parar("%s: a fotografia do P4 não se confere (%s): nada roda" % (
            quando, "o estado de agora não se lê" if e.codigo == F.FALHA else "a fotografia está ausente, ilegível ou fora da forma"), [e.motivo])
    except Exception as e:  # noqa: BLE001 — a falha não prevista nunca vira «igual»: o nome do tipo, nunca a mensagem
        raise Parar("%s: a fotografia do P4 não se confere (falha não prevista: %s): nada roda" % (quando, type(e).__name__))
    if not res["iguais"]:
        raise Parar("%s: o estado mudou desde a fotografia do P4 (%s, sha256 %s…, gravada em %s): nada roda" % (
            quando, os.path.basename(arq), res["sha256"][:16], res["gravada_em"]),
            list(res["diferencas"]) + ["os caminhos que já estavam na fotografia: tools\\custodia_g1\\fotografia_c18.py conferir <arquivo> (só na tela)"])
    return F.para_o_recibo(res)


def _encadeador(ctx):
    return ctx.c.CEN / "work" / "central_publica_22out" / "atualizar_central_publica.py"


def _passos_do_encadeador(ctx):
    r = util.rodar([str(ctx.c.PYTHON), "-X", "utf8", str(_encadeador(ctx)), "--listar"], cwd=ctx.c.CEN, timeout=120)
    if r["rc"] != 0:
        raise Parar("atualizar_central_publica.py --listar falhou", r["saida"].strip().splitlines()[-4:])
    nomes = []
    for ln in r["saida"].splitlines():
        m = re.match(r"^(\S+)\s+(repos|site|fim)\b", ln)
        if m:
            nomes.append(m.group(1))
    return nomes


def _passos_da_chamada(ctx, nomes=None, modo=None):
    """AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c, peça G): os passos que o C18 manda ao encadeador na chamada até o ensaio (r1),
    em UMA função só: a MESMA lista serve ao --so do r1, ao reaproveitamento (_rodada_completa_ate_o_ensaio) e ao desconto da perna 3 no E17
    (site._perna3_pronta_ate_o_ensaio). Parte do --listar (`nomes`, em testes; senão o do encadeador), sem FORA_DA_CHAMADA, corta em subir_ensaio
    e tira o que a chave IALD_C18_P5 (`modo`; senão a do ambiente) manda tirar. PARA, porque o encadeador mudou, se: falta subir_ensaio ou
    subir; um passo da lista de tirar não existe no --listar, ou vem depois de subir_ensaio; no so_portoes, sobra passo que a chave não
    classifica ou falta um dos que ficam; algum publicar_* não vem depois de conferir_por_dentro_site (o I8.1: o portão do site roda na MESMA
    rodada, antes dos pushes)."""
    if modo is None:
        modo = _modo_p5()
    elif modo not in MODOS_P5:
        raise Parar("modo da chave %s desconhecido: %r" % (CHAVE_P5, modo))
    todos = [n for n in (_passos_do_encadeador(ctx) if nomes is None else list(nomes)) if n not in FORA_DA_CHAMADA]
    if "subir_ensaio" not in todos or "subir" not in todos:
        raise Parar("o encadeador mudou: sem subir_ensaio/subir na lista de passos", todos)
    # AO LADO (27/11/2026, claude-site-custodia, P0d2; MENOR do verificador G2 do P0d, ratificado pela gerência c1): o subir vem DEPOIS do
    # subir_ensaio; senão a subida rodaria dentro do r1, antes do L10 da perna 3, da fotografia e da guarda do G1 antes do r2
    if todos.index("subir") < todos.index("subir_ensaio"):
        raise Parar("o encadeador mudou: o passo subir vem antes de subir_ensaio", todos)
    corte = todos.index("subir_ensaio") + 1
    tirar = MODOS_P5[modo]
    ausentes = [n for n in tirar if n not in todos]
    if ausentes:
        raise Parar("o encadeador mudou: %d passo(s) que a chave %s=%s tira não existem no --listar" % (len(ausentes), CHAVE_P5, modo), ausentes)
    depois = [n for n in tirar if todos.index(n) >= corte]
    if depois:
        raise Parar("o encadeador mudou: %d passo(s) que a chave %s=%s tira vêm depois de subir_ensaio" % (len(depois), CHAVE_P5, modo), depois)
    lista = [n for n in todos[:corte] if n not in tirar]
    if modo == "so_portoes":
        estranhos = [n for n in lista if n not in FICAM_SO_PORTOES]
        faltam = [n for n in FICAM_SO_PORTOES if n not in lista]
        if estranhos or faltam:
            raise Parar("o encadeador mudou: a chave %s=so_portoes não classifica %d passo(s) e não acha %d dos que ficam" % (CHAVE_P5, len(estranhos), len(faltam)),
                        ["não classificado: " + n for n in estranhos] + ["ausente: " + n for n in faltam])
    pubs = [i for i, n in enumerate(lista) if n.startswith("publicar_")]
    if pubs and ("conferir_por_dentro_site" not in lista or min(pubs) < lista.index("conferir_por_dentro_site")):
        raise Parar("o encadeador mudou: algum publicar_* vem antes de conferir_por_dentro_site na chamada (o I8.1 exige o portão do site na mesma rodada, antes dos pushes)", lista)
    if "subir" in lista:               # AO LADO (27/11/2026, P0d2): a chamada até o ensaio nunca leva o passo subir
        raise Parar("o encadeador mudou: a chamada até o ensaio levaria o passo subir", lista)
    return lista


def _rodada_completa_ate_o_ensaio(ctx, ate_ensaio):
    """A rodada do encadeador MAIS NOVA que (a) terminou `ok`, (b) rodou todos os passos até `subir_ensaio` com rc 0, (c) é POSTERIOR ao commit da
    custódia na Central (C14: o que ela leva ao público é o estado commitado) e (d) deixou o manifesto do seu carimbo. Devolve (carimbo, manifesto) ou None.
    Lição da v401/v402 (25 e 27/10/2026): a chamada partida em duas rodadas perdia o manifesto da primeira (o encadeador o nomeia pelo carimbo da rodada
    corrente) e a retomada refazia os 26 passos (~80 min, com 3 publicações). Rodada completa posterior ao commit não se refaz: a subida a reaproveita."""
    c = ctx.c
    h = util.commit_da_custodia(c.CEN, ctx.versao)
    if not h:
        return None
    t_commit = util.data_do_commit(c.CEN, h)
    pasta = c.CEN / "work" / "central_publica_22out" / "rodadas"
    for p in sorted(pasta.glob("*.json"), reverse=True):
        try:
            d = util.ler_json(p)
        except Exception:  # noqa: BLE001
            continue
        if not isinstance(d, dict) or d.get("ok") is not True:
            continue
        feitos = {x.get("nome"): x for x in d.get("passos", []) if isinstance(x, dict)}
        if any(n not in feitos or feitos[n].get("rc") != 0 for n in ate_ensaio):
            continue
        carimbo = str(d.get("rodada") or p.stem)
        try:
            t = datetime.strptime(carimbo, "%Y%m%d_%H%M%S")
        except ValueError:
            continue
        if t < t_commit:
            continue
        man = c.BANC / "revisoes" / ("manifesto_central_publica_%s.json" % carimbo)
        if man.is_file():
            return carimbo, man
    return None


def _ja_c18(ctx):
    from . import quadro
    c = ctx.c
    if not ctx.corrente:
        ok = '"custodia.%s"' % ctx.versao in util.ler_texto(c.ROTAS_JSONL, "replace")
        return (superado_rel("a Central pública segue a versão corrente; a rota custodia.%s existe (G1 não tem o retrato público desta versão)" % ctx.versao) if ok
                else falta("rota custodia.%s ausente" % ctx.versao))
    q = quadro.ler_quadro(ctx)
    if not q:
        return indeterminado("sem ESTADO_DO_ORGANISMO.json (rode o quadro: C19)")
    ok_fresco, motivo = quadro.fresco(q, quadro.marcos_c18(ctx))          # nunca se decide por quadro VELHO (achado dos céticos)
    if not ok_fresco:
        return indeterminado(motivo)
    its = [i for i in q["itens"] if i["superficie"].startswith("Central pública")]
    ruins = [i for i in its if i["estado"] in ("DEFASADO", "FALHA")]
    if not its:
        return indeterminado("o quadro não tem itens da Central pública")
    if ruins:
        return falta("%d de %d itens da Central pública defasados no quadro de %s (ex.: %s)" % (len(ruins), len(its), q.get("medido_em"), ruins[0]["item"][:70]))
    return aplicado("quadro de %s: %d itens da Central pública, nenhum defasado" % (q.get("medido_em"), len(its)))


def _front_publico(cen):
    """AO LADO (27/11/2026, claude-site-custodia, P0d2): {arquivo do src: sha256} das decisões work\\custodia_G1\\decisoes\\FRONT_PUBLICO_*.json
    cujo bundle do dist_publica tem AGORA o sha256 que a decisão fixou. Decisão ilegível, sem bundle ou com bundle diferente não isenta nada
    (falha fechada: o _pre_c18 segue bloqueando)."""
    import hashlib
    import json as _json
    out = {}
    for dp in sorted((cen / "work" / "custodia_G1" / "decisoes").glob("FRONT_PUBLICO_*.json")):
        try:
            d = _json.loads(dp.read_text(encoding="utf-8"))
            b = cen / d["bundle"]
            if d.get("schema") != "iald.custodia_g1.front_publico/v1" or not b.is_file():
                continue
            if hashlib.sha256(b.read_bytes()).hexdigest() != d["bundle_sha256"]:
                continue
            for n, s in (d.get("arquivos") or {}).items():
                if isinstance(n, str) and isinstance(s, str) and len(s) == 64:
                    out[n] = s
        except Exception:  # noqa: BLE001 — decisão ilegível não isenta nada
            continue
    return out


def _front_interno_isento(cen, fe, dist):
    """AO LADO (18/11/2026, claude-site-custodia; ordem do operador, verbatim em work\\vitrine_postura_13nov\\
    OPERADOR_18nov_a_central_e_bipartida_o_acompanhamento_so_no_privado_o_publico_sobe_normalmente_verbatim.txt): a Central é bipartida; o
    acompanhamento interno por patente de 13/11 fica só na partição privada e a pública sobe normalmente, sem vínculo com ele. Logo, o
    `frontend\\src` mais novo que o build público NÃO bloqueia o C18 quando TODO arquivo mais novo que `dist_publica\\index.html` está na
    decisão `work\\custodia_G1\\decisoes\\FRONT_INTERNO_*.json`, com o sha256 que ela fixou (e o build público é o da decisão). Qualquer outra
    mudança no front, ou mudança posterior num desses arquivos, volta a bloquear. Devolve (ok, motivo)."""
    import hashlib
    import json as _json
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
    decs = sorted((cen / "work" / "custodia_G1" / "decisoes").glob("FRONT_INTERNO_*.json"))
    if not decs:
        return False, "sem decisão FRONT_INTERNO_*.json"
    d = _json.loads(decs[-1].read_text(encoding="utf-8"))
    ordem = cen / d.get("ordem", "")
    if not ordem.is_file() or sha(ordem) != d.get("ordem_sha256"):
        return False, "a ordem da decisão %s não confere por sha256" % decs[-1].name
    if sha(dist) != d.get("dist_publica_index_sha256"):
        return False, "o build público não é o da decisão %s" % decs[-1].name
    t0 = dist.stat().st_mtime
    novos = {p.relative_to(cen).as_posix(): p for p in (fe / "src").rglob("*") if p.is_file() and ".bak_" not in p.name and p.stat().st_mtime > t0}
    lista = d.get("arquivos", {})
    fora = sorted(n for n in novos if n not in lista)
    mudou = sorted(n for n, p in novos.items() if n in lista and sha(p) != lista[n])
    # AO LADO (27/11/2026, claude-site-custodia, P0d2; aviso da gerência c1 sobre o _pre_c18): a isenção acima é do acompanhamento interno
    # (ordem de 18/11). A mudança de TEXTO PÚBLICO que já está no build público (a frase da faixa do app, ratificada pela gerência em 27/11,
    # trocada no bundle do dist_publica e no App.tsx, igual nos dois) é outra coisa: vale pela decisão FRONT_PUBLICO_*.json, que fixa o
    # sha256 do arquivo do src E o do bundle que leva a mesma mudança; o arquivo só sai da conta se os DOIS sha256 baterem agora.
    pub = _front_publico(cen)
    pub_ok = sorted(n for n in fora + mudou if n in pub and sha(novos[n]) == pub[n])
    fora = [n for n in fora if n not in pub_ok]
    mudou = [n for n in mudou if n not in pub_ok]
    if fora or mudou:
        return False, "front mudou fora da decisão %s: novos %s, alterados %s" % (decs[-1].name, fora[:5], mudou[:5])
    return True, "isento pela decisão %s (%d arquivos do acompanhamento interno, só na partição privada)%s" % (
        decs[-1].name, len(novos) - len(pub_ok), (" e por FRONT_PUBLICO (%d de texto público já no build público)" % len(pub_ok)) if pub_ok else "")


def _pre_c18(ctx):
    from . import site
    f = []
    try:                           # AO LADO (27/11/2026, P0c, peça G): a chave do P5 com valor estranho bloqueia já no plano, antes de qualquer passo
        modo = _modo_p5()
    except Parar as e:
        f.append(e.motivo)
    else:                          # AO LADO (27/11/2026, P0d, peça G2): e a fotografia do P4 (com so_portoes), também já no plano
        try:
            _fotografia_do_p4(ctx, modo, "C18 (pré-condição)")
        except Parar as e:
            f.append(e.motivo + ((" — " + "; ".join(str(x) for x in e.faltam[:8])) if e.faltam else ""))
    for rot, m in (("E18 (subida do site)", site._ja_e18(ctx)), ("E19 (leitor de IA)", site._ja_e19(ctx))):
        if m.estado not in ("APLICADO", "SUPERADO", "SUPERADO_REL"):
            f.append("a perna 1 não terminou: %s — %s (a Central pública vem DEPOIS)" % (rot, m.detalhe))
    fe = ctx.c.CEN / "frontend"
    src_t = max((p.stat().st_mtime for p in (fe / "src").rglob("*") if p.is_file()), default=0)
    dist = fe / "dist_publica" / "index.html"
    if not dist.is_file() or (dist.stat().st_mtime < src_t and not _front_interno_isento(ctx.c.CEN, fe, dist)[0]):
        f.append("frontend\\dist_publica está mais velho que frontend\\src (o `vite build` não está na cadeia: é da frente da web)")
    try:
        with urllib.request.urlopen("http://127.0.0.1:8765/api/health", timeout=5) as r:
            if r.status != 200:
                f.append("/api/health respondeu %s" % r.status)
    except Exception as e:  # noqa: BLE001
        f.append("o backend local 127.0.0.1:8765 não respondeu (o `retrato` precisa dele): %r" % (e,))
    return f


def _ap_c18(ctx):
    from .site import _subidas, _diferencas_do_ensaio
    enc = [str(ctx.c.PYTHON), "-X", "utf8", str(_encadeador(ctx))]
    # AO LADO (27/11/2026, P0c, peça G): era
    #     passos = [n for n in _passos_do_encadeador(ctx) if n not in FORA_DA_CHAMADA]
    #     if "subir_ensaio" not in passos or "subir" not in passos:
    #         raise Parar("o encadeador mudou: sem subir_ensaio/subir na lista de passos", passos)
    #     ate_ensaio = passos[: passos.index("subir_ensaio") + 1]
    # A lista vem de _passos_da_chamada (a mesma do desconto da perna 3 no E17), filtrada pela chave IALD_C18_P5; sem a chave, é a de antes.
    modo = _modo_p5()
    # AO LADO (27/11/2026, P0d, peça G2): com so_portoes, a fotografia do P4 ANTES de tudo (antes do --listar, do reaproveitamento e do r1)
    foto = _fotografia_do_p4(ctx, modo, "C18, antes do r1")
    ate_ensaio = _passos_da_chamada(ctx, modo=modo)
    pronta = _rodada_completa_ate_o_ensaio(ctx, ate_ensaio)
    if pronta is None:
        # AO LADO (11/11/2026, claude-site-custodia): 4 h -> 8 h. Na v410 esta chamada levou 14.322 s (rodadas/20261111_052005.json), 78 s abaixo
        # do antigo limite de 14.400 s; no timeout, util.rodar mata so o encadeador e o git push aberto segue orfao (a tentativa seguinte o acharia no meio).
        r1 = util.rodar(enc + ["--so", ",".join(ate_ensaio), "--publicar"], cwd=ctx.c.CEN, timeout=8 * 3600)
        if r1["rc"] != 0:
            raise Parar("a Central pública parou antes da subida (rc %s)" % r1["rc"], r1["saida"].strip().splitlines()[-8:])
        pronta = _rodada_completa_ate_o_ensaio(ctx, ate_ensaio)
        if pronta is None:
            raise Parar("a rodada do encadeador terminou, mas não há rodada completa até o ensaio, posterior ao commit da Central, com o manifesto do seu carimbo",
                        ["work/central_publica_22out/rodadas/*.json", "v3.0_bancada/revisoes/manifesto_central_publica_<carimbo>.json"])
    carimbo, manifesto = pronta
    # o ensaio que vale é o DESSE manifesto (o relatório o cita), não o dry-run mais novo de qualquer origem
    ens = [p for p in _subidas(ctx, True) if manifesto.name in util.ler_texto(p / "RELATORIO.md", "replace")]
    if not ens:
        raise Parar("o ensaio da Central pública não deixou RELATORIO.md que cite o manifesto %s" % manifesto.name)
    difs = _diferencas_do_ensaio(util.ler_texto(ens[-1] / "RELATORIO.md", "replace"))
    permitido = [re.compile(x) for x in ESPERADOS_PERNA3]
    fora = [(p, e) for p, e in difs if not any(rx.match(p) for rx in permitido)]
    if fora:
        raise Parar("o ensaio da subida da Central pública difere FORA do conjunto esperado (L10): nada sobe", ["%s: %s" % x for x in fora[:20]])
    # AO LADO (27/11/2026, P0d, peça G2; a palavra D5 da gerência c1): antes do r2, a fotografia do P4 de novo (o r1 não pode tê-la mudado) e as
    # quatro condições do subir_com_guarda.py sobre o MESMO manifesto que o r2 sobe; o passo subir da cadeia confere as mesmas, e o G1 não
    # depende dele para isso. Falha: Parar, e o r2 não roda. O comando do r2 é o de antes.
    from . import site as _site
    foto_r2 = _fotografia_do_p4(ctx, modo, "C18, antes da subida (r2)") if modo == "so_portoes" else None
    guarda_r2 = _site._conferir_as_quatro(ctx, manifesto, "C18, antes da subida (r2)",
                                          "o r2 sobe este manifesto pelo passo subir da cadeia, que confere as mesmas quatro condições", premissa="")
    r2 = util.rodar(enc + ["--so", "subir", "--publicar", "--manifesto", str(manifesto)], cwd=ctx.c.CEN, timeout=2 * 3600)
    if r2["rc"] != 0:
        raise Parar("a subida da Central pública falhou (rc %s)" % r2["rc"], r2["saida"].strip().splitlines()[-8:])
    # a subida da perna 3 MUDOU o ar (index, llms, sitemap, /central/): a marca de E19 exige um relatório do leitor de IA (R1) POSTERIOR à última subida verificada
    # (achado do cético final); sem esta releitura a execução terminaria com E19 velho e só uma 2ª passada o refaria. É leitura (HTTP) + um relatório em BANC\revisoes.
    from . import site
    try:
        site._ap_e19(ctx)
    except Parar as e:
        raise Parar("a Central pública SUBIU, mas o leitor de IA (R1) depois da subida reprovou: %s" % e.motivo, e.faltam)
    return {"passos_ate_o_ensaio": len(ate_ensaio), "rodada_ate_o_ensaio": carimbo, "manifesto": manifesto.name, "diferencas_esperadas": len(difs),
            "leitor_ia_depois_da_subida": "R1 relido",
            # AO LADO (27/11/2026, P0c, peça G): o valor da chave do P5 e o que ela tirou da chamada até o ensaio
            "chave_p5": "%s=%s" % (CHAVE_P5, modo) if modo else "%s ausente ou vazia: a lista de hoje" % CHAVE_P5,
            "passos_tirados_pela_chave": list(MODOS_P5[modo]),
            # AO LADO (27/11/2026, P0d, peça G2): a fotografia do P4 e a comparação (antes do r1 e antes do r2), e a guarda antes do r2
            "fotografia_p4": foto,
            "fotografia_p4_antes_do_r2": ("igual: os %d itens conferem de novo" % len(foto_r2["itens"])) if foto_r2 else "não exigida",
            "guarda_da_subida_antes_do_r2": guarda_r2["guarda_da_subida"], "guarda_da_subida_antes_do_r2_linhas": guarda_r2.get("guarda_da_subida_linhas", [])}


def passos(ctx):
    return [Passo("C18", 3, "Central pública: 3 repositórios, /central/, um.acom", _ja_c18, aplicar=_ap_c18, pre=_pre_c18, externo=True, fase="B", longo=True, rede=True, usa_quadro=True,
                  escreve="C:\\IALD\\Central_publica\\* (push), /central/ no ar, um.acom, llms.txt, sitemap, manifesto, subida")]
