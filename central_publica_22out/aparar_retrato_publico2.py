# -*- coding: utf-8 -*-
"""Segundo recorte do retrato público (22/10/2026): (1) os arquivos «de código» que são operacionais (docket.yaml, notas) saem do mapa;
(2) a peça consolidada sai quando a patente tem o relatório e as reivindicações em separado (a consolidada junta o protocolo e os
pagamentos), e, sem as partes em separado, fica só o texto (o PDF sai se trouxer termo de pagamento); (3) o Atlas e o TGL Core passam pelo
filtro das notas operacionais (filtro_operacional.py), com cada omissão marcada à vista. Idempotente."""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from filtro_operacional import filtrar_markdown, TERMOS  # noqa: E402
from mascara_pii import MASK_CONVITE, tem_convite  # noqa: E402  (AO LADO, 26/11/2026, P0b: o marcador do convite e a regra canônica dele)

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(sys.argv[1])
mp = OUT / "api" / "_mapa.json"
mapa = json.loads(mp.read_text(encoding="utf-8"))
OPER_CODIGO = re.compile(r"(?i)path=(docket\.yaml|notes%2F|notas%2F|andamentos%2F|[^&]*pendenc|[^&]*prazos)")
# AO LADO (19/11/2026, claude-site-custodia; ordem do operador de 18/11: o acompanhamento de 13/11 fica SÓ no privado): a pasta andamentos/
# de cada patente (o acompanhamento interno) sai do retrato como as notas; e o *_FINAL.py cujo pacote (zip em base64) embute andamentos/,
# notes/ ou notas/ também sai (os FINAL da v412 levaram o acompanhamento no pacote; achado da custódia v412). Antes: sem andamentos%2F e sem
# o exame do pacote (backup .bak_20261119_acompanhamento_so_privado).
import base64 as _b64, io as _io, zipfile as _zip  # noqa: E402
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I7.4 e decisão da custódia sobre o nome de membro): era
#   _INTERNO = re.compile(r"(^|/)(andamentos|notes|notas)/")
# sem (?i) e sem ler «\» como «/». Cobre o ACOMP_MEMBRO canônico (andamentos/ em qualquer fundo; patents/<id>/notes|notas/; <pasta>/notes|notas/).
_INTERNO = re.compile(r"(?i)(^|/)(andamentos|notes|notas)/")


def _interno(p):
    """O caminho relativo (de um membro de pacote ou de uma entrada de files[]) cai na pasta do acompanhamento ou das notas?"""
    return bool(_INTERNO.search(str(p).replace("\\", "/")))


def _final_com_interno_texto(t):
    """O texto de um *_FINAL.py: o pacote (zip em base64) traz andamentos/, notes/ ou notas/? Pacote ilegível: sim (publicar menos)."""
    try:
        m = re.search(r'^_B64 = "([A-Za-z0-9+/=]+)"', t, re.M)
        if not m:
            return False
        with _zip.ZipFile(_io.BytesIO(_b64.b64decode(m.group(1)))) as z:
            return any(_interno(n) for n in z.namelist())
    except Exception:  # noqa: BLE001  (pacote ilegível: fica fora, no sentido de publicar menos)
        return True


