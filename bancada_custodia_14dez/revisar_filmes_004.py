# -*- coding: utf-8 -*-
r"""Revisão independente, SÓ DE LEITURA, da entrega final dos dois filmes do Codex da Interface (004_CODEX.md), feita pela custódia
(claude-site-custodia, 15/12/2026). A entrega é lida como dado; nada é escrito fora da pasta do canal; nada sobe; a Interface, a Bancada e
o site não são tocados. Sucede o revisar_filmes_003.py (a árvore agora é aninhada: publico\m\<edição>\). Saída: 004_MEDIDAS_FILMES.json."""
import base64
import hashlib
import json
import math
import os
import re
import struct
import subprocess
import sys
import textwrap
import time
import types
import zipfile
from pathlib import Path
from urllib.parse import unquote

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
D = CEN / "work" / "bancada_custodia_14dez"
P = Path(r"C:\IALD\um_interface\filmes\handoff-20261215")
PUB = P / "publico"
ZIP = P / "TGL-filmes-final.zip"
SITE = Path(r"C:\IALD\Site\tgl\v3.0")
TB = Path(r"C:\IALD\Artigo\the_boundary")
UMDIR = "Um (absoluto) \u2014 Grande Atrator"
R = {"quando": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "achados": []}
TEXTO = (".html", ".vtt", ".txt", ".json", ".md")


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


def git(*a, binario=False, timeout=300):
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(TB)] + list(a), capture_output=True, timeout=timeout)
    return (r.returncode, r.stdout if binario else r.stdout.decode("utf-8", "replace"))


# ------------------------------------------------------------------ 1. a mensagem, o quadro, o ZIP, a auditoria, o manifesto e a árvore solta
msg_p = D / "004_CODEX.md"
msg = msg_p.read_text(encoding="utf-8")
aud = json.loads((P / "AUDITORIA.json").read_bytes())
pubm = json.loads((PUB / "PUBLIC_DELIVERY.json").read_bytes())
entrega = json.loads((P / "ENTREGA.json").read_bytes())
ev = None
for ln in Path(r"C:\IALD\PROGRAMA_IALD\eventos.jsonl").read_text(encoding="utf-8").splitlines():
    try:
        d = json.loads(ln)
    except ValueError:
        continue
    if d.get("seq") == 1912:
        ev = d
R["mensagem"] = {"sha256": sha(msg_p), "evento_1912_confere": bool(ev) and ev["quem"] == "codex-um-interface" and ev["dados"].get("sha256") == sha(msg_p),
                 "entrega_confere": entrega.get("canal", {}).get("sha256") == sha(msg_p)}
pedido = P / "PEDIDO.txt"
R["pedido"] = {"bytes": pedido.stat().st_size, "sha256": sha(pedido), "sha_na_mensagem": sha(pedido) in msg,
               "texto_na_mensagem": pedido.read_text(encoding="utf-8").strip() in msg}
zsha, zbytes = sha(ZIP), ZIP.stat().st_size
R["zip"] = {"sha256": zsha, "bytes": zbytes, "na_mensagem": zsha in msg and str(zbytes) in msg,
            "na_auditoria": zsha == aud.get("zipSha256") and zbytes == aud.get("zipBytes")}
ent, TEXTOS = {}, {}
with zipfile.ZipFile(ZIP) as z:
    R["zip"]["crc_ruim"] = z.testzip()
    for i in z.infolist():
        h = hashlib.sha256()
        with z.open(i) as f:
            for bl in iter(lambda: f.read(1 << 20), b""):
                h.update(bl)
        ent[i.filename] = {"bytes": i.file_size, "metodo": i.compress_type, "sha256": h.hexdigest(), "dir": i.is_dir()}
    for n in ent:
        if n.lower().endswith(TEXTO):
            TEXTOS[n] = z.read(n)
    INDEX = z.read("index.html") if "index.html" in ent else b""
ruins = [n for n in ent if n.startswith(("/", "\\")) or "\\" in n or ":" in n or ".." in n.split("/") or ent[n]["dir"]]
esp = aud["files"]
difer = [n for n in esp if n not in ent or ent[n]["sha256"] != esp[n]["sha256"] or ent[n]["bytes"] != esp[n]["bytes"]]
soltos = sorted(p.relative_to(PUB).as_posix() for p in PUB.rglob("*") if p.is_file())
solt_dif = [k for k in esp if not (PUB / k).is_file() or (PUB / k).stat().st_size != esp[k]["bytes"] or sha(PUB / k) != esp[k]["sha256"]]
man_files = dict(pubm["files"])
man_files["PUBLIC_DELIVERY.json"] = esp.get("PUBLIC_DELIVERY.json")
R["zip"].update({"entradas": len(ent), "nomes_inseguros": ruins, "a_mais_que_a_auditoria": sorted(set(ent) - set(esp)),
                 "faltam_da_auditoria": sorted(set(esp) - set(ent)), "diferem_da_auditoria": difer,
                 "metodos": sorted({e["metodo"] for e in ent.values()}), "extensoes": sorted({n.rsplit(".", 1)[-1].lower() for n in ent}),
                 "bytes_somados": sum(e["bytes"] for e in ent.values()), "bytes_da_auditoria": aud.get("publicBytes"),
                 "arvore_solta_igual_a_lista": soltos == sorted(esp), "arvore_solta_diferente": solt_dif,
                 "manifesto_publico_igual_a_auditoria": man_files == esp,
                 "hashes_ditos_na_mensagem": {k: (v in msg) for k, v in (("zip", zsha), ("manifesto", sha(PUB / "PUBLIC_DELIVERY.json")),
                                                                         ("pagina", sha(PUB / "index.html")), ("auditoria", sha(P / "AUDITORIA.json")))}})
