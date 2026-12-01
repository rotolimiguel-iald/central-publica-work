# -*- coding: utf-8 -*-
"""gerar_R3_7.py -- deriva a revisao R3.7 do esboco sincronizar_bancada.py a partir da R3.6 PINADA, por substituicoes ANCORADAS (gerencia c1, 26/11/2026;
ajudante; molde: cadeia_de_selo\\v415\\gerar_rodada_curta_v415.py). Nada da R3.6 e' editado: ela so' e' LIDA.

O que a R3.7 acrescenta (e nada alem disto): o contrato KERNEL_RECIBO_R3_7 do RESIDUO FORA DO MANIFESTO (o R3_4 inteiro e mais a chave residuo_fora_do_manifesto),
conferido pelo proprio esboco na guarda N1l (conferir_residuo_fora_do_manifesto); nos outros contratos qualquer removido segue recusado e a chave e' recusada.

Regras: (1) o R3.6 lido tem de ter o sha256 da ordem da gerencia E o do pino esboco_R3_6 de cadeia_de_selo\\v413\\PINOS_BN_v413.json (senao recusa, nada gravado);
(2) cada ancora tem de ocorrer EXATAMENTE uma vez no texto corrente (senao recusa, nada gravado); (3) o resultado compila; (4) grava, por temporario -> conferir
tamanho e bytes -> substituir, R3_7\\sincronizar_bancada.py, R3_7\\DIFERENCAS_R3_6_R3_7.json (cada substituicao: porque, ancora, texto novo, sha256 do texto antes e
depois dela) e R3_7\\DIFF_R3_6_R3_7.patch (o diff unificado, para a revisao). Com --conferir: deriva em memoria e so' confere que os arquivos em disco sao os
derivados (nada gravado). Recusa -O (as guardas sao assert). rc 0 pronto/confere; rc 1 recusa.
uso: python -I -B -X utf8 gerar_R3_7.py [--conferir]"""
import sys

if sys.flags.optimize:
    raise SystemExit("RECUSO: rodar sem -O / PYTHONOPTIMIZE (as guardas sao assert)")
sys.dont_write_bytecode = True
import difflib
import hashlib
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))                       # ...\work\bancada_vinculo_12out\R3_7
VINCULO = os.path.dirname(AQUI)                                         # ...\work\bancada_vinculo_12out
WORK = os.path.dirname(VINCULO)                                         # ...\work
R36 = os.path.join(VINCULO, "R3_6", "sincronizar_bancada.py")
R36_SHA_DA_ORDEM = "bf5ad5c99d05fa574a8ba51ec41926a0f3e1af6b79910ff836924d839bea0433"   # [INPUT] o sha256 que a ordem da gerencia de 26/11 da' ao R3.6
PINOS_V413 = os.path.join(WORK, "cadeia_de_selo", "v413", "PINOS_BN_v413.json")
SAIDA = os.path.join(AQUI, "sincronizar_bancada.py")
DIFERENCAS = os.path.join(AQUI, "DIFERENCAS_R3_6_R3_7.json")
PATCH = os.path.join(AQUI, "DIFF_R3_6_R3_7.patch")
sha = lambda b: hashlib.sha256(b).hexdigest()


class Recusa(Exception):
    pass


