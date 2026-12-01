# -*- coding: utf-8 -*-
"""O um.acom PÚBLICO da Central (ordem do operador, 22/10/2026: «a possibilidade, inclusive, de modo público, de colapsarem a central
inteira em um.acom e baixarem na sua própria máquina, esse é o único acesso público de baixar direto na central ... porque é um método de
demonstrar o acom e liberar todos os códigos»).
Usa o PRÓPRIO dispositivo da Central (backend/app/um_acom.py: árvore -> tar -> ACOM sem perdas -> AES-256-GCM -> contêiner TGLACOM1),
com a chave universal pública da casa (a mesma declarada no site para a oncologia).
AO LADO (26/11/2026, claude-site-custodia, C18 v415): a árvore é o NÚCLEO PÚBLICO da mesma rodada, byte a byte.
  - Todo membro não gerado vem do PREPARO do núcleo (C:\\IALD\\Central_publica\\central-publica, ou --nucleo), com os bytes e o sha256 da
    sua entrada no INDICE_PUBLICO.json (a entrada igual_a lê o original) e sem remascarar: os bytes já chegam mascarados pela esteira.
  - Só entra o que está na TABELA abaixo. Membro fora dela, ou fonte fora do índice, PARA com o nome, e nada é gravado.
  - O FINAL de cada patente só entra com o sha256_publicado de manter_versao_publica (ACOMPANHAMENTO_SO_PRIVADO.json), e o manifesto só
    entra junto do FINAL que descreve: final_sha256 = sha256 do FINAL e combined_sha256 = COMBINED_SHA256. Se o par não fecha, PARA.
  - Gerados aqui: o VÍNCULO PATENTÁRIO (dos dockets, só os campos do vínculo: "pedido de patente depositado"), o MANIFESTO.json e o
    LEIA-ME.md. O critério público é o da constante R7_2_CRITERIO_PUBLICO.
Depois de selar, ABRE de volta com o mesmo módulo e confere cada SHA-256 e a meta-cadeia. Grava só na pasta de saída.
AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b):
  - o um.acom NÃO cita o sha256 do INDICE_PUBLICO.json (a cadeia regrava o índice depois do passo acom: README e raiz) e diz de que
    commit o núcleo saiu (origem_commit, o sha completo); índice sem origem_commit válido PARA;
  - as redações que afirmam os pacotes FINAL de DATA_DOS_FINAL e o docket dentro deles só entram se for verdade: cada pacote empacotado
    é, byte a byte, o do commit de restaurar_de (um só, da data DATA_DOS_FINAL no git do núcleo) e traz o docket; senão, PARA;
  - a gravação não deixa temporário e não casa contêiner novo com cartão velho (o um.acom é trocado por último; troca que falha desfaz as
    já feitas).
Uso: <python do backend> gerar_um_acom_publico.py <pasta_saida> [--nucleo <preparo do núcleo>] [--acompanhamento <json da decisão>]"""
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era, na docstring (backup .bak_20261126_210903_c18_p0):
#   A árvore segue o critério público do operador:
#     - fica: o núcleo da TGL (TGL_CORE_MEMORY, com os dados pessoais mascarados e as notas operacionais omitidas, à vista), a forma canônica,
#       a fronteira teórica; por patente: o código FINAL, o manifesto de integridade, o selo de rodagem, a cadeia de prova verificada e o
#       VÍNCULO PATENTÁRIO (número, título, depósito, prioridade, jurisdição, PCT: «pedido de patente depositado»);
#     - sai: a memória/leitura de cada patente, prazos, lembretes, alertas, anuidades, ações de escritório, recibos e pagamentos.
#   Uso: <python do backend> gerar_um_acom_publico.py <pasta_saida>
import argparse, ast, base64, hashlib, io, json, os, re, subprocess, sys, time, zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
sys.path.insert(0, r"C:\IALD\Central de Patentes\backend")
from mascara_pii import mascarar            # noqa: E402  (AO LADO, 26/11/2026: só nos membros GERADOS, o vínculo)
try:
    from mascara_pii import MASK_CONVITE    # noqa: E402  (o marcador do convite do TestFlight mora na máscara única)
except ImportError:
    raise SystemExit("gerar_um_acom_publico: a máscara única (mascara_pii.py) não tem MASK_CONVITE — PARAR")
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era `from filtro_operacional import filtrar_markdown  # noqa: E402`. Os .md vêm do
# núcleo já filtrados pela esteira, e o gerador não refiltra.
from app import um_acom as UM               # noqa: E402
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era `from app import config as C  # noqa: E402`. As fontes eram as pastas
# PRIVADAS (C.MEMORY, C.CENTRAL, C.PATENTS_DIR).
import yaml                                 # noqa: E402
from vinculo_patentario import ler_vinculos  # noqa: E402  (a fonte única do vínculo: os dockets, só os campos do vínculo)

NUCLEO_PADRAO = Path(r"C:\IALD\Central_publica\central-publica")
DECISAO_PADRAO = W / "ACOMPANHAMENTO_SO_PRIVADO.json"

