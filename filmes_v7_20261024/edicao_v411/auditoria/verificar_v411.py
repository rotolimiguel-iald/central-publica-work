"""QA somente leitura dos insumos. Rodar com Python 3.12+ depois da renderização."""
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

AUDIT = Path(__file__).resolve().parent
VIDEO = Path("C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/video_um")
OLD = VIDEO / "delivery_v7"
NEW = VIDEO / "delivery_v411"
SOURCES = VIDEO.parent / "Nós"
CUSTODY = Path("C:/IALD/Central de Patentes/work/custodia_v411_13nov/fatos_v411.json")
VAULT = Path("C:/IALD/Central de Patentes/vault/originals_copy/um_unificado_v411")
NAME = "PUBLIC_DELIVERY_V7.json"
PROBE = Path("C:/IALD/projetos_pyhton/IALD/vendor/ffmpeg/ffprobe.exe")
FFMPEG = VIDEO / "node_modules/@ffmpeg-installer/win32-x64/ffmpeg.exe"
LANGS = ("en", "pt-BR", "fr", "zh-Hans")
VOICES = ("en", "pt-BR")
# Fonte da abertura multilíngue escrita pela produção.
OPENING = AUDIT.parent / "som/lines.json"
TOL = 0.10  # segundos, cobre arredondamento de quadro e padding dos codecs
STAMP = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def remux_receipt():
    root = AUDIT.parent
    flags = [p for p in root.rglob("MUX_FORMULA_R2.ok") if AUDIT not in p.parents and p.is_file()]
    if not flags:
        raise FileNotFoundError("MUX_FORMULA_R2.ok da produção em edicao_v411")
    require(len(flags) == 1 and flags[0].resolve().is_relative_to(root), "Marcador R2 ambíguo/externo")
    flag = flags[0]
    before = stamp(flag)
    row = {"path": flag.relative_to(root).as_posix(), "mtime_ns": before[1], **measure(flag)}
    for p in (NEW/"render").iterdir():
        if re.fullmatch(r"filme[12]_(?:720|1080)p(?:_pt-BR)?\.(mp4|webm)", p.name):
            require(p.stat().st_mtime_ns <= before[1], f"Mídia mais recente que o marcador R2: {p.name}")
    require(before == stamp(flag), "Marcador mudou durante a leitura")
    return row


def stamp(path):
    st = path.stat()
    return (st.st_size, st.st_mtime_ns, st.st_ino)


def measure(path):
    before = stamp(path)
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    require(stamp(path) == before, f"Arquivo mudou durante o hash: {path.name}")
    return {"bytes": before[0], "sha256": digest}


def atomic(path, data):
    if path.is_file() and path.read_bytes() == data:
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".qa-", delete=False) as tmp:
        temp = Path(tmp.name)
    try:
        temp.write_bytes(data)
        require(temp.read_bytes() == data, "Escrita temporária incompleta")
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def source_check():
    seal_file = SOURCES / "um_absoluto_selo.json"
    log_file = SOURCES / "rodada_v411_stdout.txt"
    files = {p.name: measure(p) for p in [SOURCES / "um.py", seal_file, log_file, CUSTODY]}
    for name in ("um.py", seal_file.name, log_file.name):
        require(files[name] == measure(VAULT / name), f"Fonte do Nós diverge da custódia v411: {name}")
    seal, custody = read(seal_file), read(CUSTODY)
    log = log_file.read_text(encoding="utf-8-sig")
    require(seal["um_version"] == custody["versao"] == "v411", "Versão da custódia/selo")
    require(seal["sha256"]["um.py"] == custody["pin"] == files["um.py"]["sha256"], "SHA do programa diverge")
    require(custody["bytes_um_py"] == files["um.py"]["bytes"], "Tamanho do programa diverge")
    require(seal["timestamp"] == custody["timestamp"], "Instante do selo diverge")
    require(seal["fail_closed_selftest"] == "FAIL_CLOSED_SELFTEST_PASSED" and
            ">>> FAIL_CLOSED_SELFTEST_PASSED <<<" in log, "Selftest ausente")
    require(log.rstrip().endswith("RITO_RC=0") and "[v411] " in log and "h0dn_bg1_v411=SELOU" in log,
            "Log sem término ou registro v411 esperado")
    world = re.search(r"hash do mundo \(codigo\+manifesto\+dados\): ([0-9a-f]{16,64})\b", log)
    require(world and seal["result_hash"].startswith(world[1]), "Selo/log divergem no hash do mundo")
    return {"version": "v411", "timestamp": seal["timestamp"], "result_hash": seal["result_hash"],
            "log_result_hash_prefix": world[1], "selftest": seal["fail_closed_selftest"], "rito_rc": 0,
            "files": files}