CABECALHO_R3_7 = (
    "R3.7 (26/11/2026): um conserto pedido pela gerencia c1 antes do B(n) pos-selo da v415 (B21-v413 -> B22-v415), que a R3.6 recusaria na N1l: `_check_damming.lean` (226 B, cinco linhas de #print axioms, de 31/08/2026) esta no\n"
    "formal_files_sha256 do manifesto do kernel pinado pelo selo v413 (1941 arquivos) e nao no pinado pelo selo v415 (2027): um residuo solto em Nos\\\\tgl_kernel\\\\ que a v413 contava no hash formal e que, pela regra selada desde a v414\n"
    "(registros_v414.arquivo_unico_v414.verdict com FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED: o hash formal conta so o que o programa embute), deixou de ser contado; nunca foi embutido no um.py nem importado por arquivo embutido (fatos\n"
    "medidos em cadeia_de_selo\\\\v415\\\\RESIDUO_FORA_DO_MANIFESTO_v415.json). A R3.7 acrescenta UM contrato novo, explicito e separado: KERNEL_RECIBO_R3_7, o do RESIDUO FORA DO MANIFESTO, que exige tudo o que o KERNEL_RECIBO_R3_4\n"
    "exige e mais a chave `residuo_fora_do_manifesto` = {declaracao: {path, sha256}, arquivos: {caminho: sha256 no ANTES}}; na N1l os removidos tem de ser EXATAMENTE os declarados, e cada um e conferido pelo PROPRIO esboco\n"
    "(conferir_residuo_fora_do_manifesto), sem confiar na declaracao: fora de TGL/ e TGLExt/ (nem a raiz, nem TGL.lean, nem o Audit); o sha do ANTES == o declarado; nenhum .lean do manifesto novo, lido na arvore so-fontes do recibo,\n"
    "o importa; o selo lido do Nos traz a regra do arquivo unico; no disco do Nos ele nao existe ou tem o sha do ANTES; e a declaracao (o sha dado, JSON estrito, esquema iald.residuo_fora_do_manifesto/v1, a do manifesto do kernel que\n"
    "o selo pina e a do um.py do Nos, os mesmos caminhos, nunca embutidos na v413 nem na v415, sem importador embutido). R3_7 sem removido e recusado (o contrato certo e o R3_4). O contrato novo nao afrouxa nenhum controle: nos\n"
    "contratos R3_2, R3_4 e R3_6 qualquer removido segue recusado como na R3.6, e a chave `residuo_fora_do_manifesto` num deles e recusada; a regra das pedras e todo o resto ficam como estao. O detalhe do T17 e o pino do recibo\n"
    "dizem RESIDUO FORA DO MANIFESTO (R3.7): <caminhos>. A conferencia do recibo pre-selo nao muda (por identidade e por pino, nunca pelo hash do esboco): o recibo pre-selo gerado pela R3.6 segue valendo. O resto e a R3.6,\n"
    "byte a byte (diferencas em R3_7\\\\DIFERENCAS_R3_6_R3_7.json e R3_7\\\\DIFF_R3_6_R3_7.patch, geradas por R3_7\\\\gerar_R3_7.py).\n"
    "\n")