# ── As redações R7, como a gerência c1 as ratificou em 26/11/2026 (as do LEIA-ME do um.acom e a do MANIFESTO). São constantes: trocar
# uma é trocar uma linha. A frase das patentes sem pacote FINAL só entra se as que ficaram sem pacote forem exatamente as que ela nomeia;
# se forem outras, o gerador PARA, para nenhum texto público dizer o que não é. ──
R7_1_CAMADA_DOS_FINAL = "Os pacotes FINAL deste um.acom são os de 13/11/2026; a versão corrente do código de cada patente está no repositório público `central-publica`."
R7_1_SEM_FINAL = "MQC e APRENDIZADO_CONTINUO estão sem pacote FINAL nesta cópia."
R7_1_SEM_FINAL_PATENTES = ("BR102026003460-6_MQC", "BR102026005477-1_APRENDIZADO_CONTINUO")   # as pastas que a frase acima nomeia
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; decisão 9 da gerência c1): o docket é descrito como "(prazos, taxas e
# despachos)" nas três redações da R7-2 (a linha do README, o LEIA-ME e o criterio_publico do MANIFESTO). Eram:
#   R7_2_LEIA_ME = "As notas operacionais do operador ficam na Central dele; a exceção é o docket de cada patente (prazos e taxas), que ainda vai dentro dos pacotes FINAL de 13/11/2026."
#   R7_2_CRITERIO_PUBLICO = "dados pessoais e convites de teste mascarados à vista; notas operacionais do operador fora, salvo o docket de cada patente, que ainda vai dentro dos pacotes FINAL de 13/11/2026"
R7_2_LEIA_ME = "As notas operacionais do operador ficam na Central dele; a exceção é o docket de cada patente (prazos, taxas e despachos), que ainda vai dentro dos pacotes FINAL de 13/11/2026."
R7_2_CRITERIO_PUBLICO = "dados pessoais e convites de teste mascarados à vista; notas operacionais do operador fora, salvo o docket de cada patente (prazos, taxas e despachos), que ainda vai dentro dos pacotes FINAL de 13/11/2026"
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I6.7): a data que a R7-1 e a R7-2 afirmam dos pacotes FINAL. Toda
# redação acima que a cita só entra se os pacotes empacotados forem, byte a byte, os do commit dessa data (conferir_data_dos_final); toda
# redação que afirma o docket dentro dos pacotes só entra se cada pacote o trouxer. Trocar a redação por uma que não as afirme desliga a
# conferência correspondente.
DATA_DOS_FINAL = "13/11/2026"
R7_3_NOTA_DO_MARCADOR = "Convites de teste do app da IALD (links do TestFlight) aparecem como `%s`." % MASK_CONVITE
# A R7-2 mínima, registrada como alternativa (não é a implementada): tirar "prazos" das listas e não afirmar nada sobre o docket.
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era "criterio_publico": "dados pessoais mascarados à vista; notas operacionais do
# operador (prazos, protocolo, leituras) fora" e, no LEIA-ME, "Dados pessoais aparecem como «[dado pessoal removido]»; as notas
# operacionais do operador ficam na Central dele." O docket de cada patente vai dentro dos pacotes FINAL desde 22/10.

# ── A TABELA (§2.1 do desenho do conserto do C18, v415): membro do um.acom -> fonte no preparo do núcleo. Nada fora dela entra. ──
TGL_FIXOS = {
    "tgl/TGL_CORE_MEMORY.md": "memory/TGL_CORE_MEMORY.md",
    "tgl/forma_canonica.md": "vault/originals_copy/um_unificado_v33/um_grande_atrator_forma_canonica.md",
    "tgl/um_grande_atrator_manifest.md": "vault/originals_copy/um_unificado_v33/um_grande_atrator_manifest.md",
    "tgl/CUSTODY_MANIFEST.json": "vault/originals_copy/um_unificado_v33/CUSTODY_MANIFEST.json",
    "tgl/fronteira/fronteira_render3d.json": "fronteira_tgl/render3d.json",
}
SELO_FRONTEIRA = "tgl/fronteira/fronteira_selo.json"
SELO_FRONTEIRA_FONTE = re.compile(r"fronteira_tgl/results/fronteira_[^/]*\.json")   # o mais novo pelo nome, entre as entradas do índice
GERADOS_TGL = ("tgl/MANIFESTO.json", "tgl/LEIA-ME.md")
# por patente: <BR> é a pasta da patente no núcleo (o padrão não depende do número de dígitos do pedido)
POR_PATENTE = (
    ("final", re.compile(r"(BR[^/]+)/([^/]+)_FINAL\.py")),                    # patents/<BR>/<slug>_FINAL.py; sha = índice = sha256_publicado
    ("manifesto", re.compile(r"(BR[^/]+)/([^/]+)_FINAL\.manifest\.json")),    # patents/<BR>/<slug>_FINAL.manifest.json; só como par do FINAL
    ("selo", re.compile(r"(BR[^/]+)/selo_rodagem\.json")),                     # o patents/<BR>/results/*.json mais novo pelo nome
    ("evidencia", re.compile(r"(BR[^/]+)/evidence_verified\.json")),           # patents/<BR>/evidence_verified.json
    ("vinculo", re.compile(r"(BR[^/]+)/vinculo_patentario\.json")),            # gerado
)
FINAL_NO_NUCLEO = re.compile(r"patents/BR[^/]+/[^/]+_FINAL\.py")
# o caminho do acompanhamento: patents + separador + qualquer pasta + separador + (andamentos|notes|notas) + separador
ACOMPANHAMENTO = re.compile(r"patents(?:/|\\)+[^/\\]+(?:/|\\)+(?:andamentos|notes|notas)(?:/|\\)")
DOCKET = re.compile(r"patents/[^/]+/docket\.yaml")
TMP = ".%s.tmp_gerar_um_acom"


