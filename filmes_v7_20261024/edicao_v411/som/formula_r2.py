"""Render the two revised cues offline and issue a remux receipt only after verification."""
import base64
import hashlib
import json
import subprocess
import tempfile
import wave
from datetime import datetime, timezone
from pathlib import Path

import edit

TERMS = {
    "pt-BR": ("constante da estrutura fina", "radical entrópico", "raiz quadrada do número de Euler", "taxa de acoplamento beta TGL"),
    "en": ("fine-structure constant", "entropic factor", "square root of Euler’s number", "TGL coupling rate, beta TGL"),
    "fr": ("constante de structure fine", "facteur entropique", "racine carrée du nombre d’Euler", "taux de couplage TGL, bêta TGL"),
    "zh-Hans": ("精细结构常数", "熵因子", "欧拉数的平方根", "TGL 耦合率，即 beta TGL"),
}
KEYS = ("beta", "radical")
RECEIPT = edit.HERE / "FORMULA_R2.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_hash(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def check_words(text, key, language):
    terms = TERMS[language]
    expected = (*terms, "CODATA 2018") if key == "beta" else (terms[-1],)
    for term in expected:
        if term.casefold() not in text.casefold():
            raise ValueError(f"Missing {term!r} in {language} {key}")


def snapshot(path, start_ms, end_ms):
    with wave.open(str(path), "rb") as reader:
        left = digest(reader.readframes(start_ms*48))
        reader.setpos(end_ms*48)
        right = digest(reader.readframes(reader.getnframes()-reader.tell()))
    return dict(sha256=file_hash(path), outside_chapter_pcm_sha256=[left,right])


def synthesize():
    edit.prepare()
    jobs = [job for job in edit.load_json(edit.HERE / "jobs.json")
            if Path(job["file"]).stem.split("_")[0] in KEYS]
    assert len(jobs) == 4
    with tempfile.TemporaryDirectory(dir=edit.HERE) as folder:
        batch = Path(folder) / "input.json"
        batch.write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf8")
        result = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-ExecutionPolicy",
                                 "Bypass", "-File", edit.HERE / "speak.ps1", str(batch), "-TraceInputs"],
                                stdout=subprocess.PIPE, check=True)
    trace = {}
    for line in result.stdout.splitlines():
        if not line.startswith(b"WINRT|"):
            continue
        _, filename, voice, payload, sha = line.decode("ascii").split("|")
        key, lang = Path(filename).stem.split("_")
        words = base64.b64decode(payload,validate=True).decode("utf8")
        check_words(words,key,lang)
        assert words == edit.LINES[key][lang] and voice == edit.LOCAL[lang]
        assert sha == file_hash(edit.HERE / "clips" / filename)
        trace[filename] = {"spoken_text":words,"voice":voice,"clip_sha256":sha}
    assert set(trace) == {Path(job["file"]).name for job in jobs}
    return trace


def main():
    if RECEIPT.exists():
        raise FileExistsError("FORMULA_R2 already issued; compare hashes before rerunning.")
    snapshots = {}
    for film in edit.CUT:
        _, starts, ends = edit.measure(film)
        for lang in edit.LOCAL:
            path = edit.HERE / f"f{film}_{lang}.wav"
            snapshots[(film,lang)] = snapshot(path,2*starts[2],2*ends[2])
    inputs = synthesize()
    edit.assemble()
    js_path = edit.PUBLIC / "captions.js"
    tracks = json.loads(js_path.read_text(encoding="utf8").removeprefix("window.CAPTIONS=").removesuffix(";\n"))
    public = {str(js_path): file_hash(js_path)}
    masters = {}
    for (film,lang), old in snapshots.items():
        path = edit.HERE / f"f{film}_{lang}.wav"
        _,starts,ends = edit.measure(film)
        final = snapshot(path,2*starts[2],2*ends[2])
        assert final["sha256"] != old["sha256"]
        assert final["outside_chapter_pcm_sha256"] == old["outside_chapter_pcm_sha256"]
        matches = {}
        rows = tracks[str(film)][lang]
        for key in KEYS:
            row, = [r for r in rows if r["translations"] == edit.LINES[key]]
            raw = edit.new_audio(key,lang)
            assert raw == edit.pcm(path,round(row["start"]*48000),len(raw)//2)
            for sublang, words in row["translations"].items():
                check_words(words,key,sublang)
                sub = edit.PUBLIC / f"subs/filme{film}/sync-{lang}/{sublang}.vtt"
                data = sub.read_bytes()
                assert data == edit.subtitle(rows,sublang)
                public[str(sub)] = digest(data)
            matches[key] = dict(start=row["start"],end=row["end"],frames=len(raw)//2,
                                pcm_sha256=digest(raw),source_clip=f"{key}_{lang}.wav")
        with wave.open(str(path),"rb") as audio:
            duration = audio.getnframes()/audio.getframerate()
        masters[path.name] = {**final,"path":str(path),"superseded_sha256":old["sha256"],
                              "duration_s":duration,"cue_pcm_matches":matches}
    assert len(public)==17 and len(masters)==4
    sources = [edit.NOS / "rodada_v411_stdout.txt", edit.NOS / "HANDOFF_v411_CUSTODIA.md",
               *(edit.BASE / f"data/film{film}_narration_timeline.json" for film in edit.CUT)]
    receipt = dict(status="VERIFIED_FOR_REMUX", completed_utc=datetime.now(timezone.utc).isoformat(),
                   chapter=3, matched_terms=TERMS, translations={k:edit.LINES[k] for k in KEYS},
                   primary_sources={str(p):file_hash(p) for p in sources},
                   winrt_calls=inputs, masters=masters, public_sha256=public,
                   verification="Local WinRT input logged at invocation, normalized PCM compared in each final WAV, VTT cue times and text compared to captions.js. PCM outside chapter 3 matches previous master.",
                   remux_performed=False)
    edit.write_file(RECEIPT,(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n").encode("utf8"))
    for name, item in masters.items():
        print(name,item["duration_s"],item["sha256"])


if __name__ == "__main__":
    main()