FUNCAO_RESIDUO = r'''def _modulos_importados(texto):
    """R3.7: os modulos que as linhas `import` de uma fonte Lean nomeiam: varios por linha, com ou sem os guillemets, depois de public/private/meta e de
    `all`. Conservador: toda linha que comeca por import conta, ate dentro de comentario de bloco (pode recusar a mais, nunca a menos)."""
    mods = set()
    for linha in texto.splitlines():
        s = linha.split("--", 1)[0].split()
        while s and s[0] in ("public", "private", "meta"):
            s = s[1:]
        if not s or s[0] != "import":
            continue
        s = s[1:]
        if s and s[0] == "all":
            s = s[1:]
        mods.update(t.replace("\u00ab", "").replace("\u00bb", "") for t in s)
    return mods


def conferir_residuo_fora_do_manifesto(r, removidos, fa, ff, arvore, nos_info):
    """R3.7: o RESIDUO FORA DO MANIFESTO (contrato KERNEL_RECIBO_R3_7). `removidos` = os arquivos formais do ANTES (formal_files_antes, `fa`) que o manifesto do
    kernel pinado pelo selo (`ff`) nao lista. So passam declarados em residuo_fora_do_manifesto = {declaracao: {path, sha256}, arquivos: {caminho: sha256 no ANTES}},
    com `arquivos` == os removidos, EXATAMENTE; e o PROPRIO esboco confere cada um, sem confiar na declaracao:
      (1) nao esta sob TGL/ nem TGLExt/ (barras normalizadas, sem caixa) e nao e a raiz TGLExt.lean, nem TGL.lean, nem TGL/Audit.lean;
      (2) o sha256 no ANTES (fa) == o declarado em `arquivos`;
      (3) nenhum .lean do manifesto pinado pelo selo, lido na arvore so-fontes do recibo, tem linha import do modulo (caminho sem .lean, / -> .; com ou sem guillemets);
      (4) o selo do Nos que o esboco leu (nos_info._selo_raw) traz registros_v414.arquivo_unico_v414.verdict com FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED;
      (5) no disco, <Nos>\\tgl_kernel\\<caminho> nao existe ou tem o sha256 do ANTES;
      (6) a declaracao existe, tem o sha256 dado, e JSON estrito, esquema iald.residuo_fora_do_manifesto/v1, novo.manifesto_do_kernel_sha256 == o manifesto do kernel
          que o selo pina, novo.um_py_sha256 == o um.py do Nos, e o conjunto sairam_do_manifesto[*].caminho == os removidos, cada item com embutido_no_um_py_v413 == false,
          embutido_no_um_py_v415 == false e arquivos_embutidos_na_v415_que_o_importam == [].
    Sem removido: recusa (o contrato certo e o R3_4). Devolve o dicionario do pino; qualquer falha = Recusa."""
    removidos = sorted(removidos)
    if not removidos:
        raise Recusa("RESIDUO_SEM_REMOVIDO: nenhum arquivo formal do ANTES saiu do manifesto pinado pelo selo; o contrato %s so serve ao residuo fora do manifesto "
                     "(sem removido, o contrato e o %s)" % (KERNEL_CONTRATO_R3_7, KERNEL_CONTRATO))
    if not isinstance(r, dict) or set(r) != {"declaracao", "arquivos"}:
        raise Recusa("RESIDUO_MAL_FORMADO: residuo_fora_do_manifesto exige exatamente {declaracao, arquivos} (veio %r)" % (sorted(r) if isinstance(r, dict) else type(r).__name__,))
    dec, arq = r["declaracao"], r["arquivos"]
    if not isinstance(dec, dict) or set(dec) != {"path", "sha256"} or not isinstance(dec.get("path"), str) or not _hex64(dec.get("sha256")):
        raise Recusa("RESIDUO_MAL_FORMADO: declaracao exige exatamente {path, sha256} (sha256 de 64 hex)")
    if not isinstance(arq, dict) or not arq or not all(isinstance(c, str) and _hex64(v) for c, v in arq.items()):
        raise Recusa("RESIDUO_MAL_FORMADO: arquivos exige o mapa NAO vazio {caminho relativo: sha256 no ANTES}")
    if sorted(arq) != removidos:
        raise Recusa("RESIDUO_NAO_E_O_REMOVIDO: os arquivos declarados %s != os removidos do manifesto pinado pelo selo %s (exigidos exatamente os mesmos)"
                     % (sorted(arq)[:5], removidos[:5]))
    # (3) uma passada: quem importa o que, entre os .lean do manifesto pinado pelo selo, lidos na arvore so-fontes do recibo
    importadores, n_lidos = {}, 0
    for rel in sorted(ff):
        if not str(rel).lower().endswith(".lean"):
            continue
        try:
            fp = relativo_seguro(rel, arvore)
        except Recusa as exc:
            raise Recusa("RESIDUO_IMPORT_NAO_CONFERIVEL: %s: %s" % (rel, exc))
        if not fp.is_file():
            raise Recusa("RESIDUO_IMPORT_NAO_CONFERIVEL: %s (do manifesto pinado pelo selo) ausente na arvore %s" % (rel, arvore))
        try:
            texto = fp.read_bytes().decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise Recusa("RESIDUO_IMPORT_NAO_CONFERIVEL: %s nao e UTF-8 (%s)" % (rel, exc))
        n_lidos += 1
        for m_ in _modulos_importados(texto):
            importadores.setdefault(m_, []).append(rel)
    nunca = {x.casefold() for x in RESIDUO_NUNCA}
    modulos = {}
    for c in removidos:
        n_ = c.replace("\\", "/")
        if n_.casefold().startswith(("tgl/", "tglext/")) or n_.casefold() in nunca:
            raise Recusa("RESIDUO_NA_BIBLIOTECA: %s esta sob TGL/ ou TGLExt/, ou e a raiz, TGL.lean ou o Audit: isso nao e residuo, e remocao nao e pedra (N1l)" % c)
        if str(fa.get(c) or "").lower() != arq[c].lower():
            raise Recusa("RESIDUO_SHA_DIVERGE: %s: o sha256 no ANTES (formal_files_antes) %s != o declarado %s" % (c, str(fa.get(c))[:16], arq[c][:16]))
        mod = n_[:-len(".lean")].replace("/", ".") if n_.lower().endswith(".lean") else None
        if mod is not None and importadores.get(mod):
            raise Recusa("RESIDUO_IMPORTADO: %s (modulo %s) e importado por %d arquivo(s) do manifesto pinado pelo selo, lidos na arvore %s: %s"
                         % (c, mod, len(importadores[mod]), arvore, importadores[mod][:5]))
        modulos[c] = mod
    # (4) a regra selada, no selo que o esboco leu do Nos
    selo_raw = nos_info.get("_selo_raw")
    if not isinstance(selo_raw, bytes):
        raise Recusa("RESIDUO_SEM_A_REGRA_SELADA: o selo do Nos nao foi lido pelo esboco (a regra do arquivo unico nao e conferivel)")
    try:
        selo = json_estrito(selo_raw)
    except ValueError as exc:
        raise Recusa("RESIDUO_SEM_A_REGRA_SELADA: o selo lido nao e JSON estrito: %s" % exc)
    reg_ = selo.get("registros_v414") if isinstance(selo, dict) else None
    au = reg_.get("arquivo_unico_v414") if isinstance(reg_, dict) else None
    verdict = au.get("verdict") if isinstance(au, dict) else None
    if not isinstance(verdict, str) or RESIDUO_REGRA_SELADA not in verdict:
        raise Recusa("RESIDUO_SEM_A_REGRA_SELADA: o selo lido nao traz registros_v414.arquivo_unico_v414.verdict com %s (veio %r)" % (RESIDUO_REGRA_SELADA, str(verdict)[:80]))
    # (5) o disco do Nos
    nos_dir = nos_info.get("dir")
    if not isinstance(nos_dir, str) or not nos_dir:
        raise Recusa("RESIDUO_NO_DISCO_NAO_CONFERIVEL: o esboco nao tem a pasta do Nos")
    nk = Path(nos_dir) / "tgl_kernel"
    disco = {}
    for c in removidos:
        try:
            dp_ = relativo_seguro(c.replace("\\", "/"), nk)
        except Recusa as exc:
            raise Recusa("RESIDUO_CAMINHO_INVALIDO: %s: %s" % (c, exc))
        if os.path.lexists(dp_):
            if not dp_.is_file():
                raise Recusa("RESIDUO_NO_DISCO_NAO_E_ARQUIVO: %s" % dp_)
            h_ = sha256(dp_.read_bytes())
            if h_ != str(fa[c]).lower():
                raise Recusa("RESIDUO_NO_DISCO_DIVERGE: %s no disco do Nos (%s) nao e o do ANTES (%s)" % (dp_, h_[:16], str(fa[c])[:16]))
            disco[c] = "presente_com_o_sha_do_antes"
        else:
            disco[c] = "ausente"
    # (6) a declaracao
    dp = Path(dec["path"])
    if not dp.is_absolute() or not dp.is_file():
        raise Recusa("RESIDUO_DECLARACAO_AUSENTE: %s (exigido o caminho absoluto de um arquivo)" % dp)
    db = dp.read_bytes()
    if sha256(db) != dec["sha256"].lower():
        raise Recusa("RESIDUO_DECLARACAO_SHA_DIVERGE: %s tem sha256 %s e o recibo da %s" % (dp, sha256(db)[:16], dec["sha256"][:16]))
    try:
        d = json_estrito(db)
    except ValueError as exc:
        raise Recusa("RESIDUO_DECLARACAO_ILEGIVEL: %s (JSON estrito): %s" % (dp, exc))
    if not isinstance(d, dict) or d.get("esquema") != RESIDUO_ESQUEMA:
        raise Recusa("RESIDUO_DECLARACAO_ESQUEMA: esquema %r (exigido %s)" % (d.get("esquema") if isinstance(d, dict) else None, RESIDUO_ESQUEMA))
    novo = d.get("novo") if isinstance(d.get("novo"), dict) else {}
    km_sha = str((nos_info.get("kernel") or {}).get("sha256") or "").lower()
    um_sha = str((nos_info.get("um_py") or {}).get("sha256") or "").lower()
    if not _hex64(km_sha) or str(novo.get("manifesto_do_kernel_sha256") or "").lower() != km_sha:
        raise Recusa("RESIDUO_DECLARACAO_DE_OUTRO_KERNEL: novo.manifesto_do_kernel_sha256 %s != o manifesto do kernel que o selo pina %s"
                     % (str(novo.get("manifesto_do_kernel_sha256"))[:16], km_sha[:16]))
    if not _hex64(um_sha) or str(novo.get("um_py_sha256") or "").lower() != um_sha:
        raise Recusa("RESIDUO_DECLARACAO_DE_OUTRO_UM_PY: novo.um_py_sha256 %s != o um.py do Nos %s" % (str(novo.get("um_py_sha256"))[:16], um_sha[:16]))
    sairam = d.get("sairam_do_manifesto")
    if not isinstance(sairam, list) or not all(isinstance(i, dict) and isinstance(i.get("caminho"), str) for i in sairam):
        raise Recusa("RESIDUO_DECLARACAO_SEM_SAIDAS: sairam_do_manifesto exige uma lista de objetos com caminho")
    caminhos = [i["caminho"] for i in sairam]
    if len(set(caminhos)) != len(caminhos) or sorted(caminhos) != removidos:
        raise Recusa("RESIDUO_DECLARACAO_OUTROS_CAMINHOS: sairam_do_manifesto %s != os removidos %s" % (sorted(caminhos)[:5], removidos[:5]))
    for i in sairam:
        if i.get("embutido_no_um_py_v413") is not False or i.get("embutido_no_um_py_v415") is not False or i.get("arquivos_embutidos_na_v415_que_o_importam") != []:
            raise Recusa("RESIDUO_DECLARACAO_EMBUTIDO_OU_IMPORTADO: %s: embutido_no_um_py_v413=%r, embutido_no_um_py_v415=%r, arquivos_embutidos_na_v415_que_o_importam=%r "
                         "(exigidos false, false e [])" % (i["caminho"], i.get("embutido_no_um_py_v413"), i.get("embutido_no_um_py_v415"), i.get("arquivos_embutidos_na_v415_que_o_importam")))
    frase = "RESIDUO FORA DO MANIFESTO (R3.7): %s" % ", ".join(removidos)
    return dict(frase=frase, arquivos={c: arq[c].lower() for c in removidos}, modulos=modulos, importado_por=dict((c, []) for c in removidos),
                arquivos_lean_do_manifesto_novo_lidos_na_arvore=n_lidos, no_disco_do_nos=disco,
                regra_selada=dict(onde="registros_v414.arquivo_unico_v414.verdict do selo lido do Nos", contem=RESIDUO_REGRA_SELADA, verdict_sha256=sha256(verdict.encode("utf-8"))),
                declaracao=dict(path=str(dp), sha256=sha256(db), esquema=RESIDUO_ESQUEMA, novo_manifesto_do_kernel_sha256=km_sha, novo_um_py_sha256=um_sha),
                frase_longa=("%s (declarado em %s, sha16 %s; conferido pelo esboco: fora de TGL/ e TGLExt/, nem raiz nem Audit; o sha do ANTES == o declarado; nenhum dos %d .lean "
                             "do manifesto pinado pelo selo, lidos na arvore, o importa; o selo lido traz %s; no disco do Nos: %s; a declaracao e a do manifesto do kernel %s e do um.py "
                             "%s, os mesmos caminhos, nunca embutidos nem importados)" % (frase, dp.name, sha256(db)[:16], n_lidos, RESIDUO_REGRA_SELADA,
                                                                                           ", ".join("%s %s" % (c, disco[c]) for c in removidos), km_sha[:16], um_sha[:16])),
                nota="R3.7: o arquivo deixou de ser CONTADO pelo hash formal (a regra selada do arquivo unico); nao e pedra, nada foi apagado; nao move selo nem gate")


'''