# AO LADO (26/11/2026, claude-site-custodia, C18 v415): o manifesto e o FINAL que o retrato descreve passam a ser os do NÚCLEO PÚBLICO,
# lidos do preparo do núcleo e conferidos pelo sha256 do INDICE_PUBLICO.json. Era: a chave "manifest" de cada code.json e o export do
# manifesto (code/file?path=<slug>_FINAL.manifest.json) ficavam como o backend os dava, isto é, o manifesto PRIVADO do FINAL, com as
# entradas de andamentos/; e a chave "final" descrevia o FINAL privado. Agora, por patente: a chave "manifest" e o export trazem o
# manifesto do par do núcleo, com os bytes do preparo (o par fecha quando final_sha256 = sha256 do FINAL e combined_sha256 =
# COMBINED_SHA256); sem par, um aviso curto no lugar dele. O export é REGRAVADO no mesmo caminho, porque o servidor nunca apaga: tirá-lo
# deixaria no ar o de 21/11. A chave "final" descreve o FINAL do núcleo (bytes e sha256), ou fica vazia (None) se ele não está na cópia
# pública. Falha fechada (PARAR): índice do núcleo ilegível, sha do preparo diferente do índice, par com caminho do acompanhamento,
# export do manifesto fora do mapa ou do caminho do export, ou leitura regravada que o reexportar_mascarados releria da Central privada.
# Uso: aparar_retrato_publico2.py <pasta_do_retrato> [--nucleo <preparo_do_nucleo>] (o --nucleo é só para teste; na cadeia vale o preparo
# do núcleo). Backup: aparar_retrato_publico2.py.bak_<carimbo>_c18_p0.
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; revisão adversarial do P0): (1) TUDO se calcula e se confere ANTES da primeira escrita
# (os pares de todas as patentes, o code.json e o export do manifesto de cada uma, a lista /api/patents contra o mapa, o caminho do
# acompanhamento no que vai ser gravado); o recorte para sem ter tocado na pasta, ou grava tudo (temporários, depois os.replace) [I7.2, I7.5].
# (2) PARAR também se mascarados_por_url trouxer uma leitura que os recortes regravam: a lista /api/patents, o detalhe /api/patents/<id>,
# /api/health, o code.json, o export do manifesto e o export do FINAL; o reexportar_mascarados as releria INTEIRAS da Central privada e as
# gravaria por cima [I7.1]. (3) Cada export de *_FINAL.py é REGRAVADO no mesmo caminho com os bytes do FINAL do núcleo (os de 13/11, com o
# docket tolerado pela D2 i), ou RETIRADO se o núcleo não tem FINAL dessa patente; nunca fica no mapa um export de FINAL com sha256 diferente
# do do núcleo [I7.4]. (4) O binário de um documento cujo texto traz o marcador do convite aponta para omitido_dado_pessoal.html, como o de
# dado pessoal [I7.7]. (5) As contagens do par e dos exports saem na última linha e vão para a chave recorte2 do RELATORIO_RETRATO_PUBLICO.json [I7.6].
import hashlib as _hl, os as _os, urllib.parse as _up  # noqa: E402

NUCLEO = Path(r"C:\IALD\Central_publica\central-publica")
if sys.argv[2:]:
    if len(sys.argv) != 4 or sys.argv[2] != "--nucleo":
        raise SystemExit("uso: aparar_retrato_publico2.py <pasta_do_retrato> [--nucleo <preparo_do_nucleo>]")
    NUCLEO = Path(sys.argv[3])
# AO LADO (26/11/2026, claude-site-custodia, C18 v415): a redação R7-5 ratificada pela gerência c1. Era:
#   AVISO_SEM_FINAL = "O manifesto desta patente saiu da cópia pública porque o FINAL dela não está nela."
# AO LADO (26/11/2026, P0b; achado I7.8): a R7-5 ratificada (a chave R7-5_aviso_sem_par de REDACOES_RATIFICADAS_R7.json) é o caso da patente SEM
# FINAL na cópia pública, e mora em AVISO_SEM_FINAL, apesar do nome da chave. AVISO_SEM_PAR NÃO é a R7-5: é o caso do FINAL público sem manifesto
# que o descreva, e a gerência c1 o ratificou como RESERVA (resposta 6 às nove decisões de 26/11/2026), porque o plano desta noite não o usa.
# Quem trocar a redação por uma linha, guiado pelo nome da chave, troque a AVISO_SEM_FINAL.
AVISO_SEM_FINAL = "O manifesto de integridade desta patente não está nesta cópia pública: o pacote FINAL que ele descreve também não está."
AVISO_SEM_PAR = "O manifesto desta patente saiu da cópia pública porque nela não há manifesto que descreva o FINAL publicado."
# o caminho do acompanhamento sem depender do número do pedido: patents + separador + qualquer pasta + separador + andamentos, notes ou
# notas + separador; o separador aceita /, \, \\ e o \/ do JSON
# AO LADO (26/11/2026, P0b; decisão da custódia, padrão canônico CAMINHO_ACOMP, o mesmo do conferidor por dentro e do conferidor do delta):
# sem glob na pasta; o separador é uma ou mais barras ou barras invertidas, ou %2F, ou %252F. Era:
#   _ACOMP = re.compile(r'(?i)patents[\\/]+[^\\/\r\n"]+[\\/]+(?:andamentos|notes|notas)[\\/]')
_SEPA = r"(?:[\\/]+|%(?:25)?2[Ff])"
_PASTA_A = r"[^\\/\r\n<>:\"|?*%]{1,200}"
_ACOMP = re.compile(r"(?i)patents" + _SEPA + _PASTA_A + _SEPA + r"(?:andamentos|notes|notas)" + _SEPA)
_ROTA_CODE = re.compile(r"^/api/patents/([^/]+)/code$")
_ROTA_ARQ = re.compile(r"^/api/patents/([^/]+)/code/file\?path=(.+)$")
_EXPORT_DO_ARQUIVO = re.compile(r"api/patents/[^/]+/code/file__q_[0-9a-f]{8}\.txt")   # o caminho de um export de arquivo de código (manifesto ou FINAL)
_q = lambda s: _up.quote(str(s), safe="-_.!~*'()")   # a mesma chave de URL do exportar_cockpit_publico
_IDX, _PAR = {}, {}