class Problema(Exception):
    """Um defeito da árvore: entra na lista e, no fim, o gerador PARA com o nome (nada é gravado)."""


def parar(msg):
    raise SystemExit("gerar_um_acom_publico: %s — PARAR" % msg)


def linha_da_tabela(membro):
    """A linha da TABELA que o membro ocupa, ou None (fora da tabela)."""
    if membro in TGL_FIXOS:
        return "tgl_fixo"
    if membro == SELO_FRONTEIRA:
        return "selo_fronteira"
    if membro in GERADOS_TGL:
        return "gerado"
    for nome, rx in POR_PATENTE:
        if rx.fullmatch(membro):
            return nome
    return None


def carregar_indice(nuc):
    p = nuc / "INDICE_PUBLICO.json"
    try:
        b = p.read_bytes()
        d = json.loads(b.decode("utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        parar("o INDICE_PUBLICO.json do preparo do núcleo não abre (%s)" % p)
    idx = {}
    for e in (d.get("arquivos") if isinstance(d, dict) else None) or []:
        c = e.get("caminho") if isinstance(e, dict) else None
        if not isinstance(c, str) or c in idx:
            parar("o INDICE_PUBLICO.json do núcleo tem entrada inválida ou repetida")
        idx[c] = e
    if not idx:
        parar("o INDICE_PUBLICO.json do núcleo está vazio")
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achados CRITICO.2 e I6.4): era
    #   return idx, hashlib.sha256(b).hexdigest(), d.get("origem_commit")
    # O sha256 do índice saiu (o um.acom não o cita: o índice muda depois do passo acom). O origem_commit é obrigatório, com a mesma
    # conferência da mescla (mesclar_incremento.py): ausente ou fora do formato, PARA, e nenhum null vai ao público.
    origem_commit = d.get("origem_commit")
    if not isinstance(origem_commit, str) or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", origem_commit):
        parar("o INDICE_PUBLICO.json do núcleo não traz origem_commit (o sha completo do commit de onde o núcleo saiu)")
    return idx, origem_commit


def carregar_manter(p):
    """manter_versao_publica.nucleo da decisão (a mesma conferência da mescla: a fala do operador por sha256)."""
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
        vb = Path(d["ordem"]["arquivo"])
        ok = vb.is_file() and hashlib.sha256(vb.read_bytes()).hexdigest() == d["ordem"]["sha256"]
    except (OSError, UnicodeDecodeError, ValueError, KeyError, TypeError):
        parar("a decisão %s não abre" % p.name)
    if not ok:
        parar("%s: a fala do operador não confere por sha256" % p.name)
    mv = d.get("manter_versao_publica") or {}
    nucleo = mv.get("nucleo") if isinstance(mv, dict) else None
    if not isinstance(nucleo, dict):
        parar("%s: manter_versao_publica.nucleo ausente ou inválido" % p.name)
    return nucleo


_SEG_RUIM = re.compile(r'[\\:*?"<>|\x00-\x1f]')


def caminho_no_preparo(nuc, caminho):
    partes = caminho.split("/")
    if any(s in ("", ".", "..") or _SEG_RUIM.search(s) for s in partes):
        raise Problema("caminho inseguro no índice do núcleo: %s" % caminho)
    return nuc.joinpath(*partes)


def ler_fonte(nuc, idx, caminho):
    """Os bytes de uma entrada do índice do núcleo, lidos do preparo e conferidos (bytes e sha256). A entrada igual_a lê o original."""
    e = idx.get(caminho)
    if e is None:
        raise Problema("fonte fora do índice do núcleo: %s" % caminho)
    alvo = caminho
    if "igual_a" in e:
        alvo = e["igual_a"]
        o = idx.get(alvo) if isinstance(alvo, str) else None
        if o is None or "igual_a" in o or o.get("sha256") != e.get("sha256") or o.get("bytes") != e.get("bytes"):
            raise Problema("referência igual_a sem original conferível no índice do núcleo: %s" % caminho)
    try:
        b = caminho_no_preparo(nuc, alvo).read_bytes()
    except OSError:
        raise Problema("fonte do índice ausente no preparo do núcleo: %s" % alvo)
    if len(b) != e.get("bytes") or hashlib.sha256(b).hexdigest() != e.get("sha256"):
        raise Problema("bytes do preparo diferentes da entrada do índice do núcleo (bytes/sha256): %s" % alvo)
    return b


def mais_novo_pelo_nome(caminhos, rx):
    xs = sorted((c for c in caminhos if rx.fullmatch(c)), key=lambda c: (c.rsplit("/", 1)[-1], c))
    return xs[-1] if xs else None


def conferir_final(b, nome):
    """O FINAL nunca é executado: COMBINED_SHA256 e _B64 são lidos por AST. O pacote tem de fechar com o COMBINED e não pode embutir o
    acompanhamento. Devolve (COMBINED_SHA256, nº de docket.yaml no 1º nível do pacote: tolerado nesta noite, só contado)."""
    try:
        arvore = ast.parse(b)
    except (SyntaxError, ValueError):
        raise Problema("%s: o FINAL não é Python legível" % nome)
    k = {}
    for n in arvore.body:
        if (isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)
                and n.targets[0].id in ("COMBINED_SHA256", "_B64") and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)):
            k.setdefault(n.targets[0].id, []).append(n.value.value)
    if len(k.get("COMBINED_SHA256", ())) != 1 or len(k.get("_B64", ())) != 1 or not re.fullmatch(r"[0-9a-f]{64}", k["COMBINED_SHA256"][0]):
        raise Problema("%s: o FINAL não traz COMBINED_SHA256 e _B64 legíveis (uma vez cada)" % nome)
    comb = k["COMBINED_SHA256"][0]
    try:
        z = base64.b64decode(k["_B64"][0].encode("ascii"))
        with zipfile.ZipFile(io.BytesIO(z)) as zf:
            membros = zf.namelist()
    except (ValueError, zipfile.BadZipFile):
        raise Problema("%s: o pacote do FINAL não abre" % nome)
    if hashlib.sha256(z).hexdigest() != comb:
        raise Problema("%s: o sha256 do pacote não é o COMBINED_SHA256" % nome)
    n_acomp = sum(1 for m in membros if ACOMPANHAMENTO.search(m))
    if n_acomp:
        raise Problema("%s: o pacote embute %d membro(s) do acompanhamento" % (nome, n_acomp))
    return comb, sum(1 for m in membros if DOCKET.fullmatch(m))