SUBS = [
    ("a marca de arquivo gerado (linha 2, comentario: o docstring do modulo segue o mesmo)",
     '# -*- coding: utf-8 -*-\n"""sincronizar_bancada.py -- o elo B(n)',
     '# -*- coding: utf-8 -*-\n# GERADO por bancada_vinculo_12out\\R3_7\\gerar_R3_7.py a partir de R3_6\\sincronizar_bancada.py (sha256 %(r36)s); nao editar a mao: as diferencas estao em DIFERENCAS_R3_6_R3_7.json.\n'
     '"""sincronizar_bancada.py -- o elo B(n)'),
    ("(a) a revisao no titulo e o paragrafo da R3.7 no cabecalho, no estilo dos outros",
     'vincula a Bancada Um ao um.py selado.  REVISAO R3.6 (13/11/2026).\n\nR3.6 (13/11/2026): um conserto pedido pela gerencia c1',
     'vincula a Bancada Um ao um.py selado.  REVISAO R3.7 (26/11/2026).\n\n' + CABECALHO_R3_7 + 'R3.6 (13/11/2026): um conserto pedido pela gerencia c1'),
    ("(a) REVISAO", 'REVISAO = "R3.6 (13/11/2026)"', 'REVISAO = "R3.7 (26/11/2026)"'),
    ("(b) o contrato novo KERNEL_RECIBO_R3_7, admitido ao lado dos atuais, e as constantes da conferencia do residuo",
     'KERNEL_CONTRATOS_ADMITIDOS = (KERNEL_CONTRATO_R3_2, KERNEL_CONTRATO, KERNEL_CONTRATO_R3_6)\n',
     'KERNEL_CONTRATO_R3_7 = "KERNEL_RECIBO_R3_7"   # R3.7: o recibo do RESIDUO FORA DO MANIFESTO (o R3_4 inteiro + residuo_fora_do_manifesto); a chave so existe neste contrato\n'
     'KERNEL_CONTRATOS_ADMITIDOS = (KERNEL_CONTRATO_R3_2, KERNEL_CONTRATO, KERNEL_CONTRATO_R3_6, KERNEL_CONTRATO_R3_7)\n'
     'RESIDUO_ESQUEMA = "iald.residuo_fora_do_manifesto/v1"         # R3.7: o esquema da declaracao do residuo\n'
     'RESIDUO_REGRA_SELADA = "FORMAL_HASH_COUNTS_ONLY_THE_EMBEDDED"   # R3.7: o que registros_v414.arquivo_unico_v414.verdict do selo lido tem de conter\n'
     'RESIDUO_NUNCA = ("TGLExt.lean", "TGL.lean", "TGL/Audit.lean")   # R3.7: as raizes e o Audit nunca sao residuo (nem nada sob TGL/ ou TGLExt/)\n'),
    ("(c) a funcao da conferencia do residuo, antes de verificar_kernel_recibo",
     'def verificar_kernel_recibo(kp, versao, nos_info, sha_esperado=None, recibo_pre_selo=None, sandbox=False, criterios=None):\n',
     FUNCAO_RESIDUO + 'def verificar_kernel_recibo(kp, versao, nos_info, sha_esperado=None, recibo_pre_selo=None, sandbox=False, criterios=None):\n'),
    ("(c) o docstring de verificar_kernel_recibo ganha o item (h)",
     '          os contratos R3_2 e R3_4 seguem como na R3.5.\n    Devolve (passa, detalhe, pino)."""\n',
     '          os contratos R3_2 e R3_4 seguem como na R3.5.\n'
     '      (h) R3.7: o contrato KERNEL_RECIBO_R3_7 e o do RESIDUO FORA DO MANIFESTO: o R3_4 inteiro e mais residuo_fora_do_manifesto; na N1l os removidos tem de ser\n'
     '          EXATAMENTE os declarados, e cada um e conferido pelo proprio esboco (conferir_residuo_fora_do_manifesto); sem removido, recusa; nos contratos R3_2, R3_4 e\n'
     '          R3_6 qualquer removido segue recusado e a chave residuo_fora_do_manifesto e recusada.\n'
     '    Devolve (passa, detalhe, pino)."""\n'),
    ("(b) a chave residuo_fora_do_manifesto so existe no contrato R3_7 (como versao_sem_pedra_nova so existe no R3_6), e o R3_7 a exige",
     '    if sem_pedra and k.get("versao_sem_pedra_nova") is not True:\n'
     '        return falha("o contrato %s e o da versao SEM pedra nova e exige versao_sem_pedra_nova=true (veio %r) (R3.6)" % (KERNEL_CONTRATO_R3_6, k.get("versao_sem_pedra_nova")))\n',
     '    if sem_pedra and k.get("versao_sem_pedra_nova") is not True:\n'
     '        return falha("o contrato %s e o da versao SEM pedra nova e exige versao_sem_pedra_nova=true (veio %r) (R3.6)" % (KERNEL_CONTRATO_R3_6, k.get("versao_sem_pedra_nova")))\n'
     '    # R3.7: o recibo do RESIDUO FORA DO MANIFESTO tem contrato proprio; a chave que o declara so existe nele, e nele e obrigatoria\n'
     '    residuo = (k.get("contrato") == KERNEL_CONTRATO_R3_7)\n'
     '    if not residuo and "residuo_fora_do_manifesto" in k:\n'
     '        return falha("a chave residuo_fora_do_manifesto so existe no contrato %s (o recibo e %r) (R3.7)" % (KERNEL_CONTRATO_R3_7, k.get("contrato")))\n'
     '    if residuo and "residuo_fora_do_manifesto" not in k:\n'
     '        return falha("o contrato %s e o do residuo fora do manifesto e exige a chave residuo_fora_do_manifesto (R3.7)" % KERNEL_CONTRATO_R3_7)\n'),
    ("(b) o R3_7 exige tudo o que o R3_4 exige: tambem admite modulos_de_auditoria (os outros contratos seguem recusando a chave)",
     '        if k["contrato"] != KERNEL_CONTRATO:\n'
     '            return falha("modulos_de_auditoria so existe no contrato %s (o recibo e %s) (R3.4)" % (KERNEL_CONTRATO, k["contrato"]))\n',
     '        if k["contrato"] not in (KERNEL_CONTRATO, KERNEL_CONTRATO_R3_7):\n'
     '            return falha("modulos_de_auditoria so existe no contrato %s e no %s, que o herda (o recibo e %s) (R3.4; R3.7)" % (KERNEL_CONTRATO, KERNEL_CONTRATO_R3_7, k["contrato"]))\n'),
    ("(c) a guarda N1l: fora do R3_7 tudo como hoje (qualquer removido recusa); no R3_7, os removidos == os declarados, conferidos pelo esboco",
     '    removidos = sorted(set(fa) - set(ff))\n'
     '    if removidos:\n'
     '        return falha("%d arquivo(s) formal(is) do ANTES ausente(s) no manifesto pinado pelo selo (ex.: %s): remocao nao e pedra (N1l)" % (len(removidos), removidos[0]))\n',
     '    removidos = sorted(set(fa) - set(ff))\n'
     '    if removidos and not residuo:\n'
     '        return falha("%d arquivo(s) formal(is) do ANTES ausente(s) no manifesto pinado pelo selo (ex.: %s): remocao nao e pedra (N1l)" % (len(removidos), removidos[0]))\n'
     '    # R3.7: no contrato do residuo os removidos sao EXATAMENTE os declarados, e cada um e conferido aqui (nada da declaracao passa sem conferencia)\n'
     '    residuo_info = None\n'
     '    if residuo:\n'
     '        try:\n'
     '            residuo_info = conferir_residuo_fora_do_manifesto(k["residuo_fora_do_manifesto"], removidos, fa, ff, arvore, nos_info)\n'
     '        except Recusa as exc:\n'
     '            return falha("%s (N1l, R3.7)" % exc)\n'),
    ("(d) o pino diz o residuo (so no R3_7: os outros contratos ficam com o pino de hoje)",
     '    if sem_pedra:\n        pino.update(kernel_igual_ao_anterior=dict(',
     '    if residuo_info is not None:\n        pino.update(residuo_fora_do_manifesto=residuo_info)\n    if sem_pedra:\n        pino.update(kernel_igual_ao_anterior=dict('),
    ("(d) o detalhe diz RESIDUO FORA DO MANIFESTO (R3.7): <caminhos> (so no R3_7: o detalhe dos outros contratos fica igual)",
     '        criterios.get("x19"), pino["antes"]), pino\n\n\ndef _arquivo_executado_e_pinado',
     '        criterios.get("x19"), pino["antes"]) + ("; %s" % residuo_info["frase_longa"] if residuo_info is not None else ""), pino\n\n\ndef _arquivo_executado_e_pinado'),
]


