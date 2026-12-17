# -*- coding: utf-8 -*-
r"""Revisão independente, SÓ DE LEITURA, do pacote dos dois filmes do Codex da Interface (003_CODEX.md), feita pela custódia
(claude-site-custodia, 15/12/2026). O pacote é lido como dado; nada é escrito fora da pasta do canal; nada sobe; a Interface, a Bancada e o
site não são tocados. Com --rede, mede também o hospedeiro no ar (pedidos GET/HEAD, só leitura). Saída: 003_MEDIDAS_FILMES.json e um resumo."""
import hashlib
import json
import math
import re
import struct
import subprocess
import sys
import time
import types
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REDE = "--rede" in sys.argv
CEN = Path(r"C:\IALD\Central de Patentes")
D = CEN / "work" / "bancada_custodia_14dez"
P = Path(r"C:\IALD\um_interface\filmes\dupla-20261215")
ZIP = P / "TGL-filmes.zip"
SITE = Path(r"C:\IALD\Site\tgl\v3.0")
TB = Path(r"C:\IALD\Artigo\the_boundary")
URL = "https://teoriadagravitacaoluminodinamica.com"
AGENTE = "Mozilla/5.0 (compatible; revisao-local-de-midia)"
R = {"quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "achados": []}


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bl in iter(lambda: f.read(1 << 20), b""):
            h.update(bl)
    return h.hexdigest()


def achado(grau, onde, texto):
    R["achados"].append({"grau": grau, "onde": onde, "texto": texto})


def git(*a, binario=False, timeout=180):
    r = subprocess.run(["git", "-C", str(TB)] + list(a), capture_output=True, timeout=timeout)
    return (r.returncode, r.stdout if binario else r.stdout.decode("utf-8", "replace"))


# ------------------------------------------------------------------ 1. a mensagem, o ZIP e a auditoria do Codex
msg = (D / "003_CODEX.md").read_text(encoding="utf-8")
aud = json.loads((P / "AUDITORIA.json").read_text(encoding="utf-8"))
zsha, zbytes = sha(ZIP), ZIP.stat().st_size
R["zip"] = {"sha256": zsha, "bytes": zbytes, "na_mensagem": zsha in msg and str(zbytes) in msg,
            "na_auditoria": zsha == aud.get("zipSha256") and zbytes == aud.get("zipBytes")}
ent = {}
with zipfile.ZipFile(ZIP) as z:
    R["zip"]["crc_ruim"] = z.testzip()
    for i in z.infolist():
        h = hashlib.sha256()
        with z.open(i) as f:
            for bl in iter(lambda: f.read(1 << 20), b""):
                h.update(bl)
        ent[i.filename] = {"bytes": i.file_size, "comprimido": i.compress_size, "metodo": i.compress_type, "sha256": h.hexdigest(),
                           "dir": i.is_dir(), "bits": i.flag_bits}
    INDEX = z.read("index.html") if "index.html" in ent else b""
    TEXTOS = {n: z.read(n) for n in ent if n.lower().endswith((".html", ".vtt", ".txt", ".json", ".js", ".css", ".md"))}
nomes_ruins = [n for n in ent if n.startswith(("/", "\\")) or ".." in n or "\\" in n or ":" in n or ent[n]["dir"] or "/" in n]
esperado = {("index.html" if k == "Assistir.html" else k): v for k, v in aud["files"].items()}
difer = [n for n in esperado if n not in ent or ent[n]["sha256"] != esperado[n]["sha256"] or ent[n]["bytes"] != esperado[n]["bytes"]]
R["zip"].update({"entradas": len(ent), "nomes_fora_da_raiz_ou_inseguros": nomes_ruins, "a_mais_que_a_auditoria": sorted(set(ent) - set(esperado)),
                 "faltam_da_auditoria": sorted(set(esperado) - set(ent)), "diferem_da_auditoria": difer,
                 "metodos": sorted({e["metodo"] for e in ent.values()}), "extensoes": sorted({n.rsplit(".", 1)[-1].lower() for n in ent})})
soltos = {}
for k, v in aud["files"].items():
    p = P / k
    soltos[k] = p.is_file() and sha(p) == v["sha256"] and p.stat().st_size == v["bytes"]
R["zip"]["arquivos_soltos_iguais_a_auditoria"] = all(soltos.values())
R["zip"]["soltos_diferentes"] = [k for k, ok in soltos.items() if not ok]
R["zip"]["bytes_dos_mp4"] = sum(e["bytes"] for n, e in ent.items() if n.endswith(".mp4"))


# ------------------------------------------------------------------ 2. os MP4: caixas, faixas, início rápido, quadros-chave
def filhos(buf, ini, fim):
    pos = ini
    while pos + 8 <= fim:
        size, typ = struct.unpack_from(">I4s", buf, pos)
        hl = 8
        if size == 1:
            size = struct.unpack_from(">Q", buf, pos + 8)[0]
            hl = 16
        elif size == 0:
            size = fim - pos
        if size < hl or pos + size > fim:
            break
        yield typ.decode("latin1"), pos + hl, pos + size
        pos += size


def achar(buf, ini, fim, caminho):
    for t, a, b in filhos(buf, ini, fim):
        if t == caminho[0]:
            if len(caminho) == 1:
                return a, b
            return achar(buf, a, b, caminho[1:])
    return None


def ler_mp4(p):
    topo, moov = [], None
    tam = p.stat().st_size
    with open(p, "rb") as f:
        pos = 0
        while pos + 8 <= tam:
            f.seek(pos)
            size, typ = struct.unpack(">I4s", f.read(8))
            hl = 8
            if size == 1:
                size = struct.unpack(">Q", f.read(8))[0]
                hl = 16
            elif size == 0:
                size = tam - pos
            if size < hl:
                break
            t = typ.decode("latin1")
            topo.append((t, pos, size))
            if t == "moov":
                f.seek(pos + hl)
                moov = f.read(size - hl)
            pos += size
    out = {"topo": ["%s@%d(%d)" % x for x in topo], "inicio_rapido": None, "faixas": []}
    ordem = [t for t, _, _ in topo]
    if "moov" in ordem and "mdat" in ordem:
        out["inicio_rapido"] = ordem.index("moov") < ordem.index("mdat")
    if moov is None:
        return out
    mv = achar(moov, 0, len(moov), ["mvhd"])
    if mv:
        a = mv[0]
        if moov[a] == 1:
            ts, dur = struct.unpack_from(">IQ", moov, a + 20)
        else:
            ts, dur = struct.unpack_from(">II", moov, a + 12)
        out["duracao_s"] = round(dur / ts, 3) if ts else None
    for t, a, b in filhos(moov, 0, len(moov)):
        if t != "trak":
            continue
        fx = {}
        tk = achar(moov, a, b, ["tkhd"])
        if tk:
            w, h = struct.unpack_from(">II", moov, tk[1] - 8)
            fx["largura"], fx["altura"] = w >> 16, h >> 16
        md = achar(moov, a, b, ["mdia", "mdhd"])
        if md:
            x = md[0]
            if moov[x] == 1:
                ts, dur = struct.unpack_from(">IQ", moov, x + 20)
                lg = struct.unpack_from(">H", moov, x + 32)[0]
            else:
                ts, dur = struct.unpack_from(">II", moov, x + 12)
                lg = struct.unpack_from(">H", moov, x + 20)[0]
            fx["duracao_s"] = round(dur / ts, 3) if ts else None
            fx["lingua"] = "".join(chr(((lg >> s) & 31) + 0x60) for s in (10, 5, 0))
        hd = achar(moov, a, b, ["mdia", "hdlr"])
        if hd:
            fx["tipo"] = moov[hd[0] + 8:hd[0] + 12].decode("latin1")
        sb = achar(moov, a, b, ["mdia", "minf", "stbl"])
        if sb:
            sd = achar(moov, sb[0], sb[1], ["stsd"])
            if sd:
                e = sd[0] + 8
                esz, fmt = struct.unpack_from(">I4s", moov, e)
                fx["codec"] = fmt.decode("latin1")
                if fx.get("tipo") == "vide":
                    fx["largura_amostra"], fx["altura_amostra"] = struct.unpack_from(">HH", moov, e + 32)
                    av = achar(moov, e + 86, e + esz, ["avcC"])
                    if av:
                        fx["avc_perfil"], fx["avc_nivel"] = moov[av[0] + 1], moov[av[0] + 3]
                elif fx.get("tipo") == "soun":
                    fx["canais"] = struct.unpack_from(">H", moov, e + 24)[0]
                    fx["taxa_hz"] = struct.unpack_from(">I", moov, e + 32)[0] >> 16
            sz = achar(moov, sb[0], sb[1], ["stsz"])
            if sz:
                fx["amostras"] = struct.unpack_from(">I", moov, sz[0] + 8)[0]
            ss = achar(moov, sb[0], sb[1], ["stss"])
            fx["quadros_chave"] = struct.unpack_from(">I", moov, ss[0] + 4)[0] if ss else None
        if fx.get("tipo") == "vide" and fx.get("duracao_s") and fx.get("amostras"):
            fx["fps"] = round(fx["amostras"] / fx["duracao_s"], 3)
            if fx.get("quadros_chave"):
                fx["intervalo_medio_entre_quadros_chave_s"] = round(fx["duracao_s"] / fx["quadros_chave"], 2)
        out["faixas"].append(fx)
    return out


R["mp4"] = {}
for n in sorted(x for x in ent if x.endswith(".mp4")):
    m = ler_mp4(P / n)
    m["bytes"] = ent[n]["bytes"]
    if m.get("duracao_s"):
        m["taxa_media_kbps"] = round(ent[n]["bytes"] * 8 / m["duracao_s"] / 1000)
    R["mp4"][n] = m
    if m["inicio_rapido"] is not True:
        achado("MEDIA", n, "o índice (moov) não vem antes dos dados (mdat): o navegador teria de pedir o fim do arquivo antes de tocar")
    sons = [f for f in m["faixas"] if f.get("tipo") == "soun"]
    if len(sons) != 1:
        achado("MEDIA", n, "%d faixas de som (o navegador toca só a primeira)" % len(sons))


# ------------------------------------------------------------------ 3. as legendas VTT
RE_T = re.compile(r"^(?:(\d+):)?(\d{2}):(\d{2})\.(\d{3})\s+-->\s+(?:(\d+):)?(\d{2}):(\d{2})\.(\d{3})")


def seg(h, m, s, ms):
    return int(h or 0) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


R["vtt"] = {}
for n in sorted(x for x in ent if x.endswith(".vtt")):
    b = TEXTOS[n]
    info = {"bytes": len(b), "bom": b.startswith(b"\xef\xbb\xbf"), "crlf": b.count(b"\r\n"), "lf": b.count(b"\n")}
    try:
        t = b.decode("utf-8")
        info["utf8"] = True
    except UnicodeDecodeError:
        t = b.decode("utf-8", "replace")
        info["utf8"] = False
    linhas = t.lstrip("\ufeff").splitlines()
    info["cabecalho"] = linhas[0][:20] if linhas else ""
    cues, ant, ordem_ok, sobre = [], -1.0, True, 0
    for ln in linhas:
        mm = RE_T.match(ln.strip())
        if mm:
            a, c = seg(*mm.group(1, 2, 3, 4)), seg(*mm.group(5, 6, 7, 8))
            if a < ant - 1e-9 or c <= a:
                ordem_ok = False
            if cues and a < cues[-1][1] - 1e-9:
                sobre += 1
            ant = a
            cues.append((a, c))
    info.update({"falas": len(cues), "ordem_ok": ordem_ok, "sobrepostas": sobre, "fim_s": cues[-1][1] if cues else None,
                 "maior_fala_s": round(max((c - a) for a, c in cues), 2) if cues else None})
    filme = n.split(".")[0]
    durs = [R["mp4"][k].get("duracao_s") for k in R["mp4"] if k.startswith(filme + "-")]
    info["duracoes_do_filme_s"] = durs
    info["cabe_no_filme"] = bool(cues) and all(d and cues[-1][1] <= d + 0.5 for d in durs)
    R["vtt"][n] = info
    if info["cabecalho"].strip() != "WEBVTT" or not info["utf8"] or not ordem_ok or not info["cabe_no_filme"]:
        achado("MEDIA", n, "legenda fora do formato ou do tempo do filme: %s" % json.dumps(info, ensure_ascii=False))
R["vtt_total_de_falas"] = sum(v["falas"] for v in R["vtt"].values())


# ------------------------------------------------------------------ 4. a página: o que ela carrega e o que uma CSP teria de permitir
html = INDEX.decode("utf-8", "replace")
H = {"bytes": len(INDEX), "sha256": sha_b(INDEX), "igual_ao_Assistir_html": sha_b(INDEX) == aud["files"]["Assistir.html"]["sha256"]}
H["meta_http_equiv"] = re.findall(r"<meta[^>]+http-equiv[^>]*>", html, re.I)[:10]
H["scripts_com_src"] = re.findall(r"<script[^>]*\ssrc\s*=\s*[\"']([^\"']+)", html, re.I)
inl = re.findall(r"<script(?![^>]*\ssrc\s*=)([^>]*)>(.*?)</script>", html, re.I | re.S)
H["scripts_inline"] = [{"atributos": a.strip()[:60], "bytes": len(c.encode("utf-8"))} for a, c in inl]
H["folhas_de_estilo_externas"] = re.findall(r"<link[^>]+rel\s*=\s*[\"']?stylesheet[^>]*>", html, re.I)
H["blocos_style"] = len(re.findall(r"<style[\s>]", html, re.I))
H["atributos_style"] = len(re.findall(r"\sstyle\s*=\s*[\"']", html, re.I))
H["manipuladores_inline"] = sorted(set(re.findall(r"\s(on[a-z]+)\s*=\s*[\"']", html, re.I)))
js = "\n".join(c for _, c in inl)
PADROES = {"eval(": r"\beval\s*\(", "new Function": r"new\s+Function\s*\(", "setTimeout(texto)": r"set(?:Timeout|Interval)\s*\(\s*[\"'`]",
           "document.write": r"document\.write", "innerHTML": r"\.innerHTML\b", "insertAdjacentHTML": r"insertAdjacentHTML", "Worker": r"\bnew\s+(?:Shared)?Worker\s*\(",
           "serviceWorker": r"serviceWorker", "WebAssembly": r"WebAssembly", "import()": r"\bimport\s*\(", "fetch(": r"\bfetch\s*\(",
           "XMLHttpRequest": r"XMLHttpRequest", "WebSocket": r"WebSocket", "EventSource": r"EventSource", "sendBeacon": r"sendBeacon",
           "localStorage": r"localStorage", "sessionStorage": r"sessionStorage", "indexedDB": r"indexedDB", "document.cookie": r"document\.cookie",
           "createObjectURL": r"createObjectURL", "blob:": r"blob:", "data: (URI)": r"[\"'(]data:[a-z]+/", "<iframe": r"<iframe", "<form": r"<form",
           "<object|<embed": r"<(?:object|embed)\b", "<base": r"<base\b", "crossorigin": r"crossorigin", "requestFullscreen": r"requestFullscreen",
           "pictureInPicture": r"[Pp]ictureInPicture", "navigator.share": r"navigator\.share", "clipboard": r"navigator\.clipboard",
           "window.open": r"window\.open", "target=_blank": r"target\s*=\s*[\"']?_blank", "rel=noopener": r"noopener", "autoplay": r"\bautoplay\b",
           "playsinline": r"playsinline", "preload": r"preload\s*=\s*[\"']?(\w+)", "canvas": r"<canvas|getContext\s*\(", "AudioContext": r"AudioContext",
           "MediaSource": r"MediaSource", "textTracks/addTextTrack": r"textTracks|addTextTrack|<track", "history.pushState": r"pushState|replaceState",
           "location.hash": r"location\.hash|hashchange"}
H["usos"] = {k: len(re.findall(rx, html)) for k, rx in PADROES.items() if re.search(rx, html)}
H["preload_valores"] = sorted(set(re.findall(r"preload\s*=\s*[\"']?(\w+)", html)))
H["fetch_alvos"] = sorted(set(re.findall(r"\bfetch\s*\(\s*([^)]{1,80})", html)))[:20]
H["storage_chaves"] = sorted(set(re.findall(r"(?:local|session)Storage\.(?:get|set|remove)Item\s*\(\s*([^,)]{1,60})", html)))[:20]
ext = re.findall(r"https?://[^\s\"'<>)\\`]+", html)
H["urls_externas_distintas"] = len(set(ext))
H["hosts_externos"] = {}
for u in set(ext):
    h = re.sub(r"^https?://([^/]+).*$", r"\1", u)
    H["hosts_externos"][h] = H["hosts_externos"].get(h, 0) + 1
carga = set(re.findall(r"(?:src|poster)\s*=\s*[\"'](https?://[^\"']+)", html, re.I)) | set(re.findall(r"url\(\s*[\"']?(https?://[^\"')]+)", html, re.I)) \
    | set(re.findall(r"@import\s+[\"'](https?://[^\"']+)", html, re.I)) | set(re.findall(r"<link[^>]+href\s*=\s*[\"'](https?://[^\"']+)", html, re.I))
H["recursos_carregados_de_fora"] = sorted(carga)
H["tags_video"] = [x[:300] for x in re.findall(r"<video[^>]*>", html, re.I)]
H["tags_source"] = [x[:200] for x in re.findall(r"<source[^>]*>", html, re.I)]
H["tags_track"] = [x[:220] for x in re.findall(r"<track[^>]*>", html, re.I)]
H["tags_a_externas"] = len(re.findall(r"<a[^>]+href\s*=\s*[\"']https?://", html, re.I))
locais = set(re.findall(r"[\"'`(=]\s*((?:\./)?[A-Za-z0-9_][A-Za-z0-9_.\-/]*\.(?:mp4|webm|vtt|jpg|jpeg|png|webp|txt|json|js|mjs|css|wasm|bin|npy|svg|ico|woff2?|pdf|zip))\b", html))
locais = {x[2:] if x.startswith("./") else x for x in locais if "://" not in x}
H["arquivos_locais_citados"] = sorted(locais)
H["citados_que_nao_estao_no_zip"] = sorted(x for x in locais if x not in ent)
H["no_zip_e_nao_citados_literalmente"] = sorted(x for x in ent if x != "index.html" and x not in locais)
H["montagem_de_nomes_por_codigo"] = sorted(set(re.findall(r"[\"'`][^\"'`\n]{0,30}\.(?:mp4|vtt|jpg|txt)[\"'`]", html)))[:30]
H["lang"] = re.findall(r"<html[^>]*\slang\s*=\s*[\"']([^\"']+)", html, re.I)
H["title"] = re.findall(r"<title>(.*?)</title>", html, re.I | re.S)[:1]
H["meta_robots_canonical_og"] = [x[:200] for x in re.findall(r"<(?:meta[^>]+(?:name|property)\s*=\s*[\"'](?:robots|og:[a-z:]+|twitter:[a-z:]+|description)[\"'][^>]*|link[^>]+rel\s*=\s*[\"']canonical[\"'][^>]*)>", html, re.I)][:20]
H["json_ld"] = len(re.findall(r"application/ld\+json", html, re.I))
R["pagina"] = H
if H["citados_que_nao_estao_no_zip"]:
    achado("MEDIA", "index.html", "cita arquivos locais que não estão no pacote: %s" % ", ".join(H["citados_que_nao_estao_no_zip"][:8]))
if H["recursos_carregados_de_fora"]:
    achado("MEDIA", "index.html", "carrega recursos de outro servidor: %s" % ", ".join(H["recursos_carregados_de_fora"][:6]))


# ------------------------------------------------------------------ 5. o texto: a guarda privada da custódia e a régua
G = {}
try:
    sys.path.insert(0, str(CEN / "tools"))
    from custodia_g1 import caminhos as _cam, espelho as _esp, espelho_pares as _EP
    _ctx = types.SimpleNamespace(c=_cam.Caminhos({}), versao="v417")
    priv, isentos = _EP.carregar_marcadores_privados(), _esp._termos_isentos(_ctx)
    cont = {}
    for k in aud["files"]:
        if k.lower().endswith((".html", ".vtt", ".txt")):
            cont[k] = _EP.guarda_conta(P / k, priv, isentos)
    G["guarda_privada"] = {"rodou": True, "marcadores": len(priv), "isentos": len(isentos), "arquivos": len(cont),
                           "com_ocorrencia": {k: v for k, v in cont.items() if v is None or v}}
    if G["guarda_privada"]["com_ocorrencia"]:
        achado("ALTA", "texto", "a guarda privada da custódia conta ocorrências: %s" % json.dumps(G["guarda_privada"]["com_ocorrencia"], ensure_ascii=False))
except Exception as e:      # falha visível: a guarda não rodou
    G["guarda_privada"] = {"rodou": False, "erro": "%s: %s" % (e.__class__.__name__, str(e)[:200])}
    achado("MEDIA", "texto", "a guarda privada da custódia NÃO rodou sobre o pacote: %s" % G["guarda_privada"]["erro"])
REGUA = {"confirmada (creditação)": r"confirmad[ao]s?\b|\bconfirmed\b|confirmée?s?\b|confirmation\b|证实|確認|确认|CONFIRMED",
         "pós-dição": r"p[oó]s-?di[cç][aã]o|post-?dict|rétrodiction|retrodi[cç]", "signo antigo (α², α₂, ALPHA2)": r"α\s*[²₂]|alpha_?2\b|ALPHA2",
         "provada / proved": r"\bprovad[ao]s?\b|\bproved\b|\bproven\b|prouvée?s?\b|证明|demonstrad[ao]s?\b",
         "caminho local ou usuário": r"[A-Za-z]:\\\\?[A-Za-z]|/Users/|\\Users\\|rotol|localhost|127\.0\.0\.1|file://",
         "correio eletrônico": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", "confidenciais nomeados": r"iald_stack|psion_state|\.env\b|api[_-]?key|senha|password|token",
         "Clay / Milênio / P = NP": r"\bClay\b|Mil[êe]nio|Millennium|P\s*=\s*NP|P\s*=\s*nP", "sigma na natureza": r"\d[.,]?\d*\s*σ|sigma",
         "gravidade quântica": r"gravidade qu[âa]ntica|quantum gravity|gravité quantique|量子引力", "β com dígitos": r"0[.,]0120\d+|0[.,]01203"}
G["regua"] = {}
for nome, rx in REGUA.items():
    achou = {}
    for k, b in TEXTOS.items():
        t = b.decode("utf-8", "replace")
        ms = list(re.finditer(rx, t, re.I if nome not in ("signo antigo (α², α₂, ALPHA2)",) else 0))
        if ms:
            achou[k] = {"n": len(ms), "trechos": [re.sub(r"\s+", " ", t[max(0, m.start() - 70):m.end() + 70]) for m in ms[:4]]}
    if achou:
        G["regua"][nome] = achou
R["texto"] = G


# ------------------------------------------------------------------ 6. a procedência: os pinos contra o espelho
PR = {}
try:
    sci = json.loads((P / "codigo" / "science.json").read_text(encoding="utf-8"))
    cap = json.loads((P / "codigo" / "chapters.json").read_text(encoding="utf-8"))
    rep = {n: json.loads((P / "codigo" / n).read_text(encoding="utf-8")) for n in ("replay.json", "r1_replay.json")}
    com = sci.get("commit", "")
    PR["commit"] = com
    PR["commit_existe"] = git("cat-file", "-t", com)[1].strip() == "commit"
    PR["cabeca_do_espelho"] = git("rev-parse", "HEAD")[1].strip()
    PR["commit_e_ancestral_da_cabeca"] = git("merge-base", "--is-ancestor", com, "HEAD")[0] == 0
    PR["commits_depois_dele"] = [x for x in git("log", "--format=%h %s", "%s..HEAD" % com)[1].splitlines()][:12]
    arvore = git("ls-tree", "-r", "--name-only", "-z", com)[1].split("\0")
    PR["doi"] = sci.get("doi")
    blobs = {}

    def blob(caminho, rev=None):
        k = (rev or com, caminho)
        if k not in blobs:
            rc, b = git("show", "%s:%s" % (rev or com, caminho), binario=True)
            blobs[k] = b if rc == 0 else None
        return blobs[k]

    PR["artefatos"] = []
    for a in sci.get("art", []):
        u = a.get("url", "")
        mm = re.match(r"https://raw\.githubusercontent\.com/rotolimiguel-iald/the_boundary/([0-9a-f]{40})/(.+)$", u)
        item = {"nome": a.get("name"), "url_no_commit": bool(mm and mm.group(1) == com)}
        if mm:
            from urllib.parse import unquote
            cam = unquote(mm.group(2))
            b = blob(cam, mm.group(1))
            item["caminho"] = cam
            item["hash_confere"] = b is not None and sha_b(b) == a.get("hash")
            if b is not None and blob(cam, "HEAD") is not None:
                item["igual_na_cabeca"] = sha_b(blob(cam, "HEAD")) == a.get("hash")
        PR["artefatos"].append(item)
    alvo = {v: k for k, v in (sci.get("origin") or {}).items() if isinstance(v, str) and len(v) == 64}
    PR["origem"] = {}
    cand = [x for x in arvore if re.search(r"(MANIFESTO_DE_CONFERENCIA_v417\.json|um_absoluto_selo\.json|um_absoluto\.json|(^|/)um\.py)$", x)]
    for cam in cand:
        b = blob(cam)
        if b is None:
            continue
        h = sha_b(b)
        if h in alvo:
            bh = blob(cam, "HEAD")
            PR["origem"][alvo[h]] = {"caminho": cam, "confere_no_commit": True, "igual_na_cabeca": bh is not None and sha_b(bh) == h,
                                     "cita_o_doi": (sci.get("doi", "") or "x").encode() in b or b"25188940" in b,
                                     "cabeca_cita_o_doi": bh is not None and b"25188940" in bh}
    PR["origem_sem_arquivo_achado"] = sorted(set(alvo.values()) - set(PR["origem"]))
    # o um.py do commit: as linhas citadas pelos capítulos e os fragmentos numéricos
    um = None
    for cam in cand:
        if cam.endswith("um.py") and blob(cam) is not None and sha_b(blob(cam)) == (sci.get("origin") or {}).get("engine"):
            um = blob(cam)
            PR["um_py"] = cam
    linhas_b = um.split(b"\n") if um else []
    linhas = [x.decode("utf-8", "replace").rstrip("\r") for x in linhas_b]
    PR["um_py_linhas"] = len(linhas)
    PR["um_py_crlf"] = um.count(b"\r\n") if um else None

    def norm(s):
        return re.sub(r"\s+", "", s)

    caps = []
    fontes = {}
    for filme in ("A", "B"):
        for i, c in enumerate(cap.get(filme, [])):
            f = str(c.get("source", ""))
            chave = re.sub(r"L\d+(?:[–-]\d+)?", "L…", f)
            fontes[chave] = fontes.get(chave, 0) + 1
            item = {"filme": filme, "n": i, "t": c.get("t"), "estatuto": c.get("status"), "fonte": f, "eq": str(c.get("eq", ""))[:110]}
            mm = re.search(r"um\.py\s*·\s*L(\d+)(?:[–-](\d+))?", f)
            if mm and linhas:
                a, b2 = int(mm.group(1)), int(mm.group(2) or mm.group(1))
                trecho = norm("".join(linhas[a - 1:b2]))
                item["linhas_existem"] = 1 <= a <= b2 <= len(linhas)
                item["eq_esta_nas_linhas"] = bool(norm(str(c.get("eq", "")))) and norm(str(c.get("eq", ""))) in trecho
                if not item["eq_esta_nas_linhas"]:
                    item["linha_do_um_py"] = re.sub(r"\s+", " ", " ".join(linhas[a - 1:min(b2, a + 2)]))[:160]
            else:
                ml = re.search(r"([A-Za-z0-9_/.\-]+\.lean)\s*·\s*L(\d+)(?:[–-](\d+))?", f)
                if ml:
                    cams = [x for x in arvore if x.endswith(ml.group(1))]
                    item["lean_no_commit"] = cams[:2]
                    if cams and blob(cams[0]) is not None:
                        ll = blob(cams[0]).decode("utf-8", "replace").splitlines()
                        a, b2 = int(ml.group(2)), int(ml.group(3) or ml.group(2))
                        item["linhas_existem"] = 1 <= a <= b2 <= len(ll)
                        item["eq_esta_nas_linhas"] = bool(norm(str(c.get("eq", "")))) and norm(str(c.get("eq", ""))) in norm("".join(ll[a - 1:b2]))
                        if not item["eq_esta_nas_linhas"]:
                            item["linha_do_lean"] = re.sub(r"\s+", " ", " ".join(ll[a - 1:min(b2, a + 2)]))[:160]
            caps.append(item)
    PR["capitulos"] = caps
    PR["fontes_por_forma"] = fontes
    PR["estatutos"] = {}
    for c in caps:
        PR["estatutos"][str(c["estatuto"])] = PR["estatutos"].get(str(c["estatuto"]), 0) + 1
    com_linha = [c for c in caps if "eq_esta_nas_linhas" in c]
    PR["capitulos_com_linha"] = len(com_linha)
    PR["capitulos_com_linha_que_conferem"] = sum(1 for c in com_linha if c["eq_esta_nas_linhas"])
    # fragmentos numéricos: sha256 das linhas [a, b] do um.py, em três convenções
    frag = {}
    for nome, d in rep.items():
        tot, okk, como = 0, 0, {}
        for fr in d.get("numeric_fragments", []):
            ln, alvo_h = fr.get("lines"), fr.get("sha256")
            if not (isinstance(ln, list) and len(ln) == 2 and linhas_b):
                continue
            tot += 1
            a, b2 = ln
            pedaco = linhas_b[a - 1:b2]
            tent = {"bytes com \\n": b"\n".join(pedaco), "bytes com \\n final": b"\n".join(pedaco) + b"\n",
                    "sem \\r, com \\n": b"\n".join(x.rstrip(b"\r") for x in pedaco), "sem \\r, com \\n final": b"\n".join(x.rstrip(b"\r") for x in pedaco) + b"\n",
                    "texto sem espaços nas pontas": "\n".join(x.decode("utf-8", "replace").strip() for x in pedaco).encode("utf-8")}
            hit = [k for k, v in tent.items() if sha_b(v) == alvo_h]
            if hit:
                okk += 1
                como[hit[0]] = como.get(hit[0], 0) + 1
        frag[nome] = {"fragmentos": tot, "conferem": okk, "convencao": como, "pinos_iguais_aos_da_ciencia": d.get("pins") == sci.get("origin")}
    PR["fragmentos"] = frag
    # os números: o ângulo de Miguel e a conta de Coma
    N = {}
    ma = re.search(r"^ALPHA_FINE_CODATA_2018\s*=\s*([0-9.eE+-]+)", um.decode("utf-8", "replace"), re.M) if um else None
    if ma:
        alfa = float(ma.group(1))
        beta = alfa * math.sqrt(math.e)          # em runtime, como a casa manda
        N["angulo_recalculado_graus"] = math.degrees(math.asin(math.sqrt(beta)))
        N["angulo_da_auditoria"] = aud.get("angle")
        N["angulo_confere_em_1e-9"] = abs(N["angulo_recalculado_graus"] - aud.get("angle", 0)) < 1e-9
    for nome in ("r1_coma.json", "reference.json", "local.json"):
        p = P / "codigo" / nome
        if p.is_file():
            N[nome] = json.loads(p.read_text(encoding="utf-8"))
    N["sigma_da_auditoria"] = aud.get("sigma")
    PR["numeros"] = N
except Exception as e:
    PR["erro"] = "%s: %s" % (e.__class__.__name__, str(e)[:300])
    achado("MEDIA", "procedencia", "a conferência dos pinos parou: %s" % PR["erro"])
R["procedencia"] = PR


# ------------------------------------------------------------------ 7. os endereços antigos: quem cita os vídeos de hoje
E = {"citantes": {}, "citados": {}}
RE_V = re.compile(r"(?:video/[A-Za-z0-9_./\-]+|tgl_demo_dipole[A-Za-z0-9_.\-]*)")
for p in SITE.rglob("*"):
    if not p.is_file() or ".bak" in p.name or p.suffix.lower() not in (".html", ".js", ".mjs", ".json", ".md", ".txt", ".xml", ".css"):
        continue
    if p.stat().st_size > 6_000_000:
        continue
    rel = p.relative_to(SITE).as_posix()
    try:
        t = p.read_bytes().decode("utf-8", "replace")
    except OSError:
        continue
    refs = set(x.rstrip(".") for x in RE_V.findall(t))
    if refs:
        E["citantes"][rel] = len(refs)
        if not rel.startswith("video/"):
            for x in refs:
                E["citados"].setdefault(x, []).append(rel)
fora = {k: v for k, v in E["citantes"].items() if not k.startswith("video/")}
E["citantes_fora_de_video"] = dict(sorted(fora.items(), key=lambda kv: -kv[1])[:25])
E["citantes_dentro_de_video"] = sum(1 for k in E["citantes"] if k.startswith("video/"))
grupos = {}
for x in E["citados"]:
    g = "/".join(x.split("/")[:2]) if x.startswith("video/") else x
    grupos[g] = grupos.get(g, 0) + 1
E["grupos_citados_de_fora_de_video"] = grupos
E["citados_de_fora_que_nao_existem_no_disco"] = sorted(x for x in E["citados"] if not (SITE / x).exists())[:20]
E["pastas_de_video"] = {}
for sub in sorted(x for x in (SITE / "video").iterdir() if x.is_dir()):
    arqs = [y for y in sub.rglob("*") if y.is_file() and ".bak" not in y.name]
    E["pastas_de_video"][sub.name] = {"arquivos": len(arqs), "bytes": sum(y.stat().st_size for y in arqs)}
ix = (SITE / "index.html").read_bytes().decode("utf-8", "replace")
E["index_og_e_estruturado"] = [re.sub(r"\s+", " ", x)[:230] for x in re.findall(r"<meta[^>]+(?:og:(?:video|image)[a-z:]*|twitter:(?:image|player)[a-z:]*)[^>]*>", ix, re.I)][:12]
E["index_VideoObject"] = len(re.findall(r"VideoObject", ix))
E["index_contentUrl"] = sorted(set(re.findall(r"\"(?:contentUrl|embedUrl|thumbnailUrl)\"\s*:\s*\"([^\"]+)\"", ix)))[:12]
del E["citantes"], E["citados"]
try:
    rc, out = git("grep", "-c", "-I", "-E", "teoriadagravitacaoluminodinamica\\.com/(video/|tgl_demo_dipole)", "HEAD", "--", "*.md", "*.txt", "*.json", "*.html", timeout=240)
    E["espelho_arquivos_que_citam_videos_do_site"] = [x.replace("HEAD:", "") for x in out.splitlines()][:20]
except Exception as e:
    E["espelho_erro"] = str(e)[:120]
R["enderecos_antigos"] = E


# ------------------------------------------------------------------ 8. o hospedeiro no ar (só leitura), com --rede
def pedir(caminho, faixa=None, metodo="GET", ler=0):
    req = urllib.request.Request(URL + caminho, method=metodo, headers={"User-Agent": AGENTE})
    if faixa:
        req.add_header("Range", faixa)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            corpo = r.read(ler) if ler else b""
            return {"http": r.status, "cabecalhos": {k.lower(): v for k, v in r.getheaders()}, "lidos": len(corpo)}
    except urllib.error.HTTPError as e:
        return {"http": e.code, "cabecalhos": {k.lower(): v for k, v in e.headers.items()}, "lidos": 0}
    except (urllib.error.URLError, OSError) as e:
        return {"http": None, "erro": e.__class__.__name__}


if REDE:
    A = {}
    QUERO = ("content-type", "content-length", "content-range", "accept-ranges", "cache-control", "expires", "etag", "last-modified",
             "content-security-policy", "content-security-policy-report-only", "x-content-type-options", "x-frame-options", "strict-transport-security",
             "cross-origin-resource-policy", "cross-origin-opener-policy", "cross-origin-embedder-policy", "access-control-allow-origin", "server",
             "content-encoding", "vary", "x-cache", "age")
    mp4 = "/video/v7/render/filme2_1080p_pt-BR.mp4"
    tent = []
    for i in range(10):
        r = pedir(mp4, "bytes=%d-%d" % (1000000 + i * 7919, 1000099 + i * 7919), ler=100)
        tent.append((r.get("http"), (r.get("cabecalhos") or {}).get("content-range"), (r.get("cabecalhos") or {}).get("content-length")))
        time.sleep(0.4)
    A["faixa_no_meio_x10"] = tent
    for rot, fx in (("faixa_do_inicio", "bytes=0-1"), ("faixa_do_fim", "bytes=-100"), ("faixa_aberta_do_meio", "bytes=129000000-")):
        r = pedir(mp4, fx, ler=100)
        A[rot] = (r.get("http"), (r.get("cabecalhos") or {}).get("content-range"), (r.get("cabecalhos") or {}).get("content-length"))
    for rot, cam, met in (("raiz", "/", "HEAD"), ("mp4", mp4, "HEAD"), ("webm", "/video/v7/render/filme1_1080p.webm", "HEAD"),
                          ("vtt", "/video/v7/subs/filme1/pt-BR.vtt", "HEAD"), ("jpg_poster", "/video/v7/render/filme1_poster.jpg", "HEAD"),
                          ("png_ou_ico_da_raiz", "/favicon.ico", "HEAD"), ("txt", "/video/v7/transcricao/filme1.pt-BR.txt", "HEAD"),
                          ("json", "/video/v7/PROVENANCE_PUBLIC.json", "HEAD"), ("pagina_dos_filmes_v7", "/video/v7/web/filmes.html", "HEAD"),
                          ("dipolo", "/tgl_demo_dipole.mp4", "HEAD"), ("um", "/um/", "HEAD"), ("inexistente_vtt", "/nao-existe-%d.vtt" % int(time.time()), "HEAD"),
                          ("zip", "/nao-existe-%d.zip" % int(time.time()), "HEAD")):
        r = pedir(cam, metodo=met)
        A[rot] = {"http": r.get("http"), **{k: v for k, v in (r.get("cabecalhos") or {}).items() if k in QUERO}}
        if r.get("cabecalhos") and "cache-control" in r["cabecalhos"]:
            pass
    R["ar"] = A


# ------------------------------------------------------------------ saída
saida = D / "003_MEDIDAS_FILMES.json"
tmp = saida.with_name(saida.name + ".tmp")
tmp.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
if tmp.stat().st_size < 2000:
    sys.exit("saída pequena demais: nada gravado")
import os
os.replace(tmp, saida)
print("gravado", saida.name, saida.stat().st_size, "B | sha16", sha(saida)[:16])
print("ZIP:", json.dumps(R["zip"], ensure_ascii=False))
print("ACHADOS:", json.dumps(R["achados"], ensure_ascii=False, indent=1))