evd = entrega.get("evidencia", [])
ruim_ev = [e["path"] for e in evd if not Path(e["path"]).is_file() or sha(e["path"]) != e["sha256"]]
R["entrega"] = {"evidencias": len(evd), "nao_conferem": ruim_ev, "estado": entrega.get("estado"), "unidade": entrega.get("unidade")}
if ruins or difer or solt_dif or R["zip"]["crc_ruim"] or not R["zip"]["manifesto_publico_igual_a_auditoria"] or ruim_ev or set(ent) != set(esp):
    achado("ALTA", "pacote", "o ZIP, a árvore solta, a auditoria ou o manifesto não conferem entre si")
proibidas = [n for n in ent if n.rsplit(".", 1)[-1].lower() in ("py", "ps1", "mjs", "js", "zip", "exe", "bat", "cmd", "sh", "wav", "npy", "bin", "cpp", "png")]
R["zip"]["extensoes_que_nao_deviam_subir"] = proibidas
if proibidas:
    achado("ALTA", "pacote", "o ZIP traz arquivos de bastidor: %s" % ", ".join(proibidas[:8]))


# ------------------------------------------------------------------ 2. os MP4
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
    topo, moov, fora = [], None, b""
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
            if t != "mdat":
                f.seek(pos)
                bloco = f.read(size)
                fora += bloco
                if t == "moov":
                    moov = bloco[hl:]
            pos += size
    out = {"topo": ["%s@%d(%d)" % x for x in topo], "inicio_rapido": None, "faixas": [], "cobre_o_arquivo": sum(x[2] for x in topo) == tam}
    ordem = [t for t, _, _ in topo]
    if "moov" in ordem and "mdat" in ordem:
        out["inicio_rapido"] = ordem.index("moov") < ordem.index("mdat")
    if moov is None:
        return out, fora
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
    return out, fora


R["mp4"], FORA_DO_MDAT = {}, {}
ling = pubm.get("languages", {}).get("audio", {})
for n in sorted(x for x in ent if x.endswith(".mp4")):
    m, fora = ler_mp4(PUB / n)
    FORA_DO_MDAT[n] = fora
    m["bytes"] = ent[n]["bytes"]
    m["bytes_fora_do_mdat"] = len(fora)
    if m.get("duracao_s"):
        m["taxa_media_kbps"] = round(ent[n]["bytes"] * 8 / m["duracao_s"] / 1000)
    sons = [f for f in m["faixas"] if f.get("tipo") == "soun"]
    vids = [f for f in m["faixas"] if f.get("tipo") == "vide"]
    m["lingua_do_som"] = sons[0].get("lingua") if sons else None
    m["lingua_esperada"] = ling.get(n)
    m["quadros_da_auditoria"] = aud["media"].get(Path(n).stem, {}).get("frames")
    R["mp4"][n] = m
    if m["inicio_rapido"] is not True:
        achado("MEDIA", n, "o índice (moov) não vem antes dos dados (mdat)")
    if len(sons) != 1 or len(vids) != 1:
        achado("MEDIA", n, "%d faixas de som e %d de imagem" % (len(sons), len(vids)))
    if m["lingua_do_som"] != m["lingua_esperada"]:
        achado("MEDIA", n, "língua da faixa de som %r, esperada %r" % (m["lingua_do_som"], m["lingua_esperada"]))
    if vids and vids[0].get("amostras") != m["quadros_da_auditoria"]:
        achado("MEDIA", n, "quadros %r, a auditoria diz %r" % (vids[0].get("amostras"), m["quadros_da_auditoria"]))


# ------------------------------------------------------------------ 3. as legendas VTT e as transcrições TXT
RE_T = re.compile(r"^(?:(\d+):)?(\d{2}):(\d{2})\.(\d{3})\s+-->\s+(?:(\d+):)?(\d{2}):(\d{2})\.(\d{3})")
RE_X = re.compile(r"^(\d{2}):(\d{2}):(\d{2})\.(\d{3})\s+\S")


def seg(h, m, s, ms):
    return int(h or 0) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