def baseline():
    rows = {}
    for entry in read(OLD / NAME)["public_files"]:
        key = entry["path"]
        p = (OLD / key).resolve()
        require(p.is_relative_to(OLD) and p != OLD / NAME and key not in rows, f"Entrada V7 inválida: {key}")
        row = measure(p)
        require(row == {k: entry[k] for k in row}, f"Bytes V7 divergem do manifesto: {key}")
        rows[key] = row
    return rows


def public_anchors():
    prov = read(NEW/"PROVENANCE_PUBLIC.json")
    lines = (SOURCES/"rodada_v411_stdout.txt").read_text(encoding="utf-8-sig").splitlines()
    anchors = []
    for number, excerpt in prov["stdout_excerpt"].items():
        i = int(number)
        require(1 <= i <= len(lines) and lines[i-1] == excerpt and excerpt.strip(), f"Excerto L{i}")
        anchors.append({"line": i, "ok": True, "sha256_utf8": hashlib.sha256(excerpt.encode()).hexdigest()})
    require(anchors and len({r["line"] for r in anchors}) == len(anchors), "Âncoras ausentes/repetidas")
    return anchors


def inventory():
    # delivery_v411 é a árvore de distribuição. Raízes privadas e temporários
    # não entram na lista pública. Todo outro arquivo regular entra, inclusive novo.
    rows, excluded = {}, []
    if not NEW.exists():
        return rows, excluded
    require(NEW.resolve() == NEW and OLD.resolve() != NEW.resolve(), "Raiz de destino redirecionada")
    for folder, dirs, files in NEW.walk(on_error=raise_io):
        for name in dirs[:]:
            p = folder / name
            require(not p.is_symlink() and not p.is_junction(), f"Diretório redirecionado: {name}")
            if name.startswith(".") or name in {"private", "__pycache__", "node_modules"}:
                excluded.append(p.relative_to(NEW).as_posix() + "/")
                dirs.remove(name)
        for name in files:
            p = folder / name
            key = p.relative_to(NEW).as_posix()
            require(not p.is_symlink() and p.is_file(), f"Entrada irregular: {key}")
            if key == NAME:
                continue
            if name.startswith(".") or ".bak_" in name or p.suffix.lower() in {".bak", ".tmp", ".part", ".partial"}:
                excluded.append(key)
                continue
            rows[key] = stamp(p)
    return dict(sorted(rows.items())), sorted(excluded)


def raise_io(err):
    raise err


def run(args):
    r = subprocess.run([str(a) for a in args], capture_output=True, encoding="utf-8", errors="replace")
    require(r.returncode == 0 and not r.stderr.strip(),
            f"{Path(args[0]).stem} rc={r.returncode}: {r.stderr.strip()[:480]}")
    return r.stdout


def probe(path):
    return json.loads(run([PROBE, "-protocol_whitelist", "file", "-v", "error", "-show_entries",
                           "format=format_name,duration:stream=index,codec_type,codec_name,width,height,duration,avg_frame_rate:stream_tags=language,DURATION",
                           "-of", "json", path]))


def seconds(text):
    result = 0.0
    for part in text.split(":"):
        result = 60 * result + float(part)
    return result