def ler_r36():
    raw = open(R36, "rb").read()
    h = sha(raw)
    if h != R36_SHA_DA_ORDEM:
        raise Recusa("o R3.6 em disco (%s) nao tem o sha256 da ordem (%s)" % (h, R36_SHA_DA_ORDEM))
    pin = json.load(open(PINOS_V413, encoding="utf-8"))["esboco_R3_6"]
    if os.path.normcase(os.path.abspath(pin["path"])) != os.path.normcase(os.path.abspath(R36)) or pin["sha256"] != h:
        raise Recusa("o R3.6 lido nao e o pino esboco_R3_6 de PINOS_BN_v413.json (%s, %s)" % (pin["path"], str(pin["sha256"])[:16]))
    return raw


def derivar(raw):
    """o texto da R3.7, derivado do da R3.6 pelas SUBS ancoradas; devolve (bytes, linhas do registro)."""
    t = raw.decode("utf-8")
    linhas = []
    for i, (porque, ancora, novo) in enumerate(SUBS, 1):
        novo = novo.replace("%(r36)s", sha(raw)) if "%(r36)s" in novo else novo
        n = t.count(ancora)
        if n != 1:
            raise Recusa("a ancora %d (%s) ocorre %d vez(es) no texto corrente (exigido exatamente 1)" % (i, porque, n))
        antes = sha(t.encode("utf-8"))
        t = t.replace(ancora, novo)
        linhas.append({"n": i, "porque": porque, "ancora": ancora, "texto_novo": novo, "ocorrencias_da_ancora": n,
                       "sha256_antes": antes, "sha256_depois": sha(t.encode("utf-8"))})
    compile(t, SAIDA, "exec")
    return t.encode("utf-8"), linhas