R["vtt"], INICIOS = {}, {}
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
    filme = n.split(".")[0]
    durs = [v.get("duracao_s") for k, v in R["mp4"].items() if Path(k).stem.startswith(filme + "-")]
    info.update({"falas": len(cues), "ordem_ok": ordem_ok, "sobrepostas": sobre, "fim_s": cues[-1][1] if cues else None,
                 "maior_fala_s": round(max((c - a) for a, c in cues), 2) if cues else None, "duracoes_do_filme_s": durs,
                 "cabe_no_filme": bool(cues) and bool(durs) and all(d and cues[-1][1] <= d + 0.5 for d in durs)})
    INICIOS[n] = [a for a, _ in cues]
    tx = n[:-4] + ".txt"
    if tx in TEXTOS:
        tl = [seg(*mm.group(1, 2, 3, 4)) for mm in (RE_X.match(x.strip()) for x in TEXTOS[tx].decode("utf-8", "replace").splitlines()) if mm]
        info["txt_falas"] = len(tl)
        info["txt_mesmos_inicios"] = tl == INICIOS[n]
    R["vtt"][n] = info
    if info["cabecalho"].strip() != "WEBVTT" or not info["utf8"] or not ordem_ok or not info["cabe_no_filme"] or not info.get("txt_mesmos_inicios"):
        achado("MEDIA", n, "legenda ou transcrição fora do formato ou do tempo: %s" % json.dumps(info, ensure_ascii=False))
R["vtt_total_de_falas"] = sum(v["falas"] for v in R["vtt"].values())
R["vtt_mesmos_inicios_entre_linguas"] = {f: len({tuple(v) for k, v in INICIOS.items() if k.startswith(f + ".")}) == 1 for f in ("A", "B")}
if R["vtt_total_de_falas"] != aud.get("subtitles") or not all(R["vtt_mesmos_inicios_entre_linguas"].values()):
    achado("MEDIA", "legendas", "total de falas %r (auditoria %r) ou inícios diferentes entre línguas" % (R["vtt_total_de_falas"], aud.get("subtitles")))


# ------------------------------------------------------------------ 4. a página
html = INDEX.decode("utf-8", "replace")
H = {"bytes": len(INDEX), "sha256": sha_b(INDEX)}
H["meta_http_equiv"] = re.findall(r"<meta[^>]+http-equiv[^>]*>", html, re.I)[:10]
H["scripts_com_src"] = re.findall(r"<script[^>]*\ssrc\s*=\s*[\"']?([^\"'\s>]+)", html, re.I)
inl = re.findall(r"<script(?![^>]*\ssrc\s*=)([^>]*)>(.*?)</script>", html, re.I | re.S)
H["scripts_inline"] = [{"atributos": a.strip()[:60], "bytes": len(c.encode("utf-8")),
                        "csp": "sha256-" + base64.b64encode(hashlib.sha256(c.encode("utf-8")).digest()).decode()} for a, c in inl]
sty = re.findall(r"<style[^>]*>(.*?)</style>", html, re.I | re.S)
H["blocos_style"] = [{"bytes": len(c.encode("utf-8")), "csp": "sha256-" + base64.b64encode(hashlib.sha256(c.encode("utf-8")).digest()).decode()} for c in sty]
H["folhas_de_estilo_externas"] = re.findall(r"<link[^>]+rel\s*=\s*[\"']?stylesheet[^>]*>", html, re.I)
H["atributos_style"] = len(re.findall(r"\sstyle\s*=\s*[\"']", html, re.I))
H["manipuladores_inline"] = sorted(set(re.findall(r"\s(on[a-z]+)\s*=\s*[\"']", html, re.I)))
PADROES = {"eval(": r"\beval\s*\(", "new Function": r"new\s+Function\s*\(", "setTimeout(texto)": r"set(?:Timeout|Interval)\s*\(\s*[\"'`]",
           "document.write": r"document\.write", "innerHTML": r"\.innerHTML\b", "insertAdjacentHTML": r"insertAdjacentHTML", "Worker": r"\bnew\s+(?:Shared)?Worker\s*\(",
           "serviceWorker": r"serviceWorker", "WebAssembly": r"WebAssembly", "import()": r"\bimport\s*\(", "fetch(": r"\bfetch\s*\(",
           "XMLHttpRequest": r"XMLHttpRequest", "WebSocket": r"WebSocket", "EventSource": r"EventSource", "sendBeacon": r"sendBeacon",
           "localStorage": r"localStorage", "sessionStorage": r"sessionStorage", "indexedDB": r"indexedDB", "document.cookie": r"document\.cookie",
           "createObjectURL": r"createObjectURL", "<iframe": r"<iframe", "<form": r"<form", "<object|<embed": r"<(?:object|embed)\b", "<base": r"<base\b",
           "window.open": r"window\.open", "target=_blank": r"target\s*=\s*[\"']?_blank", "rel=noopener": r"noopener", "autoplay": r"\bautoplay\b",
           "playsinline": r"playsinline", "canvas": r"<canvas|getContext\s*\(", "AudioContext": r"AudioContext", "MediaSource": r"MediaSource",
           "textTracks/addTextTrack": r"textTracks|addTextTrack|<track", "history.pushState": r"pushState|replaceState", "location.hash": r"location\.hash|hashchange",
           "noscript": r"<noscript", "mediaBase": r"mediaBase", "bench": r"\bbench\b"}