def decode(path, meta, duration, loop):
    streams = meta["streams"]
    vid = [s for s in streams if s["codec_type"] == "video"]
    aud = [s for s in streams if s["codec_type"] == "audio"]
    webm = path.suffix.lower() == ".webm"
    require(("webm" if webm else "mp4") in meta["format"]["format_name"].split(","), "Contêiner inesperado")
    require(len(vid) == 1 and len(aud) == int(not loop) and len(streams) == len(vid)+len(aud),
            "Quantidade/tipo de streams inesperados")
    video = vid[0]
    require(video["codec_name"] == ("vp9" if webm else "h264"), "Codec de vídeo inesperado")
    if not loop:
        height = 720 if "720p" in path.stem else 1080
        require((video["width"], video["height"]) == (height*16//9, height), "Resolução inesperada")
        require(aud[0]["codec_name"] == ("opus" if webm else "aac"), "Codec de áudio inesperado")
        lang = aud[0].get("tags", {}).get("language", "und").lower()
        expected = ("por", "pt", "pt-br") if "_pt" in path.stem.lower() else ("eng", "en")
        require(lang in (*expected, "und"), f"Rótulo de áudio contradiz variante: {lang}")
    length = float(meta["format"]["duration"])
    require(math.isfinite(length) and length > 0, "Duração inválida")
    if not loop:
        require(abs(duration-length) <= TOL, f"Duração {length}s, alvo {duration}s")
    # Terminação real de cada faixa: duração do contêiner sozinha pode esconder
    # áudio cortado ou cabeçalho de um vídeo truncado.
    packets = run([PROBE, "-protocol_whitelist", "file", "-v", "error", "-show_packets",
                   "-show_entries", "packet=stream_index,pts_time,duration_time", "-of", "csv=p=0", path])
    ends = {}
    for line in packets.splitlines():
        fields = line.split(",")
        if len(fields) < 3 or not fields[0].isdigit():
            continue
        idx, pts, span = fields[:3]
        if pts != "N/A":
            end = float(pts) + (0 if span == "N/A" else float(span))
            ends[int(idx)] = max(ends.get(int(idx), 0), end)
    for stream in streams:
        end = ends.get(stream["index"])
        require(end is not None and abs(end - (length if loop else duration)) <= TOL,
                f"Fim da faixa {stream['index']}: {end}s")
    run([FFMPEG, "-nostdin", "-v", "error", "-xerror", "-err_detect", "explode",
         "-protocol_whitelist", "file", "-i", path, "-map", "0:v", "-map", "0:a?", "-f", "null", "-"])
    result = {"duration_s": length, "streams": streams, "stream_end_s": ends, "decoded_to_eof": True}
    if aud:
        fingerprint = run([FFMPEG, "-nostdin", "-v", "error", "-protocol_whitelist", "file",
                           "-i", path, "-map", "0:a:0", "-c:a", "copy", "-f", "hash", "-hash", "sha256", "-"])
        match = re.fullmatch(r"SHA256=([a-f0-9]{64})", fingerprint.strip())
        require(match, "Fingerprint do fluxo de áudio indisponível")
        result["audio_payload_sha256"] = match[1]
    return result


def parse_vtt(path, limit, lang=None):
    blocks = re.split(r"\n[ \t]*\n", path.read_text(encoding="utf-8-sig").strip())
    header = blocks.pop(0).splitlines()
    require(header and header[0].rstrip() == "WEBVTT", "Cabeçalho WEBVTT ausente")
    for line in header:
        if lang and line.lower().startswith("language:"):
            require(line.partition(":")[2].strip().lower() == lang.lower(), "Language diverge do caminho")
    cues = []
    for block in blocks:
        lines = block.splitlines()
        if re.match(r"^(?:NOTE(?:\s|$)|STYLE$|REGION$)", lines[0]):
            continue
        i = 0 if "-->" in lines[0] else 1
        match = re.fullmatch(rf"({STAMP})\s+-->\s+({STAMP})(?:[ \t]+.*)?", lines[i])
        require(match, "Intervalo VTT inválido")
        start, end = map(seconds, match.groups())
        body = " ".join(lines[i+1:]).strip()
        require(body and start < end <= limit + .001 and (not cues or start >= cues[-1][1]-.001),
                f"Cue vazio, fora de ordem ou além do filme em {start:g}s")
        cues.append((start, end, body))
    require(cues, "VTT sem cues")
    return cues


def compare(old, new):
    old_by_sha = {}
    for key, row in old.items():
        old_by_sha.setdefault(row["sha256"], []).append(key)
    changes = []
    for key in sorted(old.keys() | new.keys()):
        before, after = old.get(key), new.get(key)
        status = ("ausente" if after is None else "adicionado" if before is None else
                  "idêntico" if before == after else "alterado")
        changes.append({"path": key, "estado": status, "v7": before, "v411": after,
                        "mesmos_bytes_em_v7": old_by_sha.get(after["sha256"], []) if after else []})
    return changes


def assignment(filename, name):
    text = (NEW / filename).read_text(encoding="utf-8-sig").strip()
    match = re.fullmatch(r"(?:window\.)?" + name + r"\s*=\s*(.+?)\s*;?", text, re.S)
    require(match, f"Dados literais de {filename} ilegíveis")
    return json.loads(match[1])


def chapters(film, old_data, target, log_lines):
    rows = assignment("scenes.js", "SCENES")[str(film)]
    previous = old_data["chapters"]
    require(len(rows) == len(previous)+1, "Quantidade de capítulos diverge da V7 + capítulo novo")
    for old, new in zip(previous, rows):
        require(old["key"] == new["key"] and 2*old["start"] == new["start"] and 2*old["end"] == new["end"],
                f"Capítulo divergente: {old['key']}")
    require(rows[-1]["start"] == target-52 and rows[-1]["end"] == target, "Capítulo adicional fora do intervalo")
    require(rows[0]["status"] == "[POSTO]", "Estatuto da abertura em scenes.js")
    for row in rows:
        m = re.fullmatch(r"rodada_v411_stdout\.txt\s*·\s*L(\d+)\s*·\s*(.+)", row["source"])
        require(m and 1 <= int(m[1]) <= len(log_lines) and m[2] in log_lines[int(m[1])-1],
                f"Fonte/linha sem correspondência no log: {row['key']}")
    return [{"key": r["key"], "title": r["title"], "start": r["start"], "end": r["end"],
             "source": r["source"]} for r in rows]


def norm(text):
    return " ".join(text.split())


def captions(path, lang, target, opening, embedded):
    cues = parse_vtt(path, target, lang)
    require(norm(cues[0][2]) == norm(opening[lang]) and "[POSTO]" in opening[lang],
            f"Abertura {lang} diverge do roteiro POSTO")
    require(len(cues) == len(embedded), "Quantidade de cues difere do player")
    for (start, end, body), entry in zip(cues, embedded):
        require(abs(start-entry["start"]) <= .0011 and abs(end-entry["end"]) <= .0011
                and norm(body) == norm(entry["translations"][lang]), "Cue difere dos dados usados no player")
    return {"count": len(cues), "first_s": cues[0][0], "last_s": cues[-1][1], "opening": cues[0][2]}


def report(q):
    lines = ["# QA da edição v411", "", f"**{q['status']}** · {q['utc']}", "",
             "Inventário da V7 delimitado pelo manifesto histórico e conferido contra os arquivos. "
             "O inventário da v411 percorre a pasta pública. O próprio manifesto fica fora do cálculo.",
             "", f"V7 medida: {len(q['baseline'])} arquivos, {sum(x['bytes'] for x in q['baseline'].values()):,} bytes.",
             f"v411 medida: {len(q['files'])} arquivos, {sum(x['bytes'] for x in q['files'].values()):,} bytes.",
             "", "## Fontes e filmes", ""]
    if q.get("source"):
        src = q["source"]
        lines += [f"[REAL] Selo {src['version']} de {src['timestamp']}, log com rc 0 e selftest aprovado. "
                  "Programa, selo e log coincidem byte a byte por SHA-256 e tamanho com as cópias da custódia.",
                  f"SHA-256 de um.py: \u0060{src['files']['um.py']['sha256']}\u0060.", ""]
    for film, row in q["films"].items():
        lines.append(f"- Filme {film} · V7 {row['old_s']:g} s · alvo {row['target_s']:g} s · "
                     f"{len(row.get('chapters') or [])} capítulos conferidos.")
    lines += ["", f"Legendas com texto e sincronização conferidos: {len(q['captions'])}/16. "
              f"Vídeos decodificados até o fim: {len(q['media'])}.",
              "São esperados 12 filmes codificados (MP4 1080p e 720p, WebM 1080p nas duas vozes) "
              "e dois loops WebM sem áudio, de 640×360 e 960×540, conforme picture.py. "
              "O teste compara as faixas das vozes e mede a duração até o último pacote, com tolerância de 0,10 s. "
              "A qualidade da locução requer escuta.",
              "", "## Comparação por caminho", ""]
    counts = Counter(c["estado"] for c in q["changes"])
    lines.append(" · ".join(f"{key}: {n}" for key, n in sorted(counts.items())) or "Sem comparação disponível.")
    lines += ["", "Durante a produção, «ausente» indica somente ausência nesta leitura. "
              "QA_V411.json contém os tamanhos e os dois hashes por caminho, inclusive coincidências sob outro nome.",
              "", "## Pendências e divergências", ""]
    lines += [f"- {key} — {value}" for key, value in q["issues"].items()] or ["Nenhuma."]
    lines += ["", "## Reexecução offline", "", "\u0060\u0060\u0060powershell", command(), "\u0060\u0060\u0060",
              "", "Código 0 emite o manifesto. Código 2 indica itens pendentes. Código 1 indica divergência ou falha de leitura. "
              "Uma execução incompleta conserva qualquer manifesto anterior. O estado vigente da auditoria consta deste relatório.", ""]
    return "\n".join(lines)


def command():
    return f'& "C:/Python314/python.exe" -B -X utf8 "{Path(__file__).resolve().as_posix()}"'


def main():
    q = {"utc": datetime.now(timezone.utc).isoformat(), "baseline": {}, "files": {}, "source": None,
         "films": {}, "captions": {}, "media": {}, "issues": {}, "changes": []}
    errors = []

    def check(label, operation):
        try:
            return operation()
        except FileNotFoundError as exc:
            q["issues"][label] = "PENDENTE · " + str(exc)
        except (OSError, ValueError, TypeError, IndexError, KeyError) as exc:
            q["issues"][label] = "DIVERGÊNCIA · " + str(exc)
            errors.append(label)
        return None

    def needed(key):
        if key not in snapshot:
            raise FileNotFoundError(key)
        return NEW / key

    def audit_media(key, duration, loop=False):
        p = needed(key)
        details = decode(p, probe(p), duration, loop)
        q["media"][key] = details
        return details

    def perform():
        nonlocal snapshot
        q["remux_formula_r2"] = remux_receipt()
        initial_manifest = measure(NEW / NAME) if (NEW / NAME).exists() else None
        snapshot, q["excluded"] = inventory()
        for key in snapshot:
            row = check(key, lambda: measure(NEW / key))
            if row:
                q["files"][key] = row
                if row["bytes"] == 0:
                    raise ValueError(f"Arquivo público vazio: {key}")
        q["source"] = check("fontes v411", source_check)
        q["anchors"] = check("excertos públicos", public_anchors)
        q["baseline"] = check("manifesto e bytes V7", baseline) or {}
        q["changes"] = compare(q["baseline"], q["files"])
        for key in ("index.html", "player.css", "player.js", "scenes.js", "captions.js"):
            check(key, lambda: needed(key))
        opening = check("roteiro POSTO", lambda: read(OPENING)["opening"])
        q["production_sources"] = {p.name: measure(p) for p in
                                   [AUDIT.parent/"picture.py", AUDIT.parent/"referencia.jpg", OPENING] if p.is_file()}
        if opening:
            require(len({opening[k] for k in LANGS}) == 4, "Aberturas não distinguem quatro idiomas")
        embedded = check("legendas do player", lambda: assignment("captions.js", "CAPTIONS"))
        log_lines = (SOURCES / "rodada_v411_stdout.txt").read_text(encoding="utf-8-sig").splitlines()
        expected_media = set()
        for film in (1, 2):
            prefix = f"render/filme{film}_"
            old_data = read(OLD / f"data/film{film}.json")
            old_video = probe(OLD / (prefix + "1080p.mp4"))
            old_s = float(next(s["duration"] for s in old_video["streams"] if s["codec_type"] == "video"))
            require(abs(old_s-old_data["total_seconds"]) <= TOL, f"Base de duração V7 do filme {film}")
            target = 2*old_s + 52
            row = q["films"][film] = {"old_s": old_s, "target_s": target}
            row["chapters"] = check(f"capítulos {film}", lambda: chapters(film, old_data, target, log_lines))
            subdir = f"subs/filme{film}"
            chapter_path = subdir + "/chapters.vtt"
            if chapter_path in snapshot and row["chapters"]:
                def chapter_track():
                    intervals = [(a, b) for a, b, _ in parse_vtt(NEW / chapter_path, target)]
                    require(intervals == [(x["start"], x["end"]) for x in row["chapters"]], "Tempos de capítulos divergentes")
                check(chapter_path, chapter_track)
            check(prefix+"poster.jpg", lambda: needed(prefix+"poster.jpg"))
            for voice in VOICES:
                for lang in LANGS:
                    key = f"{subdir}/sync-{voice}/{lang}.vtt"
                    def track():
                        p = needed(key)
                        if opening is None or embedded is None:
                            raise FileNotFoundError("roteiro POSTO ou captions.js")
                        q["captions"][key] = captions(p, lang, target, opening, embedded[str(film)][voice])
                    check(key, track)
                suffix = "" if voice == "en" else "_pt-BR"
                for resolution, ext in (("1080p", "mp4"), ("720p", "mp4"), ("1080p", "webm")):
                    key = f"{prefix}{resolution}{suffix}.{ext}"
                    expected_media.add(key)
                    check(key, lambda: audit_media(key, target))
            for variant in ("1080p.mp4", "720p.mp4", "1080p.webm"):
                size, ext = variant.split(".")
                en = q["media"].get(prefix+variant)
                pt = q["media"].get(f"{prefix}{size}_pt-BR.{ext}")
                if en and pt:
                    check(prefix+variant+" · vozes", lambda: require(
                        en["audio_payload_sha256"] != pt["audio_payload_sha256"], "As vozes têm áudio idêntico"))
        loop_base = probe(OLD/"render/filme1_loop_titulo.webm")
        loop_s = float(loop_base["format"]["duration"])
        for width, height in ((640, 360), (960, 540)):
            key = f"render/filme1_loop_titulo_{width}x{height}.webm"
            expected_media.add(key)
            def title_loop():
                item = audit_media(key, loop_s, True)
                video = item["streams"][0]
                require((video["width"], video["height"]) == (width, height), "Dimensão do loop")
                require(abs(item["duration_s"]-loop_s) <= TOL, "Duração do loop diverge da fonte V7")
            check(key, title_loop)
        extras = [k for k in snapshot if Path(k).suffix.lower() in {".mp4", ".webm"} and k not in expected_media]
        require(not extras, f"Mídias sem função identificada para decodificação: {extras}")
        require(inventory()[0] == snapshot, "Árvore pública mudou durante a leitura. Execute novamente após a produção.")
        require(initial_manifest == (measure(NEW / NAME) if (NEW / NAME).exists() else None),
                "Outro processo alterou o manifesto durante a auditoria")
        if not q["issues"]:
            require(remux_receipt() == q["remux_formula_r2"], "Marcador R2 mudou durante o QA")
            src = q["source"]
            manifest = {"schema": "tgl.public-delivery.v7", "version": "v411", "source": "v411",
                        "source_sha256": src["files"]["um.py"]["sha256"], "source_seal_timestamp": src["timestamp"],
                        "anchors_all_ok": bool(q["anchors"]), "anchors": len(q["anchors"]),
                        "sources": src["files"], "public_files": [{"path": k, **v} for k, v in q["files"].items()]}
            atomic(NEW / NAME, json_bytes(manifest))
            q["manifest"] = measure(NEW / NAME)

    snapshot = {}
    check("pacote", perform)
    rc = 1 if errors else 2 if q["issues"] else 0
    q["status"] = ("APROVADO", "DIVERGÊNCIA", "PENDENTE")[rc]
    atomic(AUDIT / "QA_V411.json", json_bytes(q))
    atomic(AUDIT / "MUDANCAS_GERENCIA.md", report(q).encode("utf-8"))
    print(q["status"], "·", len(q["files"]), "arquivos medidos ·", len(q["issues"]), "itens em aberto")
    return rc


if __name__ == "__main__":
    sys.exit(main())