def _indice():
    """O INDICE_PUBLICO.json do núcleo (caminho -> entrada). Ilegível ou vazio: PARAR."""
    if not _IDX:
        ip = NUCLEO / "INDICE_PUBLICO.json"
        try:
            _IDX.update((e["caminho"], e) for e in json.loads(ip.read_text(encoding="utf-8"))["arquivos"])
        except (OSError, ValueError, KeyError, TypeError) as x:
            raise SystemExit("recorte 2: o índice do núcleo não se lê (%s: %s) — PARAR" % (ip, type(x).__name__))
        if not _IDX:
            raise SystemExit("recorte 2: o índice do núcleo está vazio (%s) — PARAR" % ip)
    return _IDX


def _bytes_publicos(rel):
    """Os bytes que a cópia pública traz em `rel` (caminho no núcleo), lidos do preparo e conferidos pelo sha256 do índice; uma
    referência igual_a lê o original. None se `rel` não está no índice. Arquivo que não se lê, ou sha diferente: PARAR."""
    e = _indice().get(rel)
    if e is None:
        return None
    try:
        b = (NUCLEO / (e.get("igual_a") or rel)).read_bytes()
    except OSError as x:
        raise SystemExit("recorte 2: %s está no índice do núcleo e não se lê no preparo (%s) — PARAR" % (rel, type(x).__name__))
    if _hl.sha256(b).hexdigest() != e.get("sha256"):
        raise SystemExit("recorte 2: o sha256 de %s no preparo difere do índice do núcleo — PARAR" % rel)
    return b


def _par_do_nucleo(pid):
    """O FINAL público da patente e, se o par fechar (final_sha256 = sha256 do FINAL e combined_sha256 = COMBINED_SHA256), o seu
    manifesto. motivo: "par"; "sem_par" (o FINAL está na cópia pública, um manifesto que o descreva não); "sem_final"."""
    if pid not in _PAR:
        pre, rx = "patents/%s_" % pid, re.compile(r"^patents/%s_[^/]+/[^/]+_FINAL\.py$" % re.escape(pid))
        finais = sorted(c for c in _indice() if c.startswith(pre) and rx.match(c))
        if len(finais) > 1:
            raise SystemExit("recorte 2: %d FINAL no núcleo para %s — PARAR" % (len(finais), pid))
        r = {"final": None, "manifesto": None, "motivo": "sem_final"}
        if finais:
            fb = _bytes_publicos(finais[0])
            cs = re.findall(rb'^COMBINED_SHA256 = "([0-9a-f]{64})"', fb, re.M)
            if len(cs) != 1:
                raise SystemExit("recorte 2: o FINAL do núcleo de %s não traz um COMBINED_SHA256 só — PARAR" % pid)
            r = {"final": {"nome": finais[0].rsplit("/", 1)[1], "bytes": len(fb), "sha256": _hl.sha256(fb).hexdigest(), "conteudo": fb},
                 "manifesto": None, "motivo": "sem_par"}      # AO LADO (P0b): o conteúdo vai junto, para regravar o export do FINAL (I7.4)
            cm = finais[0][:-len(".py")] + ".manifest.json"
            mb = _bytes_publicos(cm)
            if mb is not None:
                try:
                    mt = mb.decode("utf-8")
                    mo = json.loads(mt)
                except ValueError as x:   # o UnicodeDecodeError também é ValueError
                    raise SystemExit("recorte 2: o manifesto do núcleo de %s não se lê (%s) — PARAR" % (pid, type(x).__name__))
                if isinstance(mo, dict) and mo.get("final_sha256") == r["final"]["sha256"] and mo.get("combined_sha256") == cs[0].decode("ascii"):
                    fl = mo.get("files") if isinstance(mo.get("files"), list) else []
                    # AO LADO (26/11/2026, P0b; achado I7.5): era  k = sum(<entradas que casam _INTERNO>) + len(_ACOMP.findall(mt)), que contava a
                    # mesma entrada duas vezes («traz 2 caminho(s)» para 1). Agora: as ocorrências do caminho completo no texto (cru e decodificado,
                    # que desfaz o /) mais as entradas SÓ no formato relativo (andamentos/x), cada caminho uma vez
                    ph = lambda f: str(f.get("path", "") if isinstance(f, dict) else f).replace("\\", "/")
                    k = (max(len(_ACOMP.findall(mt)), len(_ACOMP.findall(json.dumps(mo, ensure_ascii=False))))
                         + sum(1 for f in fl if _interno(ph(f)) and not _ACOMP.search(ph(f))))
                    if k:
                        raise SystemExit("recorte 2: o par do núcleo de %s traz %d caminho(s) do acompanhamento — PARAR" % (pid, k))
                    r.update(manifesto={"nome": cm.rsplit("/", 1)[1], "bytes": mb, "obj": mo}, motivo="par")
        _PAR[pid] = r
    return _PAR[pid]