H["usos"] = {k: len(re.findall(rx, html)) for k, rx in PADROES.items() if re.search(rx, html)}
H["preload_valores"] = sorted(set(re.findall(r"preload\s*=\s*[\"']?(\w+)", html)))
H["storage_chaves"] = sorted(set(re.findall(r"(?:local|session)Storage\.(?:get|set|remove)Item\s*\(\s*([^,)]{1,60})", html)))[:20]
ext = re.findall(r"https?://[^\s\"'<>)\\`]+", html)
H["hosts_externos"] = {}
for u in set(ext):
    hh = re.sub(r"^https?://([^/]+).*$", r"\1", u)
    H["hosts_externos"][hh] = H["hosts_externos"].get(hh, 0) + 1
H["urls_externas"] = sorted(set(ext))
carga = set(re.findall(r"(?:src|poster)\s*=\s*[\"'](https?://[^\"']+)", html, re.I)) | set(re.findall(r"url\(\s*[\"']?(https?://[^\"')]+)", html, re.I)) \
    | set(re.findall(r"@import\s+[\"'](https?://[^\"']+)", html, re.I)) | set(re.findall(r"<link[^>]+href\s*=\s*[\"'](https?://[^\"']+)", html, re.I))
H["recursos_carregados_de_fora"] = sorted(carga)
H["tags_video"] = [x[:300] for x in re.findall(r"<video[^>]*>", html, re.I)]
H["tags_link"] = [x[:200] for x in re.findall(r"<link[^>]*>", html, re.I)]
H["noscript"] = [re.sub(r"\s+", " ", x)[:1500] for x in re.findall(r"<noscript>(.*?)</noscript>", html, re.I | re.S)]
hrefs = sorted(set(re.findall(r"(?:href|src|poster)\s*=\s*[\"']?([^\"'\s>]+)", html, re.I)))
H["href_src_estaticos"] = hrefs
loc_est = [x.split("#")[0] for x in hrefs if not re.match(r"(?:https?:|data:|mailto:|#|javascript:)", x)]
H["estaticos_locais_que_faltam_no_pacote"] = sorted({x for x in loc_est if x and x not in ent})
locais = set(re.findall(r"[\"'`(=]\s*((?:\./)?[A-Za-z0-9_][A-Za-z0-9_.\-/]*\.(?:mp4|webm|vtt|jpg|jpeg|png|webp|txt|json|js|mjs|css|wasm|bin|npy|svg|ico|woff2?|pdf|zip|md))\b", html))
locais = {x[2:] if x.startswith("./") else x for x in locais if "://" not in x}
H["arquivos_locais_citados"] = sorted(locais)
base_m = pubm.get("mediaBase", "")
H["mediaBase_do_manifesto"] = base_m
H["mediaBase_na_pagina"] = html.count(base_m)
H["citados_que_nao_estao_no_zip"] = sorted(x for x in locais if x not in ent and (base_m + x) not in ent)
H["no_zip_e_nao_citados_literalmente"] = sorted(x for x in ent if x != "index.html" and x not in locais and x[len(base_m):] not in locais and x not in loc_est)
ids = set(re.findall(r"\sid\s*=\s*[\"']?([A-Za-z0-9_\-]+)", html))
H["ids"] = len(ids)
H["ancoras_pedidas"] = {a: {"id_estatico": a in ids, "ocorrencias_no_texto": len(re.findall(r"[\"'#]%s[\"'\s,]" % re.escape(a), html))}
                        for a in ("A15", "A15-en", "B17", "coma", "geometria", "programa", "A01", "B23")}
H["lang"] = re.findall(r"<html[^>]*\slang\s*=\s*[\"']?([A-Za-z\-]+)", html, re.I)
H["title"] = re.findall(r"<title>(.*?)</title>", html, re.I | re.S)[:1]
H["meta"] = [x[:220] for x in re.findall(r"<meta[^>]*>", html, re.I)][:20]
R["pagina"] = H
if H["citados_que_nao_estao_no_zip"] or H["estaticos_locais_que_faltam_no_pacote"]:
    achado("MEDIA", "index.html", "cita arquivos locais que não estão no pacote: %s" % ", ".join((H["citados_que_nao_estao_no_zip"] + H["estaticos_locais_que_faltam_no_pacote"])[:8]))