def gravar(p, dados):
    if os.path.exists(p):
        bak = p + ".bak_" + __import__("time").strftime("%Y%m%d_%H%M%S")
        with open(bak, "xb") as fh:
            fh.write(open(p, "rb").read())
        assert open(bak, "rb").read() == open(p, "rb").read(), ("o backup de bytes nao confere", bak)
    with open(p + ".tmp", "wb") as fh:
        fh.write(dados)
    assert os.path.getsize(p + ".tmp") == len(dados), ("escrita truncada", p)
    os.replace(p + ".tmp", p)
    assert open(p, "rb").read() == dados, ("o arquivo gravado nao e o derivado", p)


def main(argv):
    conferir = argv == ["--conferir"]
    if argv and not conferir:
        raise Recusa("uso: gerar_R3_7.py [--conferir]")
    raw = ler_r36()
    novo, linhas = derivar(raw)
    a, b = raw.decode("utf-8").splitlines(keepends=True), novo.decode("utf-8").splitlines(keepends=True)
    patch = "".join(difflib.unified_diff(a, b, "R3_6/sincronizar_bancada.py", "R3_7/sincronizar_bancada.py", n=2)).encode("utf-8")
    mais = sum(1 for l in patch.decode("utf-8").splitlines() if l.startswith("+") and not l.startswith("+++"))
    menos = sum(1 for l in patch.decode("utf-8").splitlines() if l.startswith("-") and not l.startswith("---"))
    doc = {"esquema": "iald.diferencas_do_esboco/v1", "o_que": "a R3.7 do esboco sincronizar_bancada.py, derivada da R3.6 pinada por substituicoes ancoradas (cada ancora exatamente uma vez)",
           "quem": "gerencia c1 (ajudante): bancada_vinculo_12out\\R3_7\\gerar_R3_7.py",
           "gerador": {"path": os.path.abspath(__file__), "sha256": sha(open(os.path.abspath(__file__), "rb").read())},
           "base": {"path": R36, "sha256": sha(raw), "bytes": len(raw), "linhas": len(a), "revisao": "R3.6 (13/11/2026)",
                    "pino": "cadeia_de_selo\\v413\\PINOS_BN_v413.json[esboco_R3_6] == o sha256 da ordem da gerencia de 26/11"},
           "resultado": {"path": SAIDA, "sha256": sha(novo), "bytes": len(novo), "linhas": len(b), "revisao": "R3.7 (26/11/2026)"},
           "n_substituicoes": len(linhas), "linhas_do_diff": {"acrescentadas": mais, "retiradas": menos},
           "patch": {"path": PATCH, "sha256": sha(patch)},
           "substituicoes": linhas,
           "estatuto": "[REAL] derivado e conferido por script; a R3.6 nao foi tocada; nao move selo nem gate"}
    dados = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if conferir:
        prob = []
        if not os.path.exists(SAIDA) or open(SAIDA, "rb").read() != novo:
            prob.append("o R3.7 em disco nao e o derivado da R3.6 pinada")
        if not os.path.exists(PATCH) or open(PATCH, "rb").read() != patch:
            prob.append("o patch em disco nao e o derivado")
        if os.path.exists(DIFERENCAS):
            dd = json.load(open(DIFERENCAS, encoding="utf-8"))
            if dd.get("resultado", {}).get("sha256") != sha(novo) or dd.get("base", {}).get("sha256") != sha(raw) or [x["sha256_depois"] for x in dd.get("substituicoes", [])] != [x["sha256_depois"] for x in linhas]:
                prob.append("DIFERENCAS_R3_6_R3_7.json nao e o da derivacao")
        else:
            prob.append("sem DIFERENCAS_R3_6_R3_7.json")
        for p_ in prob:
            print("NAO CONFERE:", p_)
        print("CONFERE: R3.7 == derivacao da R3.6 pinada (%d substituicoes, +%d -%d linhas), sha16 %s" % (len(linhas), mais, menos, sha(novo)[:16]) if not prob else "RECUSADO")
        return 1 if prob else 0
    gravar(SAIDA, novo)
    gravar(PATCH, patch)
    gravar(DIFERENCAS, dados)
    print("R3.7: %s (%d B, %d linhas, sha256 %s)" % (SAIDA, len(novo), len(b), sha(novo)))
    print("base R3.6: sha256 %s (%d linhas) | %d substituicoes ancoradas | diff: +%d -%d linhas" % (sha(raw), len(a), len(linhas), mais, menos))
    print("DIFERENCAS: %s sha256 %s | patch: %s sha256 %s" % (DIFERENCAS, sha(open(DIFERENCAS, "rb").read()), PATCH, sha(patch)))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except Recusa as exc:
        print("RECUSADO:", exc, "(nada foi gravado)")
        sys.exit(1)