def _aviso(pid):
    return {"patent_id": pid, "aviso": AVISO_SEM_FINAL if _par_do_nucleo(pid)["final"] is None else AVISO_SEM_PAR}


def _export_do_manifesto(pid, rel):
    """Os bytes do export do manifesto `rel` da patente: os do manifesto do par do núcleo, sem tocar (os bytes publicados); sem par, o
    aviso, no formato do export (o backend lê o arquivo como texto e o exportar_cockpit_publico o grava com write_text, no fim de linha
    da plataforma)."""
    par = _par_do_nucleo(pid)
    if par["motivo"] == "par":
        if rel != par["manifesto"]["nome"]:
            raise SystemExit("recorte 2: o manifesto %s do retrato de %s não é o do par do núcleo — PARAR" % (rel, pid))
        return par["manifesto"]["bytes"]
    return json.dumps(_aviso(pid), ensure_ascii=False, indent=1).replace("\n", _os.linesep).encode("utf-8")


def _manifesto_e_final_do_nucleo(pid, d):
    """No code.json: a chave "manifest" vira o manifesto do par do núcleo (ou o aviso); a "final" descreve o FINAL do núcleo (ou None);
    a entrada do manifesto na lista de arquivos leva o tamanho do que o export serve, e o export tem de estar no mapa."""
    par = _par_do_nucleo(pid)
    fin = d.get("final") if isinstance(d.get("final"), dict) else {}
    lista = [f for f in (d.get("files") or []) if isinstance(f, dict) and str(f.get("path", "")).endswith("_FINAL.manifest.json")]
    if par["final"] is None:
        d["final"] = None
    else:
        f = par["final"]
        d["final"] = {"path": f["nome"], "role": "final", "bytes": f["bytes"],
                      "proof": bool(fin.get("proof")) if fin.get("path") == f["nome"] else False, "sha256": f["sha256"]}
    if par["motivo"] == "par":
        d["manifest"] = par["manifesto"]["obj"]
    elif d.get("manifest") is not None or lista:
        d["manifest"] = _aviso(pid)
    for f in lista:
        if "/api/patents/%s/code/file?path=%s" % (_q(pid), _q(f["path"])) not in mapa:
            raise SystemExit("recorte 2: o export do manifesto de %s não está no mapa, e o do ar ficaria — PARAR" % pid)
        f["bytes"] = len(_export_do_manifesto(pid, str(f["path"])))
    # AO LADO (P0b; achado I7.4): a entrada do FINAL na lista de arquivos descreve o FINAL do núcleo, que é o que o export servido traz
    if par["final"] is not None:
        for f in (d.get("files") or []):
            if isinstance(f, dict) and f.get("path") == par["final"]["nome"]:
                f["bytes"] = par["final"]["bytes"]
    return par["motivo"]


def _e_export_do_manifesto(u):
    m = _ROTA_ARQ.match(u)
    return bool(m) and _up.unquote(m.group(2)).endswith("_FINAL.manifest.json")


def _e_export_do_final(u):
    """AO LADO (26/11/2026, P0b; achado I7.4): o export do próprio *_FINAL.py de uma patente."""
    m = _ROTA_ARQ.match(u)
    return bool(m) and _up.unquote(m.group(2)).endswith("_FINAL.py")