if H["recursos_carregados_de_fora"] or H["scripts_com_src"]:
    achado("MEDIA", "index.html", "carrega recursos de fora ou script por endereço: %s" % ", ".join((H["recursos_carregados_de_fora"] + H["scripts_com_src"])[:6]))
ico_site = SITE / "assets" / "betatgl.ico"
R["icone"] = {"igual_ao_do_site": ico_site.is_file() and sha(ico_site) == ent.get("betatgl.ico", {}).get("sha256")}


# ------------------------------------------------------------------ 5. o texto: a guarda privada da custódia (texto e binários) e a régua
G = {}
try:
    sys.path.insert(0, str(CEN / "tools"))
    from custodia_g1 import caminhos as _cam, espelho as _esp, espelho_pares as _EP
    _ctx = types.SimpleNamespace(c=_cam.Caminhos({}), versao="v417")
    priv, isentos = _EP.carregar_marcadores_privados(), _esp._termos_isentos(_ctx)

    def conta_bytes(b):
        t = b.decode("utf-8", "replace")
        for s in isentos:
            t = t.replace(s, " ")
        return sum(len(g.findall(t)) for g in _EP.GUARDA) + sum(len(g.findall(t)) for g in priv)

    cont = {}
    for k in sorted(ent):
        if k.lower().endswith(TEXTO):
            cont[k] = _EP.guarda_conta(PUB / k, priv, isentos)
        elif k.lower().endswith(".mp4"):
            cont[k + " (fora do mdat)"] = conta_bytes(FORA_DO_MDAT[k])
        else:
            cont[k] = conta_bytes((PUB / k).read_bytes())
    G["guarda_privada"] = {"rodou": True, "marcadores": len(priv), "isentos": len(isentos), "arquivos": len(cont),
                           "de_texto": sum(1 for k in cont if k.lower().endswith(TEXTO)), "com_ocorrencia": {k: v for k, v in cont.items() if v is None or v}}
    if G["guarda_privada"]["com_ocorrencia"]:
        achado("ALTA", "texto", "a guarda privada da custódia conta ocorrências: %s" % json.dumps(G["guarda_privada"]["com_ocorrencia"], ensure_ascii=False))
except Exception as e:      # falha visível: a guarda não rodou
    G["guarda_privada"] = {"rodou": False, "erro": "%s: %s" % (e.__class__.__name__, str(e)[:200])}
    achado("ALTA", "texto", "a guarda privada da custódia NÃO rodou sobre o pacote: %s" % G["guarda_privada"]["erro"])
REGUA = {"confirmada (creditação)": r"confirmad[ao]s?\b|\bconfirm(?:ed|s|ation)?\b|confirmée?s?\b|证实|確認|确认",
         "pós-dição": r"p[oó]s-?di[cç][aã]o|post-?dict", "retrodição": r"retrodi[cç]|rétrodiction|追溯|回溯",
         "prevê / predicts": r"\bprev[êe]\b|previs[ãa]o|\bpredict|prédi|预测|预言",
         "signo antigo (α², α₂, ALPHA2)": r"α\s*[²₂]|alpha_?2\b|ALPHA2",
         "provada / proved": r"\bprovad[ao]s?\b|\bproved\b|\bproven\b|prouvée?s?\b|demonstrad[ao]s?\b",
         "caminho local ou usuário": r"[A-Za-z]:\\\\?[A-Za-z]|/Users/|\\Users\\|rotol|localhost|127\.0\.0\.1|file://",
         "correio eletrônico": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", "confidenciais nomeados": r"iald_stack|psion_state|\.env\b|api[_-]?key|\bsenha\b|password|\btoken\b",
         "Clay / Milênio / P = NP": r"\bClay\b|Mil[êe]nio|Millennium|P\s*=\s*NP|P\s*=\s*nP", "sem leitor": r"sem (?:o )?leitor|without (?:the |a )?reader",
         "gravidade quântica": r"gravidade qu[âa]ntica|quantum gravity|gravité quantique|量子引力", "β com dígitos": r"0[.,]0120\d+|0[.,]01203",
         "POSTULATE": r"POSTULA", "acoplamento": r"acoplamento|coupling|couplage|耦合"}
G["regua"] = {}
for nome, rx in REGUA.items():
    achou = {}
    for k, b in TEXTOS.items():
        t = b.decode("utf-8", "replace")
        ms = list(re.finditer(rx, t, 0 if nome.startswith("signo antigo") else re.I))
        if ms:
            achou[k] = {"n": len(ms), "trechos": [re.sub(r"\s+", " ", t[max(0, m.start() - 80):m.end() + 80]) for m in ms[:5]]}
    if achou:
        G["regua"][nome] = achou
R["texto"] = G