def conferir_par(mb, nome, sha_final, comb):
    """O manifesto só vai junto do FINAL que descreve (final_sha256 e combined_sha256 fecham o par) e não lista o acompanhamento."""
    try:
        m = json.loads(mb.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise Problema("%s: o manifesto não abre" % nome)
    if not isinstance(m, dict) or m.get("final_sha256") != sha_final or m.get("combined_sha256") != comb:
        raise Problema("%s: o manifesto não é o par do FINAL (final_sha256/combined_sha256)" % nome)
    fs = m.get("files") if isinstance(m.get("files"), list) else []
    n_acomp = sum(1 for f in fs if isinstance(f, dict) and ACOMPANHAMENTO.search(str(f.get("path", ""))))
    if n_acomp:
        raise Problema("%s: o manifesto lista %d entrada(s) do acompanhamento" % (nome, n_acomp))


def _git_nucleo(nuc, *args):
    """git só de leitura no preparo do núcleo (sem os locks opcionais). Devolve (rc, stdout em bytes); o stderr não é mostrado."""
    try:
        r = subprocess.run(["git", "--no-optional-locks", "-C", str(nuc)] + list(args), capture_output=True,
                           env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"))
    except OSError:
        return -1, b""
    return r.returncode, r.stdout


def conferir_data_dos_final(nuc, manter, pares):
    """AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I6.7): a R7-1 e a R7-2 afirmam que os pacotes FINAL deste um.acom
    são os de DATA_DOS_FINAL. Cada par empacotado (FINAL e manifesto) traz, na decisão, o commit de onde a restauração o leu (restaurar_de,
    na entrada do FINAL ou na do manifesto, que o restaurar_par_13nov.py --aplicar grava); o commit é um só para todos, a data dele no git
    do núcleo é DATA_DOS_FINAL, e o FINAL e o manifesto empacotados são, byte a byte, os blobs desse commit. Devolve os problemas."""
    if not pares:
        return ["as redações falam dos pacotes FINAL de %s, e o um.acom não empacota nenhum" % DATA_DOS_FINAL]
    erros, commits = [], set()
    for fin, man, _b, _mb in pares:
        rds = {(manter.get(c) or {}).get("restaurar_de") for c in (fin, man)} - {None}
        if not rds:
            erros.append("%s: a decisão não diz de que commit o pacote veio (restaurar_de)" % fin[len("patents/"):])
        elif len(rds) > 1 or not all(isinstance(x, str) and re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", x) for x in rds):
            erros.append("%s: restaurar_de divergente ou fora do formato na decisão" % fin[len("patents/"):])
        else:
            commits |= rds
    if erros:
        return erros
    if len(commits) != 1:
        return ["os pacotes FINAL vêm de %d commits na decisão (restaurar_de); as redações falam de um só, o de %s" % (len(commits), DATA_DOS_FINAL)]
    c13 = commits.pop()
    rc, out = _git_nucleo(nuc, "log", "-1", "--format=%cd", "--date=format:%d/%m/%Y", c13)
    data = out.decode("ascii", "replace").strip()
    if rc != 0 or not data:
        return ["o commit de restaurar_de não está no git do preparo do núcleo; as redações não podem afirmar %s" % DATA_DOS_FINAL]
    if data != DATA_DOS_FINAL:
        return ["o commit de restaurar_de é de %s, e as redações dizem %s" % (data, DATA_DOS_FINAL)]
    for fin, man, b, mb in pares:
        for c, dados in ((fin, b), (man, mb)):
            rc, blob = _git_nucleo(nuc, "cat-file", "blob", "%s:%s" % (c13, c))
            if rc != 0 or hashlib.sha256(blob).digest() != hashlib.sha256(dados).digest():
                erros.append("%s: não é, byte a byte, o do commit de %s" % (c[len("patents/"):], DATA_DOS_FINAL))
    return erros


def montar(nuc, idx, manter, vs):
    """A árvore pela TABELA. Devolve (files, origem, vinculos, mascaras, contagens, problemas); nada é gravado aqui.
    AO LADO (27/11/2026, P0b; achado I6.7): as contagens trazem também final_com_docket (pacotes com o docket no 1º nível) e pares (os
    pares FINAL/manifesto empacotados, com os bytes), que as conferências das redações leem."""
    files, origem, mascaras, problemas, vinculos = {}, {}, {}, [], []
    cont = {"final": 0, "docket_tolerado": 0, "final_com_docket": 0, "manifesto_sem_final": 0, "patentes": 0, "sem_final": [], "pares": []}

    def fonte(membro, caminho):
        try:
            files[membro] = ler_fonte(nuc, idx, caminho)
            origem[membro] = caminho
        except Problema as ex:
            problemas.append(str(ex))

    for membro, caminho in TGL_FIXOS.items():
        fonte(membro, caminho)
    fs = mais_novo_pelo_nome(idx, SELO_FRONTEIRA_FONTE)
    if fs is None:
        problemas.append("fonte fora do índice do núcleo: nenhum fronteira_tgl/results/fronteira_*.json (%s)" % SELO_FRONTEIRA)
    else:
        fonte(SELO_FRONTEIRA, fs)

    por_dir = {}
    for c in idx:
        if c.startswith("patents/BR") and c.count("/") >= 2:
            por_dir.setdefault(c.split("/")[1], []).append(c)
    pats = sorted(por_dir)
    cont["patentes"] = len(pats)
    for base in sorted(set(vs) - set(pats)):
        problemas.append("vínculo de patente fora do índice do núcleo: %s" % base)
    for base in sorted(set(pats) - set(vs)):
        problemas.append("patente do núcleo sem vínculo patentário: %s" % base)
    finais_manter = {c: v for c, v in manter.items() if FINAL_NO_NUCLEO.fullmatch(c)}
    for c in sorted(set(finais_manter) - set(idx)):
        problemas.append("FINAL de manter_versao_publica fora do índice do núcleo: %s" % c[len("patents/"):])

    for base in pats:
        pref = "patents/%s/" % base
        soltos = [c for c in por_dir[base] if "/" not in c[len(pref):]]
        finais = sorted(c for c in soltos if c.endswith("_FINAL.py"))
        manifestos = sorted(c for c in soltos if c.endswith("_FINAL.manifest.json"))
        usado = None
        if len(finais) > 1:
            problemas.append("%s: mais de um *_FINAL.py no índice do núcleo" % base)
        elif finais:
            fin = finais[0]
            nome_f = fin[len("patents/"):]
            man = fin[:-len(".py")] + ".manifest.json"
            nome_m = man[len("patents/"):]
            mp = finais_manter.get(fin)
            try:
                if mp is None:
                    raise Problema("%s: FINAL fora de manter_versao_publica" % nome_f)
                # AO LADO (27/11/2026, P0b; achado I6.4): era `mp.get("bytes", idx[fin].get("bytes"))`, um padrão que pulava a
                # conferência de bytes quando a entrada de manter não os trazia; agora a entrada sem "bytes" não confere.
                if (not isinstance(mp, dict) or mp.get("sha256_publicado") != idx[fin].get("sha256")
                        or mp.get("bytes") != idx[fin].get("bytes")):
                    raise Problema("%s: a entrada do índice não é o sha256_publicado de manter_versao_publica" % nome_f)
                b = ler_fonte(nuc, idx, fin)
                comb, n_docket = conferir_final(b, nome_f)
                usado = man
                if man not in idx:
                    raise Problema("%s: o FINAL não tem o seu manifesto no índice do núcleo" % nome_f)
                mm = manter.get(man)
                if mm is not None and (not isinstance(mm, dict) or mm.get("sha256_publicado") != idx[man].get("sha256")):
                    raise Problema("%s: a entrada do índice não é o sha256_publicado de manter_versao_publica" % nome_m)
                mb = ler_fonte(nuc, idx, man)
                conferir_par(mb, nome_m, hashlib.sha256(b).hexdigest(), comb)
            except Problema as ex:
                problemas.append(str(ex))
            else:
                files[nome_f], origem[nome_f] = b, fin
                files[nome_m], origem[nome_m] = mb, man
                cont["final"] += 1
                cont["docket_tolerado"] += n_docket
                cont["final_com_docket"] += 1 if n_docket else 0
                cont["pares"].append((fin, man, b, mb))
        if not finais:
            cont["sem_final"].append(base)
        cont["manifesto_sem_final"] += sum(1 for m in manifestos if m != usado)
        sel = mais_novo_pelo_nome(por_dir[base], re.compile(re.escape(pref) + r"results/[^/]*\.json"))
        if sel is None:
            problemas.append("fonte fora do índice do núcleo: nenhum %sresults/*.json (%s/selo_rodagem.json)" % (pref, base))
        else:
            fonte("%s/selo_rodagem.json" % base, sel)
        fonte("%s/evidence_verified.json" % base, pref + "evidence_verified.json")
        if base in vs:
            v = {k: vs[base][k] for k in vs[base] if k != "dir"}
            vinculos.append(v)
            t, c = mascarar(json.dumps(v, ensure_ascii=False, indent=1))
            if c:
                mascaras["%s/vinculo_patentario.json" % base] = c
            files["%s/vinculo_patentario.json" % base] = t.encode("utf-8")
    return files, origem, vinculos, mascaras, cont, problemas


def validar_tabela(files, origem):
    """Cada membro ocupa uma linha da TABELA e a sua fonte é a da linha. Devolve a lista de problemas (vazia = a árvore é a tabela)."""
    erros = []
    for m in sorted(files):
        linha = linha_da_tabela(m)
        if linha is None:
            erros.append("membro fora da tabela: %s" % m)
            continue
        if UM._safe_tree_name(m) != m:
            erros.append("nome de membro fora do alfabeto seguro: %s" % m)
        f = origem.get(m)
        if linha in ("gerado", "vinculo"):
            if f is not None:
                erros.append("membro gerado com fonte no núcleo: %s" % m)
            continue
        br = m.split("/", 1)[0]
        ok = f is not None and (
            (linha == "tgl_fixo" and f == TGL_FIXOS[m])
            or (linha == "selo_fronteira" and bool(SELO_FRONTEIRA_FONTE.fullmatch(f)))
            or (linha in ("final", "manifesto", "evidencia") and f == "patents/" + m)
            or (linha == "selo" and bool(re.fullmatch(re.escape("patents/%s/results/" % br) + r"[^/]*\.json", f))))
        if not ok:
            erros.append("membro sem a fonte da sua linha da tabela: %s" % m)
    return erros


def _devolver(final, antes):
    """Devolve um arquivo de saída aos bytes de antes da troca (ou o apaga, se não existia). True se conseguiu; o temporário não fica."""
    t = final.with_name(TMP % ("volta_" + final.name))
    try:
        if antes is None:
            if final.exists():
                final.unlink()
            return True
        t.write_bytes(antes)
        if t.read_bytes() != antes:
            return False
        os.replace(t, final)
        return True
    except OSError:
        return False
    finally:
        try:
            if t.exists():
                t.unlink()
        except OSError:
            pass


def gravar_saidas(out, saidas):
    """Por temporário na própria pasta de saída e os.replace; os temporários nunca ficam (o montar copia a pasta inteira ao site).
    AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I6.3): o temporário entra na lista de limpeza ANTES de ser escrito
    (escrita ou releitura que falha não o deixa na pasta); o um.acom é trocado por ÚLTIMO e, se uma troca falha, as já feitas voltam aos
    bytes de antes: contêiner e cartão (um_acom_info.json) nunca ficam de rodadas diferentes."""
    out.mkdir(parents=True, exist_ok=True)
    for nome in saidas:
        for velho in (out / (TMP % nome), out / (TMP % ("volta_" + nome))):
            if velho.exists():
                velho.unlink()
    ordem = sorted(saidas, key=lambda n: (n == "um.acom", n))   # o um.acom por último
    try:
        antes = {nome: ((out / nome).read_bytes() if (out / nome).is_file() else None) for nome in ordem}
    except OSError:
        parar("não leio as saídas de antes em %s (nada foi trocado)" % out)
    tmps = []
    try:
        for nome in ordem:
            t = out / (TMP % nome)
            tmps.append((t, out / nome))
            t.write_bytes(saidas[nome])
            if t.read_bytes() != saidas[nome]:
                parar("a gravação de %s não confere" % nome)
        feitos = []
        for t, final in tmps:
            try:
                os.replace(t, final)
            except OSError:
                nao_voltou = [f.name for f in feitos if not _devolver(f, antes[f.name])]
                parar("a troca de %s falhou; %s" % (final.name, (
                    "as já trocadas voltaram aos bytes de antes" if not nao_voltou else
                    "NÃO voltaram aos bytes de antes: %s — a pasta de saída tem contêiner e cartão de rodadas diferentes; refazer o passo acom"
                    % ", ".join(nao_voltou))))
            feitos.append(final)
    finally:
        for t, _final in tmps:
            if t.exists():
                t.unlink()
    # AO LADO (27/11/2026, P0b): era
    #   tmps = []
    #   try:
    #       for nome, data in saidas.items():
    #           t = out / (TMP % nome)
    #           t.write_bytes(data)
    #           if t.read_bytes() != data:
    #               parar("a gravação de %s não confere" % nome)
    #           tmps.append((t, out / nome))
    #       for t, final in tmps:
    #           os.replace(t, final)
    #   finally:
    #       for t, _final in tmps:
    #           if t.exists():
    #               t.unlink()


def _texto(obj):
    """JSON como o write_text de antes o gravava (fim de linha da plataforma), para os bytes das saídas não mudarem de forma."""
    return json.dumps(obj, ensure_ascii=False, indent=1).replace("\n", os.linesep).encode("utf-8")


# AO LADO (26/11/2026, claude-site-custodia, C18 v415): era — a árvore lida das pastas PRIVADAS da Central, cada texto remascarado aqui
# (add(path, data, texto, markdown) passava mascarar() e, nos .md, filtrar_markdown()); o FINAL privado ia cru, com o acompanhamento
# dentro do pacote, e o manifesto ia com a lista dele (achado do C18 da v415):
#   add("tgl/TGL_CORE_MEMORY.md", UM._read(C.MEMORY / "TGL_CORE_MEMORY.md"), texto=True, markdown=True)
#   vault = C.CENTRAL / "vault" / "originals_copy" / "um_unificado_v33"
#   add("tgl/forma_canonica.md", UM._read(vault / "um_grande_atrator_forma_canonica.md"), texto=True, markdown=True)
#   add("tgl/um_grande_atrator_manifest.md", UM._read(vault / "um_grande_atrator_manifest.md"), texto=True)
#   add("tgl/CUSTODY_MANIFEST.json", UM._read(vault / "CUSTODY_MANIFEST.json"), texto=True)
#   front = C.CENTRAL / "fronteira_tgl"
#   add("tgl/fronteira/fronteira_render3d.json", UM._read(front / "render3d.json"), texto=True)
#   fseal = UM._latest(front / "results", "fronteira_*.json")
#   add("tgl/fronteira/fronteira_selo.json", UM._read(fseal) if fseal else None, texto=True)
#   for pdir in sorted(C.PATENTS_DIR.iterdir()):
#       if not pdir.is_dir() or not pdir.name.startswith("BR"):
#           continue
#       base = pdir.name
#       final = UM._latest(pdir, "*_FINAL.py")
#       if final:
#           add(f"{base}/{final.name}", UM._read(final))
#           man = pdir / (final.name.rsplit(".py", 1)[0] + ".manifest.json")
#           add(f"{base}/{man.name}", UM._read(man), texto=True)
#       seal = UM._latest(pdir / "results", "*.json")
#       if seal:
#           add(f"{base}/selo_rodagem.json", UM._read(seal), texto=True)
#       add(f"{base}/evidence_verified.json", UM._read(pdir / "evidence_verified.json"), texto=True)
#       v = {k: VS[base][k] for k in VS[base] if k != "dir"}
#       vinculos.append(v)
#       add(f"{base}/vinculo_patentario.json", json.dumps(v, ensure_ascii=False, indent=1).encode("utf-8"), texto=True)
#   ... e, no LEIA-ME, "- %d pastas de patente — o código FINAL, o manifesto de integridade, o selo de rodagem, ..." % len(vinculos)
#   (contava os vínculos, não os FINAL empacotados).
def main():
    ap = argparse.ArgumentParser(description="o um.acom público, lido do preparo do núcleo pela TABELA")
    ap.add_argument("saida", help="pasta de saída: grava só nela (um.acom, um_acom_info.json, vinculo_patentario.json)")
    ap.add_argument("--nucleo", default=str(NUCLEO_PADRAO), help="o preparo do núcleo (padrão: %(default)s)")
    ap.add_argument("--acompanhamento", default=str(DECISAO_PADRAO), help="a decisão com manter_versao_publica (padrão: %(default)s)")
    a = ap.parse_args()
    nuc = Path(a.nucleo)
    idx, origem_commit = carregar_indice(nuc)   # AO LADO (27/11/2026, P0b): era `idx, indice_sha, origem_commit = carregar_indice(nuc)`
    manter = carregar_manter(Path(a.acompanhamento))
    vs = {v["dir"]: v for v in ler_vinculos()}

    files, origem, vinculos, mascaras, cont, problemas = montar(nuc, idx, manter, vs)
    problemas += validar_tabela(files, origem)
    n_esperado = len(TGL_FIXOS) + 1 + 2 * cont["final"] + 3 * cont["patentes"]
    if not problemas and len(files) != n_esperado:
        problemas.append("a árvore tem %d membros e a tabela pede %d" % (len(files), n_esperado))
    if not cont["sem_final"]:
        camada = R7_1_CAMADA_DOS_FINAL
    elif sorted(cont["sem_final"]) == sorted(R7_1_SEM_FINAL_PATENTES):
        camada = R7_1_CAMADA_DOS_FINAL + " " + R7_1_SEM_FINAL
    else:
        problemas.append("as patentes sem pacote FINAL (%s) não são as que a redação ratificada nomeia" % ", ".join(cont["sem_final"]))
    # AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0b; achado I6.7): as redações que afirmam algo dos pacotes FINAL só entram se
    # for verdade, medido aqui; senão, PARA (antes, só a frase do MQC/APRENDIZADO tinha guarda).
    # Sem nenhum par empacotado, a árvore já tem outro problema (que PARA); as duas conferências só falam quando há pares, ou quando não
    # há outro problema (falha fechado, sem repetir o defeito da árvore com outras palavras).
    redacoes = (R7_1_CAMADA_DOS_FINAL, R7_2_LEIA_ME, R7_2_CRITERIO_PUBLICO)
    if any(DATA_DOS_FINAL in t for t in redacoes) and (cont["pares"] or not problemas):
        problemas += conferir_data_dos_final(nuc, manter, cont["pares"])
    if any("docket" in t for t in redacoes) and (cont["final"] or not problemas) and (
            cont["final"] == 0 or cont["final_com_docket"] != cont["final"]):
        problemas.append("as redações dizem que o docket de cada patente vai dentro dos pacotes FINAL, e %d de %d pacote(s) não o trazem" % (
            cont["final"] - cont["final_com_docket"], cont["final"]))
    if problemas:
        for p in problemas:
            print("  PARAR: %s" % p)
        parar("%d problema(s) na árvore do um.acom; nada foi gravado" % len(problemas))

    meta_chain = UM._meta_chain(files)
    manifest = {"artifact": "um.acom (a Central pública)", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "beta_provenance": UM.beta_provenance(), "n_files": len(files), "meta_chain": meta_chain,
                "files": [{"path": p, "sha256": hashlib.sha256(files[p]).hexdigest(), "size": len(files[p])} for p in sorted(files)],
                "criterio_publico": R7_2_CRITERIO_PUBLICO,
                # AO LADO (27/11/2026, P0b; CRITICO.2, saída b): era "origem": {"indice_publico_sha256": indice_sha, "origem_commit": origem_commit}
                "origem": {"origem_commit": origem_commit},
                "n_final": cont["final"], "n_patentes": len(vinculos),
                "note": "Selo do selo: a meta-cadeia é o SHA-256 de todos os 'path:sha256' ordenados. physical_verdict_allowed=false; 1 = 1."}
    files["tgl/MANIFESTO.json"] = json.dumps(manifest, ensure_ascii=False, indent=1).encode("utf-8")
    files["tgl/LEIA-ME.md"] = (
        "# um.acom — a Central pública da TGL, num único arquivo\n\n"
        "A Central inteira colapsada num único `.acom`: comprimida pelo dispositivo ACOM (sem perdas; cada arquivo conferido por SHA-256) e "
        "selada com a criptografia da casa (Túnel de Hilbert + AES-256-GCM). A chave é a universal pública da casa, declarada no site.\n\n"
        "## O que há dentro\n- `tgl/` — o núcleo canônico da TGL, a forma canônica e a fronteira teórica (o selo vivo).\n"
        "- %d pacotes FINAL (o código FINAL de uma patente), cada um com o seu manifesto de integridade.\n"
        "- %d pastas de patente — o selo de rodagem, a cadeia de prova verificada e o vínculo patentário (`vinculo_patentario.json`: o "
        "número do pedido no INPI, o depósito, a prioridade e o PCT — pedido depositado, não patente concedida); nas que têm pacote FINAL, "
        "também o código e o manifesto.\n"
        "- `tgl/MANIFESTO.json` — a meta-cadeia (o selo do selo).\n\n"
        "%s\n\n"
        "Dados pessoais aparecem como «[dado pessoal removido]». %s %s\n\n"
        "## Selo\nmeta-cadeia = `%s`\n\nβ = α·√e (nunca literal). Nenhum veredito físico. **1 = 1.**\n" % (
            cont["final"], len(vinculos), camada, R7_3_NOTA_DO_MARCADOR, R7_2_LEIA_ME, meta_chain)).encode("utf-8")
    erros = validar_tabela(files, origem)
    if erros:
        for p in erros:
            print("  PARAR: %s" % p)
        parar("%d membro(s) gerado(s) fora da tabela; nada foi gravado" % len(erros))

    cont_b = UM.build(files, UM.ONCOLOGIA_KEY, {"origin": "central-publica", "n_patents": len(vinculos), "n_final": cont["final"],
                                                "chave": "universal pública"})
    ab = UM.open_container(cont_b, UM.ONCOLOGIA_KEY)
    if not (ab["ok"] and ab["all_files_verified"] and ab["meta_chain_ok"] and ab["n_files"] == len(files)):
        parar("o um.acom não abriu inteiro")
    for p, b in files.items():
        if hashlib.sha256(ab["_files"].get(p, b"")).hexdigest() != hashlib.sha256(b).hexdigest():
            parar("o membro %s não volta igual do um.acom" % p)
    sh = hashlib.sha256(cont_b).hexdigest()
    info = {"arquivo": "um.acom", "chave_publica": UM.ONCOLOGIA_KEY, "sha256": sh, "bytes": len(cont_b), "n_arquivos": len(files),
            "meta_chain": meta_chain, "gerado_em": time.strftime("%d/%m/%Y %H:%M"), "formato": "TGLACOM1 (tgl.acom v%d)" % UM.FORMAT_VERSION,
            "conferido": "aberto de volta com a chave pública: %d de %d arquivos conferidos por SHA-256; meta-cadeia confere" % (len(files), len(files)),
            "n_final": cont["final"], "n_patentes": len(vinculos), "origem_commit": origem_commit,
            # AO LADO (27/11/2026, P0b; CRITICO.2, saída b): saiu daqui "indice_publico_sha256": indice_sha
            "mascaras_de_dado_pessoal": mascaras,
            "mascaras_nota": "os membros vindos do núcleo chegam mascarados pela esteira e não são remascarados aqui; esta contagem é a dos membros gerados"}
    gravar_saidas(Path(a.saida), {"um.acom": cont_b, "um_acom_info.json": _texto(info), "vinculo_patentario.json": _texto(vinculos)})
    print("um.acom público: %d arquivos na árvore (%d FINAL empacotados com o par; %d patentes; %d manifesto(s) sem FINAL no núcleo ficaram "
          "fora; %d docket.yaml tolerado(s) no 1º nível dos pacotes) | %d bytes | sha256 %s | conferido %d/%d | máscaras em %d membro(s) "
          "gerado(s)" % (
              len(files), cont["final"], len(vinculos), cont["manifesto_sem_final"], cont["docket_tolerado"], len(cont_b), sh[:16],
              len(files), len(files), len(mascaras)))


if __name__ == "__main__":
    main()