# antes de qualquer escrita no retrato: o índice do núcleo se lê; o que este recorte regrava não pode estar na lista que o
# reexportar_mascarados relê da Central privada; e cada export do manifesto está no caminho do export (nunca uma página comum)
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achados I7.1, I7.2, I7.4 e I7.5): era  _regravadas = [u for u in mapa if _ROTA_CODE.match(u) or
# _e_export_do_manifesto(u)]  e a conferência do relatório olhava só elas; o detalhe /api/patents/<id> (que o recorte 1 e este regravam, para tirar
# as notas, os prazos e a peça consolidada), a lista /api/patents e /api/health ficavam de fora, e o export do FINAL ainda não era regravado.
_indice()
_regravadas = [u for u in mapa if _ROTA_CODE.match(u) or _e_export_do_manifesto(u) or _e_export_do_final(u)]
_REGRAVA_BACKEND = re.compile(r"^/api/(patents(/[^/]+)?|health)$")   # lista, detalhe e health: o recorte 1 e este recorte os regravam
_regravadas_pelos_recortes = _regravadas + [u for u in mapa if _REGRAVA_BACKEND.match(u)]
_rp = OUT / "RELATORIO_RETRATO_PUBLICO.json"
if _rp.is_file():
    try:
        _mpu = json.loads(_rp.read_text(encoding="utf-8")).get("mascarados_por_url") or {}
    except (OSError, ValueError, AttributeError) as x:
        raise SystemExit("recorte 2: o relatório do retrato não se lê (%s) — PARAR" % type(x).__name__)
    if any(u in _mpu for u in _regravadas_pelos_recortes):
        raise SystemExit("recorte 2: %d leitura(s) que os recortes regravam (lista, detalhe, health, code.json, export do manifesto ou do FINAL) "
                         "estão em mascarados_por_url, e o reexportar_mascarados as releria INTEIRAS da Central privada — PARAR"
                         % sum(1 for u in _regravadas_pelos_recortes if u in _mpu))
for _u in _regravadas:
    if (_e_export_do_manifesto(_u) or _e_export_do_final(_u)) and not _EXPORT_DO_ARQUIVO.fullmatch(mapa[_u]):
        raise SystemExit("recorte 2: um export do manifesto ou do FINAL não está no caminho do export (%s) — PARAR" % mapa[_u])


def _ids_das_patentes():
    """Os ids de /api/patents, lidos da lista do retrato (pelo mapa). Sem a lista, malformada, vazia ou com id repetido: PARAR."""
    u = "/api/patents"
    if u not in mapa:
        raise SystemExit("recorte 2: /api/patents não está no mapa do retrato — PARAR")
    try:
        lista = json.loads((OUT / mapa[u]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as x:
        raise SystemExit("recorte 2: a lista de patentes do retrato não se lê (%s) — PARAR" % type(x).__name__)
    ids = [str(p.get("id")) for p in lista if isinstance(p, dict) and p.get("id")] if isinstance(lista, list) else []
    if not ids or len(ids) != len(lista) or len(set(ids)) != len(ids):
        raise SystemExit("recorte 2: a lista de patentes do retrato está vazia, malformada ou com id repetido — PARAR")
    return ids


def _planejar():
    """Tudo o que este recorte vai tirar e gravar, calculado e conferido SEM tocar em nada (achados I7.2, I7.4 e I7.5): o par de TODAS as
    patentes, o code.json e o export do manifesto de cada uma (a lista /api/patents tem de bater com o mapa), o que vai ao ar do FINAL e o
    caminho do acompanhamento no que será gravado. Qualquer problema: PARAR, com a pasta intacta."""
    ids = _ids_das_patentes()
    pares = {pid: _par_do_nucleo(pid) for pid in ids}          # antes de qualquer escrita: um par ruim na 16ª patente para tudo
    code_de, man_de = {}, {}
    for u in mapa:
        m = _ROTA_CODE.match(u)
        if m:
            code_de[_up.unquote(m.group(1))] = u
        elif _e_export_do_manifesto(u):
            man_de.setdefault(_up.unquote(_ROTA_ARQ.match(u).group(1)), []).append(u)
    if set(code_de) != set(ids) or set(man_de) != set(ids) or any(len(v) != 1 for v in man_de.values()):
        faltam = sorted((set(ids) ^ set(code_de)) | (set(ids) ^ set(man_de)) | {p for p, v in man_de.items() if len(v) != 1})
        raise SystemExit("recorte 2: %d patente(s) sem o code.json ou sem exatamente um export do manifesto no mapa do retrato (a lista "
                         "/api/patents e o mapa não batem: %s); o export de 21/11 ficaria no ar — PARAR" % (len(faltam), ", ".join(faltam)))
    tirar_oper = [u for u in mapa if "/code/file?" in u and OPER_CODIGO.search(u)]
    final_regravar, final_tirar = {}, []
    for u in mapa:
        if u in tirar_oper or not _e_export_do_final(u):
            continue
        m = _ROTA_ARQ.match(u)
        pid, path = _up.unquote(m.group(1)), _up.unquote(m.group(2))
        par = pares.get(pid)
        if par is not None and par["final"] is not None and path == par["final"]["nome"]:
            if _final_com_interno_texto(par["final"]["conteudo"].decode("utf-8", "replace")):
                raise SystemExit("recorte 2: o FINAL do núcleo de %s traz o acompanhamento no pacote — PARAR" % pid)
            final_regravar[u] = par["final"]["conteudo"]
        else:
            final_tirar.append(u)                              # sem FINAL no núcleo (ou outro nome): o export sai sempre
    fin_fora = {(u.split("/code/file?")[0], _up.unquote(u.split("path=", 1)[1])) for u in final_tirar}
    novos_code, exports, contagem = {}, {}, {"par": 0, "sem_par": 0, "sem_final": 0}
    for pid in ids:
        u = code_de[pid]
        d = json.loads((OUT / mapa[u]).read_text(encoding="utf-8"))
        d["files"] = [f for f in (d.get("files") or []) if not re.search(r"(?i)^(docket\.yaml|notes/|notas/|andamentos/)|pendenc|prazos", str(f.get("path", "")))
                      and not _interno(f.get("path", "")) and (u[:-len("/code")], str(f.get("path", ""))) not in fin_fora]
        contagem[_manifesto_e_final_do_nucleo(pid, d)] += 1    # AO LADO (26/11/2026, C18 v415): o par do núcleo
        novos_code[u] = json.dumps(d, ensure_ascii=False).encode("utf-8")
        ue = man_de[pid][0]
        exports[ue] = _export_do_manifesto(pid, _up.unquote(_ROTA_ARQ.match(ue).group(2)))
    # nenhum code.json nem export do manifesto pode trazer o caminho do acompanhamento (PARAR, ainda sem ter gravado nada)
    vaza = {}
    for u, b in list(novos_code.items()) + list(exports.items()):
        k = len(_ACOMP.findall(b.decode("utf-8", "replace")))
        if k:
            pid = _up.unquote((_ROTA_CODE.match(u) or _ROTA_ARQ.match(u)).group(1))
            vaza[pid] = vaza.get(pid, 0) + k
    if vaza:
        raise SystemExit("recorte 2: caminho do acompanhamento no code.json ou no export do manifesto (ocorrências por patente): %s — PARAR"
                         % json.dumps(vaza, sort_keys=True))
    # o binário de um documento cujo texto traz o convite: aponta para a nota (o texto mascarado fica)
    conv_docs, conv_novos = 0, []
    for u, rel in mapa.items():
        m = re.match(r"^/api/documents/([^/]+)/text$", u)
        if m and rel and rel.endswith((".txt", ".md", ".json", ".html")) and (OUT / rel).is_file():
            tx = (OUT / rel).read_text(encoding="utf-8", errors="replace")
            if MASK_CONVITE in tx or tem_convite(tx):
                conv_docs += 1
                fu = "/api/documents/%s/file" % m.group(1)
                if fu in mapa and mapa[fu] not in ("omitido_dado_pessoal.html", "fora_do_retrato.html"):
                    conv_novos.append(fu)
    if conv_novos and not (OUT / "omitido_dado_pessoal.html").is_file():
        raise SystemExit("recorte 2: falta omitido_dado_pessoal.html na pasta do retrato, e há %d binário(s) de documento com o convite — PARAR"
                         % len(conv_novos))
    escrever = [(OUT / mapa[u], b) for u, b in list(novos_code.items()) + list(exports.items()) + list(final_regravar.items())]
    return {"tirar": tirar_oper + final_tirar, "escrever": escrever, "contagem": contagem, "n_cod": len(tirar_oper),
            "n_fin_tirados": len(final_tirar), "n_fin_regravados": len(final_regravar), "n_exp": len(exports), "conv_docs": conv_docs,
            "conv_novos": conv_novos, "pares": pares}


def _gravar(escrever, tirar):
    """Grava tudo por temporários (conferidos) e só então tira o que sai e troca os temporários; numa falha antes da troca, nada mudou."""
    prontos = []
    try:
        for dst, b in escrever:
            tmp = dst.with_name(dst.name + ".tmp_recorte2")
            prontos.append((tmp, dst))
            tmp.write_bytes(b)
            if tmp.read_bytes() != b:
                raise SystemExit("recorte 2: a gravação de %s não confere — PARAR" % dst.name)
    except BaseException:
        for tmp, _d in prontos:
            tmp.unlink(missing_ok=True)
        raise
    for u in tirar:
        (OUT / mapa.pop(u)).unlink(missing_ok=True)
    for tmp, dst in prontos:
        _os.replace(tmp, dst)


_plano = _planejar()
_gravar(_plano["escrever"], _plano["tirar"])
_contagem, _n_exp = _plano["contagem"], _plano["n_exp"]
n_cod, n_fin, n_doc = _plano["n_cod"], _plano["n_fin_tirados"], 0
# o que ficou: nenhum export de FINAL com sha256 diferente do do FINAL do núcleo (achado I7.4), relido do disco
for _u in [u for u in mapa if _e_export_do_final(u)]:
    _par = _plano["pares"].get(_up.unquote(_ROTA_ARQ.match(_u).group(1)))
    if _par is None or _par["final"] is None or _hl.sha256((OUT / mapa[_u]).read_bytes()).hexdigest() != _par["final"]["sha256"]:
        raise SystemExit("recorte 2: sobrou um export de FINAL com sha256 diferente do FINAL do núcleo — PARAR")
for url, rel in list(mapa.items()):
    if not re.match(r"^/api/patents/[^/]+$", url):
        continue
    p = OUT / rel
    det = json.loads(p.read_text(encoding="utf-8"))
    papeis = {d.get("doc_role") for d in det.get("documents") or []}
    separado = {"relatorio", "reivindicacoes"} <= papeis
    fica = []
    for d in det.get("documents") or []:
        if d.get("doc_role") == "peca_consolidada":
            tu, fu = "/api/documents/%s/text" % d["id"], "/api/documents/%s/file" % d["id"]
            if separado:
                for u in (tu, fu):
                    r = mapa.pop(u, None)
                    if r and r not in ("omitido_dado_pessoal.html", "fora_do_retrato.html"):
                        (OUT / r).unlink(missing_ok=True)
                n_doc += 1
                continue
            if tu in mapa:
                tp = OUT / mapa[tu]
                txt, n = filtrar_markdown(tp.read_text(encoding="utf-8"))
                tp.write_text(txt, encoding="utf-8")
                if n and fu in mapa:
                    r = mapa.pop(fu)
                    if r not in ("omitido_dado_pessoal.html", "fora_do_retrato.html"):
                        (OUT / r).unlink(missing_ok=True)
                    mapa[fu] = "fora_do_retrato.html"
        fica.append(d)
    det["documents"] = fica
    det["doc_count"] = len(fica)
    p.write_text(json.dumps(det, ensure_ascii=False), encoding="utf-8")
# AO LADO (26/11/2026, P0b; achados I2.1 e I7.7): o binário de cada documento cujo texto traz o convite aponta para omitido_dado_pessoal.html
# (o texto mascarado fica); decidido no planejamento, aplicado aqui
# AO LADO (27/11/2026, claude-site-custodia, C18 v415, P0c; achado do verificador BC, casos K1 e K2): a lista conv_novos nasce no planejamento,
# e o laço das peças consolidadas (acima) mexe no mapa DEPOIS dele. Era:
#     for _fu in _plano["conv_novos"]:
#         (OUT / mapa.pop(_fu)).unlink(missing_ok=True)
#         mapa[_fu] = "omitido_dado_pessoal.html"
# (K1) peça consolidada de patente com o relatório e as reivindicações em separado: o laço acima já tirou o par text/file do mapa e do disco, e
# o mapa.pop(_fu) dava KeyError com a pasta pela metade (PDFs apagados, mapa ainda no disco com a chave antiga); (K2) peça consolidada sem as
# partes em separado, com termo operacional: o laço acima já trocou o /file por fora_do_retrato.html, e o unlink apagava do disco esse
# placeholder, compartilhado por outras leituras do mapa (que ficavam apontando para um arquivo ausente). Agora a entrada é lida do mapa de
# agora: sem entrada, não há binário a apontar; o unlink só vale para o binário de verdade (nunca para os dois placeholders); e a contagem
# da linha de saída é a do que foi de fato apontado.
_n_conv = 0
for _fu in _plano["conv_novos"]:
    _r = mapa.pop(_fu, None)
    if _r is None:
        continue
    if _r not in ("omitido_dado_pessoal.html", "fora_do_retrato.html"):
        (OUT / _r).unlink(missing_ok=True)
    mapa[_fu] = "omitido_dado_pessoal.html"
    _n_conv += 1
omit = {}
for u in ("/api/tgl-atlas", "/api/tgl-core"):
    if u in mapa:
        p = OUT / mapa[u]
        txt, n = filtrar_markdown(p.read_text(encoding="utf-8"))
        p.write_text(txt, encoding="utf-8")
        omit[u] = n
mp.write_text(json.dumps(mapa, ensure_ascii=False), encoding="utf-8")
sobras = {}
for rel in set(mapa.values()):
    p = OUT / rel
    if p.suffix in (".json", ".txt", ".md") and p.is_file():
        k = len(TERMOS.findall(p.read_text(encoding="utf-8", errors="replace")))
        if k:
            sobras[rel] = k
# AO LADO (26/11/2026, claude-site-custodia, C18 v415, P0b; achado I7.6): a linha com as contagens do par e dos exports é a ÚLTIMA da saída (o
# refazer_retrato e a cadeia guardam só a última linha), e as mesmas contagens vão para a chave recorte2 do RELATORIO_RETRATO_PUBLICO.json (só as
# que se repetem idênticas numa segunda rodada: o recorte é idempotente). Era: a linha do par saía no meio, antes da linha das sobras.
_n_final_nucleo = _contagem["par"] + _contagem["sem_par"]


def _n_docs_com_convite_no_texto():
    """AO LADO (27/11/2026, P0c): quantos textos de documento do retrato JÁ RECORTADO trazem o convite (o marcador ou a URL). Era _plano["conv_docs"],
    contado no planejamento, antes de o laço das peças consolidadas tirar o par text/file de uma peça consolidada com o convite no texto (K1): a chave
    do relatório dava 1 na primeira rodada e 0 na segunda, e o recorte não era idempotente. Contado do mapa final, dá o mesmo nas duas."""
    k = 0
    for u, rel in mapa.items():
        if re.match(r"^/api/documents/[^/]+/text$", u) and rel and rel.endswith((".txt", ".md", ".json", ".html")) and (OUT / rel).is_file():
            tx = (OUT / rel).read_text(encoding="utf-8", errors="replace")
            if MASK_CONVITE in tx or tem_convite(tx):
                k += 1
    return k


_resumo = {"code_json": sum(_contagem.values()), "manifesto_do_par": _contagem["par"], "aviso_sem_final": _contagem["sem_final"],
           "aviso_sem_par": _contagem["sem_par"], "exports_do_manifesto_regravados": _n_exp,
           "exports_do_final_regravados_com_os_bytes_do_nucleo": _plano["n_fin_regravados"], "chave_final_do_nucleo": _n_final_nucleo,
           "chave_final_vazia": _contagem["sem_final"], "documentos_com_convite_no_texto": _n_docs_com_convite_no_texto(),
           "arquivos_com_sobra_de_termo_operacional": len(sobras)}
if _rp.is_file():
    try:
        _rel = json.loads(_rp.read_text(encoding="utf-8"))
        _rel["recorte2"] = _resumo
        _tmp = _rp.with_name(_rp.name + ".tmp_recorte2")
        _tmp.write_text(json.dumps(_rel, ensure_ascii=False, indent=1), encoding="utf-8")
        _os.replace(_tmp, _rp)
    except (OSError, ValueError, AttributeError) as x:
        raise SystemExit("recorte 2: o relatório do retrato não se grava (%s) — PARAR" % type(x).__name__)
print("recorte 2: %d arquivos de código operacionais, %d exports de FINAL retirados (%d regravados com os bytes do núcleo) e %d peças consolidadas "
      "retirados | omissões no Atlas/Core: %s | leituras: %d | binários de documento com o convite no texto, apontados para a nota: %d" % (
          n_cod, n_fin, _plano["n_fin_regravados"], n_doc, omit, len(mapa), _n_conv))
print("sobras de termo operacional:", json.dumps(dict(sorted(sobras.items(), key=lambda x: -x[1])[:10]), ensure_ascii=False))
print("recorte 2, o par do núcleo: %d code.json | manifesto do par %d, aviso sem FINAL %d, aviso sem par %d | %d exports do manifesto "
      "regravados no mesmo caminho | %d exports do FINAL regravados com os bytes do núcleo | chave final: %d do núcleo, %d vazia(s)" % (
          sum(_contagem.values()), _contagem["par"], _contagem["sem_final"], _contagem["sem_par"], _n_exp, _plano["n_fin_regravados"],
          _n_final_nucleo, _contagem["sem_final"]))