# ------------------------------------------------------------------ 6. a procedência
PR = {}
try:
    sci = json.loads((P / "codigo" / "science.json").read_bytes())
    cap = json.loads((P / "codigo" / "chapters.json").read_bytes())
    com = sci.get("commit", "")
    PR["commit"] = com
    PR["commit_do_manifesto_publico"] = pubm.get("commit_the_boundary") == com
    PR["commit_existe"] = git("cat-file", "-t", com)[1].strip() == "commit"
    PR["cabeca_do_espelho"] = git("rev-parse", "HEAD")[1].strip()
    PR["commit_e_ancestral_da_cabeca"] = git("merge-base", "--is-ancestor", com, "HEAD")[0] == 0
    PR["doi"] = {"ciencia": sci.get("doi"), "manifesto": pubm.get("doi")}
    blobs = {}

    def blob(caminho, rev=None):
        k = (rev or com, caminho)
        if k not in blobs:
            rc, b = git("show", "%s:%s" % (rev or com, caminho), binario=True)
            blobs[k] = b if rc == 0 else None
        return blobs[k]

    PR["artefatos"] = []
    for a in sci.get("art", []):
        mm = re.match(r"https://raw\.githubusercontent\.com/rotolimiguel-iald/the_boundary/([0-9a-f]{40})/(.+)$", a.get("url", ""))
        item = {"nome": a.get("name"), "url_no_commit": bool(mm and mm.group(1) == com), "url_na_pagina": a.get("url", "") in html}
        if mm:
            cam = unquote(mm.group(2))
            b = blob(cam, mm.group(1))
            item["hash_confere"] = b is not None and sha_b(b) == a.get("hash")
            bh = blob(cam, "HEAD")
            item["igual_na_cabeca"] = bh is not None and sha_b(bh) == a.get("hash")
        PR["artefatos"].append(item)
    um = blob(UMDIR + "/um.py")
    selo = blob(UMDIR + "/um_absoluto_selo.json")
    core_b = blob(UMDIR + "/um_absoluto.json")
    pilar_b = blob(UMDIR + "/um_absoluto_pilar_quantico.json")
    man_h = blob("MANIFESTO_DE_CONFERENCIA_v417.json", "HEAD")
    if man_h is None:
        cands = [x for x in git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines() if x.endswith("MANIFESTO_DE_CONFERENCIA_v417.json")]
        PR["manifesto_caminhos"] = cands
        man_h = blob(cands[0], "HEAD") if cands else None
    pins = pubm.get("pins", {})
    PR["pinos"] = {"iguais_ciencia_referencia_manifesto": pins == sci.get("origin") == json.loads((P / "codigo" / "reference.json").read_bytes()),
                   "engine": um is not None and sha_b(um) == pins.get("engine"), "core": core_b is not None and sha_b(core_b) == pins.get("core"),
                   "seal": selo is not None and sha_b(selo) == pins.get("seal"),
                   "manifest_na_cabeca": man_h is not None and sha_b(man_h) == pins.get("manifest"),
                   "manifesto_cita_o_doi": man_h is not None and b"25188940" in man_h}
    selo_t = selo.decode("utf-8", "replace") if selo else ""
    selo_j = json.loads(selo_t) if selo_t else {}
    rh = pubm.get("result_hash", "")
    PR["selo"] = {"result_hash_no_selo": rh in selo_t and rh == sci.get("result"),
                  "chaves_com_o_result_hash": [k for k, v in selo_j.items() if isinstance(v, str) and v == rh][:5],
                  "vereditos_no_selo": {g[:40]: (g in selo_t) for g in sci.get("gate", [])},
                  "qg_closure_verdict": selo_j.get("qg_closure_verdict"),
                  "chaves_com_o_segundo_veredito": [k for k, v in selo_j.items() if isinstance(v, str) and v == (sci.get("gate") or ["", ""])[1]][:5],
                  "vereditos_nos_guias": {n: all(g in TEXTOS[n].decode("utf-8", "replace") for g in sci.get("gate", [])) for n in ("capitulos.pt-BR.md", "chapters.en.md", "index.html")},
                  "clean_expected": [sci.get("clean"), sci.get("expected")],
                  "escada_no_selo": [k + "=" + str(v) for k, v in selo_j.items() if isinstance(v, (int, float)) and v == sci.get("clean")][:6]}
    core = json.loads(core_b)["core"] if core_b else {}
    cita_core = sorted(set(re.findall(r"core\s*·\s*([A-Za-z0-9_]+)", json.dumps(cap, ensure_ascii=False))) | {"coma_reveal_state_v376"})
    PR["chaves_do_core_citadas"] = {k: (k in core) for k in cita_core}
    PR["core_trechos"] = {k: json.dumps(core.get(k), ensure_ascii=False)[:260] for k in cita_core if k in core}
    teo = sci.get("proof", "")
    curto = teo.split(".")[-1]
    PR["teorema"] = {"nome": teo, "no_core": teo.encode() in (core_b or b""), "nome_curto_no_core": curto.encode() in (core_b or b"")}
    rc, out = git("grep", "-n", "-F", curto, com, "--", "*.lean", timeout=600)
    PR["teorema"]["no_lean_do_commit"] = [re.sub(r"^[0-9a-f]{40}:", "", x)[:230] for x in out.splitlines()][:6]
    ct = (core_b or b"").decode("utf-8", "replace")
    i = ct.find(teo)
    PR["teorema"]["trecho_do_core"] = re.sub(r"\s+", " ", ct[max(0, i - 200):i + 420]) if i >= 0 else None
    pj = json.loads(pilar_b) if pilar_b else {}
    PR["pilar"] = {"chaves": list(pj.keys())[:30] if isinstance(pj, dict) else str(type(pj)), "q_da_ciencia": sci.get("q"),
                   "ocorrencias_de_672": len(re.findall(r"\b672\b", (pilar_b or b"").decode("utf-8", "replace")))}

    def acha(o, alvo, cam="", out=None, lim=12):
        out = [] if out is None else out
        if len(out) >= lim:
            return out
        if isinstance(o, dict):
            for k, v in o.items():
                acha(v, alvo, cam + "/" + str(k), out, lim)
        elif isinstance(o, list):
            if len(o) == alvo:
                out.append(cam + " (lista de %d)" % alvo)
            for j, v in enumerate(o[:40]):
                acha(v, alvo, cam + "[%d]" % j, out, lim)
        elif isinstance(o, (int, float)) and not isinstance(o, bool) and o == alvo:
            out.append(cam)
        return out

    PR["pilar"]["onde_esta_672"] = acha(pj, 672)
    PR["pilar"]["onde_esta_12"] = acha(pj, 12)
    # as linhas do um.py citadas pelos capítulos
    linhas = um.decode("utf-8", "replace").split("\n") if um else []
    linhas = [x.rstrip("\r") for x in linhas]
    PR["um_py_linhas"] = len(linhas)
    caps, estat = [], {}
    for filme in ("A", "B"):
        for c in cap.get(filme, []):
            f = str(c.get("source", ""))
            estat[str(c.get("status"))] = estat.get(str(c.get("status")), 0) + 1
            item = {"id": c.get("id"), "t": c.get("t"), "estatuto": c.get("status"), "titulo": (c.get("title") or [""])[0], "eq": str(c.get("eq", ""))[:90], "fonte": f, "trechos": []}
            for mm in re.finditer(r"um\.py\s*·\s*L(\d+)(?:[–-](\d+))?", f):
                a, b2 = int(mm.group(1)), int(mm.group(2) or mm.group(1))
                item["trechos"].append({"linhas": [a, b2], "existem": 1 <= a <= b2 <= len(linhas),
                                        "texto": [re.sub(r"\s+", " ", x)[:150] for x in linhas[a - 1:min(b2, a + 3)]]})
            caps.append(item)
    PR["capitulos"] = caps
    PR["estatutos"] = estat
    PR["capitulos_total"] = {"A": len(cap.get("A", [])), "B": len(cap.get("B", [])), "auditoria": aud.get("chapters")}
    PR["trechos_do_um_py_que_nao_existem"] = [c["id"] for c in caps for t in c["trechos"] if not t["existem"]]
    # os guias contra os capítulos
    guia = {}
    for nome, ix in (("capitulos.pt-BR.md", 0), ("chapters.en.md", 1)):
        t = TEXTOS[nome].decode("utf-8", "replace")
        secs = re.findall(r"^### ([AB]\d\d) · (\d\d):(\d\d) · (.+?)\s*\n\s*\n\[([A-Z]+)\]", t, re.M)
        esper = [(c["id"], int(c["t"]), (c.get("title") or ["", ""])[ix], c.get("status")) for f in ("A", "B") for c in cap.get(f, [])]
        tem = [(a, int(b) * 60 + int(c2), d2.strip(), e) for a, b, c2, d2, e in secs]
        guia[nome] = {"secoes": len(secs), "iguais_aos_capitulos": tem == esper, "diferentes": [x for x, y in zip(tem, esper) if x != y][:6],
                      "explicacoes_presentes": sum(1 for f in ("A", "B") for c in cap.get(f, []) if (c.get("explain") or ["", ""])[ix][:60] in t)}
    PR["guias"] = guia
    PR["explicacoes_pt_na_pagina"] = sum(1 for f in ("A", "B") for c in cap.get(f, []) if json.dumps((c.get("explain") or [""])[0], ensure_ascii=False)[1:41] in html
                                         or (c.get("explain") or [""])[0][:40] in html)
    # os fragmentos numéricos (convenção do Codex: linhas inclusivas, unidas com LF, com dedent)
    frag = {}
    for nome in ("replay.json", "r1_replay.json"):
        fr = json.loads((P / "codigo" / nome).read_bytes())["numeric_fragments"]
        ok = sum(1 for f in fr if sha_b(textwrap.dedent("\n".join(linhas[f["lines"][0] - 1:f["lines"][1]])).encode()) == f["sha256"])
        frag[nome] = [ok, len(fr)]
    PR["fragmentos"] = frag
    v1 = None
    for raiz in (P, P / "codigo", Path(r"C:\IALD\um_interface\filmes")):
        for q in raiz.rglob("tgl video v1.py"):
            v1 = q
            break
        if v1:
            break
    extras = []
    for s in sci.get("sources", []):
        a, b2 = s["lines"]
        if s["source"] == "um.py":
            extras.append({"fonte": "um.py", "linhas": [a, b2], "confere": sha_b(textwrap.dedent("\n".join(linhas[a - 1:b2])).encode()) == s["sha256"]})
        else:
            extras.append({"fonte": s["source"], "linhas": [a, b2], "confere": None})
    PR["trechos_da_ciencia"] = extras
    nomes = git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines()
    PR["tgl_video_v1_no_espelho"] = [x for x in nomes if "video v1" in x.lower() or "video_v1" in x.lower()][:6]
    loc = json.loads((P / "codigo" / "local.json").read_bytes())
    PR["pinos_locais"] = loc
    achou_loc = {}
    for x in PR["tgl_video_v1_no_espelho"]:
        b = blob(x, "HEAD")
        if b is not None:
            achou_loc[x] = sha_b(b) == loc.get("v1")
    PR["tgl_video_v1_confere"] = achou_loc
    PR["stdout_no_espelho"] = [x for x in nomes if re.search(r"rodada_v417_stdout|stdout.*v417|v417.*stdout", x, re.I)][:6]
    PR["stdout_confere"] = {x: (sha_b(blob(x, "HEAD") or b"") == loc.get("log")) for x in PR["stdout_no_espelho"]}
    # os números: o ângulo de Miguel (duas constantes) e a conta de Coma
    N = {}
    ut = um.decode("utf-8", "replace") if um else ""
    for nome in ("ALPHA_FINE_CODATA_2018", "SEALED_CODATA_ALPHA"):
        ma = re.search(r"^\s*%s\s*=\s*([0-9.eE+-]+)" % nome, ut, re.M)
        if ma:
            alfa = float(ma.group(1))
            beta = alfa * math.sqrt(math.e)          # em runtime, como a casa manda
            N[nome] = {"valor": ma.group(1), "angulo_graus": math.degrees(math.asin(math.sqrt(beta)))}
    N["angulo_da_auditoria"], N["angulo_do_nucleo_na_auditoria"] = aud.get("angle"), aud.get("coreAngle")

    def alfas(o, cam="", out=None):
        out = {} if out is None else out
        if isinstance(o, dict):
            for k, v in o.items():
                alfas(v, cam + "/" + str(k), out)
        elif isinstance(o, float) and 0.00729 < o < 0.00730 and len(out) < 40:
            out[cam] = o
        return out

    al = alfas(core)
    dist = {}
    for k, v in al.items():
        dist.setdefault(repr(v), []).append(k)
    N["alfas_do_core"] = {v: {"angulo_graus": math.degrees(math.asin(math.sqrt(float(v) * math.sqrt(math.e)))), "onde": ks[:3], "n": len(ks)} for v, ks in dist.items()}
    coma = core.get("coma_reveal_state_v376", {})
    N["coma_do_core_texto"] = json.dumps(coma, ensure_ascii=False)[:2400]
    rc1 = json.loads((P / "codigo" / "r1_coma.json").read_bytes())
    N["coma_r1"] = rc1
    sp = math.hypot(rc1["sD_stat"], rc1["sD_sys"])
    N["coma_recalculo"] = {"sp": sp, "z": (rc1["D_E2_med"] - rc1["Dref"]) / math.hypot(sp, rc1["sref"]), "z_da_auditoria": aud.get("sigma")}
    N["D1a_no_registro_do_core"] = "D1a" in json.dumps(coma, ensure_ascii=False)
    PR["numeros"] = N
except Exception as e:
    import traceback
    PR["erro"] = "%s: %s | %s" % (e.__class__.__name__, str(e)[:300], traceback.format_exc()[-600:])
    achado("MEDIA", "procedencia", "a conferência dos pinos parou: %s" % PR["erro"][:300])
R["procedencia"] = PR

# ------------------------------------------------------------------ saída
saida = D / "004_MEDIDAS_FILMES.json"
tmp = saida.with_name(saida.name + ".tmp")
tmp.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
if tmp.stat().st_size < 2000:
    sys.exit("saída pequena demais: nada gravado")
os.replace(tmp, saida)
print("gravado", saida.name, saida.stat().st_size, "B | sha16", sha(saida)[:16])
for k in ("mensagem", "pedido", "zip", "entrega", "icone"):
    print(k.upper() + ":", json.dumps(R[k], ensure_ascii=False))
print("ACHADOS:", json.dumps(R["achados"], ensure_ascii=False, indent=1))
