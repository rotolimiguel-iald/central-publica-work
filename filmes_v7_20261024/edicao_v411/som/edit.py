"""Local v411 narration edit. Run prepare, speak.ps1 jobs.json, then assemble and verify."""
import array
import hashlib
import json
import re
import subprocess
import sys
import wave
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIDEO = Path("C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/video_um")
BASE = VIDEO / "delivery_v7"
PUBLIC = VIDEO / "delivery_v411"
NOS = VIDEO.parent / "Nós"
PROBE = Path("C:/IALD/projetos_pyhton/IALD/vendor/ffmpeg/ffprobe.exe")
FF = VIDEO / "node_modules/@ffmpeg-installer/win32-x64/ffmpeg.exe"
LANGS = ("pt-BR", "en", "fr", "zh-Hans")
LOCAL = {"pt-BR": "Microsoft Daniel", "en": "Microsoft David"}
LINES = json.loads((HERE / "lines.json").read_text(encoding="utf8"))
RATE = 48000
# Each pair of integers selects the original first and second cue in that chapter.
CUT = {
    1: [
        ["opening", "identity", 1], [0, "half", 1], ["beta", "radical", "mirror", 1],
        [0, "hyber", 1, "singular"], [0, "center", 1], [0, "loop", "torsion", 1],
        [0, "horizon", 1], ["ladder1", 1, "power"],
        ["older", 0, 1, "stress", "zero"],
    ],
    2: [
        ["opening", "identity", 1], [0, "half", 1], ["beta", "radical", "mirror", 1, "hyber"],
        [0, "center", 1, "singular"], [0, "sheet", 1], [0, "loop", "torsion", 1],
        [0, "throat", 1], [0, "spin", 1], [0, "horizon", "ladder2", "power"],
        ["older", 0, 1, "stress", "zero"],
    ],
}
EPILOGUE = ["ep1", "ep2", "ep3", "epStress", "ep4"]
NUMBERS = {
    "en": {"411": "four eleven", "12,308": "twelve thousand three hundred and eight",
           "6.11": "six point one one", "0.61": "zero point six one", "4.38": "four point three eight",
           "0.81": "zero point eight one", "0.0931": "zero point zero nine three one"},
    "pt-BR": {"411": "quatrocentos e onze", "12.308": "doze mil trezentas e oito",
              "6,11": "seis vírgula onze", "0,61": "zero vírgula sessenta e um",
              "4,38": "quatro vírgula trinta e oito", "0,81": "zero vírgula oitenta e um",
              "4,5": "quatro vírgula cinco", "0,0931": "zero vírgula zero nove três um"},
}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def measure(film):
    timeline = load_json(BASE / f"data/film{film}_narration_timeline.json")
    segments = timeline["segments"]
    starts = [int(round(s["start"] * 1000)) for s in segments]
    ends = [int(round(s["end"] * 1000)) for s in segments]
    chapters = (BASE / f"subs/filme{film}/chapters.vtt").read_text(encoding="utf-8-sig")
    pairs = re.findall(r"([\d:.]+) --> ([\d:.]+)", chapters)
    assert pairs == [(timestamp(s), timestamp(e)) for s, e in zip(starts, ends)]
    assert starts[0] == 0 and ends[:-1] == starts[1:] and len(segments) == len(CUT[film])
    for suffix in ["", "_pt-BR"]:
        path = BASE / f"render/filme{film}_1080p{suffix}.mp4"
        output = subprocess.check_output([PROBE, "-v", "error", "-show_format", "-show_chapters",
                                          "-of", "json", path], encoding="utf8")
        info = json.loads(output)
        assert Decimal(info["format"]["duration"]) * 1000 == ends[-1]
        if info.get("chapters"):
            assert [round(float(c["start_time"])*1000) for c in info["chapters"]] == starts
    assert ends[-1] == round(timeline["total_seconds"] * 1000)
    return timeline, starts, ends


def timestamp(ms):
    seconds, milli = divmod(ms, 1000)
    minutes, sec = divmod(seconds, 60)
    hour, minute = divmod(minutes, 60)
    return f"{hour:02}:{minute:02}:{sec:02}.{milli:03}"


def prepare():
    for film in CUT:
        _, starts, ends = measure(film)
        print("film", film, "chapters and epilogue (ms)", [s*2 for s in starts + ends[-1:]])
    jobs = []
    for lang, voice in LOCAL.items():
        for name, translations in LINES.items():
            words = translations[lang].removeprefix("[POSTO] ")
            for old, new in NUMBERS[lang].items():
                words = words.replace(old, new)
            # The written status is conveyed in speech by 'o observador põe' / 'the observer places'.
            target = HERE / "clips" / f"{name}_{lang}.wav"
            target.parent.mkdir(exist_ok=True)
            rate = 1.01
            if name in ("beta", "radical") and lang == "pt-BR":
                rate = 1.15
            if name in EPILOGUE:
                rate = 1.34 if lang == "pt-BR" else 1.14
            elif name in ("zero", "older", "stress"):
                rate = 1.14
            jobs.append(dict(voice=voice, rate=rate,
                             text=words, file=str(target)))
    (HERE / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf8")


def pcm(path, start=0, count=None):
    with wave.open(str(path), "rb") as audio:
        assert (audio.getnchannels(), audio.getsampwidth(), audio.getframerate()) == (1, 2, RATE)
        audio.setpos(start)
        return audio.readframes(audio.getnframes() if count is None else count)


def new_audio(name, lang):
    path = HERE / "clips" / f"{name}_{lang}.wav"
    result = subprocess.check_output([FF, "-nostdin", "-v", "error", "-i", path,
                                      "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(RATE),
                                      "-ac", "1", "-f", "s16le", "-"])
    samples = array.array("h", result)
    first = next(i for i, v in enumerate(samples) if abs(v) > 60)
    tail = next(i for i, v in enumerate(reversed(samples)) if abs(v) > 60)
    return samples[max(0,first-1440):len(samples)-max(0,tail-3600)].tobytes()


def write_file(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    stage = path.with_suffix(path.suffix + ".tmp")
    stage.write_bytes(data)
    assert stage.stat().st_size == len(data)
    stage.replace(path)


def render(film, lang, timeline, starts, ends, clips):
    original = BASE / f"audio/film{film}/{lang}.wav"
    rows = []
    total = ends[-1]*2 + 52000
    master = bytearray(total*96)
    chapters = list(zip(CUT[film], [2*s for s in starts], [2*e for e in ends]))
    chapters.append((EPILOGUE, ends[-1]*2, total))
    preserved = 0
    for chapter, (plan, start, end) in enumerate(chapters, 1):
        original_rows = [r for r in timeline["cues"][lang] if r["scene"] == chapter]
        pieces = []
        for key in plan:
            if isinstance(key, int):
                row = original_rows[key]
                begin, finish = [round(row[field]*RATE) for field in ("start","end")]
                speech = pcm(original, begin, finish-begin)
                assert len(speech) == 2*(finish-begin)
                translations = row["translations"]
                preserved += 1
            else:
                speech, translations = clips[(key,lang)], LINES[key]
            pieces.append((speech, translations))
        # Round slots up to whole milliseconds so the public cue covers the final sample.
        lengths = [(len(buf)+95)//96 for buf, _ in pieces]
        free = end-start-sum(lengths)
        if free < 240 + 160*(len(plan)-1):
            raise ValueError(f"film {film} {lang} chapter {chapter}: available silence {free} ms, {lengths}")
        edge = min(650, free//(len(plan)+1))
        pos = start+edge
        for i, ((buf, translations), length) in enumerate(zip(pieces,lengths)):
            master[pos*96:pos*96+len(buf)] = buf
            rows.append(dict(start=pos/1000, end=(pos+length)/1000, translations=translations))
            pos += length + (free-2*edge)//(len(plan)-1)
    print(f"film {film} {lang}: {total/1000}s, {preserved} retained, {len(rows)} cues")
    return master, rows


def subtitle(rows, lang):
    blocks = ["WEBVTT"]
    for n,row in enumerate(rows,1):
        s,e = [timestamp(round(row[k]*1000)) for k in ("start","end")]
        blocks.append(f"{n}\n{s} --> {e}\n{row['translations'][lang]}")
    return ("\n\n".join(blocks)+"\n").encode("utf8")


def assemble():
    clips = {(name,lang):new_audio(name,lang) for name in LINES for lang in LOCAL}
    captions = {}
    staged = []
    for film in CUT:
        timeline, starts, ends = measure(film)
        captions[film] = {}
        for lang in LOCAL:
            master, rows = render(film,lang,timeline,starts,ends,clips)
            target = HERE / f"f{film}_{lang}.wav"
            stage = target.with_suffix(".stage.wav")
            with wave.open(str(stage),"wb") as out:
                out.setparams((1,2,RATE,0,"NONE","not compressed"))
                out.writeframes(master)
            staged.append((stage,target))
            captions[film][lang] = rows
    for stage,target in staged:
        stage.replace(target)
    for film, tracks in captions.items():
        for voice,rows in tracks.items():
            for lang in LANGS:
                write_file(PUBLIC / f"subs/filme{film}/sync-{voice}/{lang}.vtt",subtitle(rows,lang))
    js = "window.CAPTIONS=" + json.dumps(captions, ensure_ascii=False, separators=(",",":")) + ";\n"
    write_file(PUBLIC / "captions.js", js.encode("utf8"))
    verify(clips)


def verify(clips=None):
    if clips is None:
        clips = {(name,lang):new_audio(name,lang) for name in LINES for lang in LOCAL}
    js = (PUBLIC / "captions.js").read_text(encoding="utf8")
    assert js.startswith("window.CAPTIONS=") and js.endswith(";\n")
    tracks = json.loads(js[len("window.CAPTIONS="):-2])
    for film in CUT:
        timeline,starts,ends = measure(film)
        for lang in LOCAL:
            rows = tracks[str(film)][lang]
            pos = 0
            with wave.open(str(HERE / f"f{film}_{lang}.wav"),"rb") as wav:
                assert wav.getparams()[:3] == (1,2,RATE)
                assert wav.getnframes() == (2*ends[-1]+52000)*48
                for index,(plan,left,right) in enumerate(zip(CUT[film]+[EPILOGUE],
                        [s*2 for s in starts+[ends[-1]]], [e*2 for e in ends]+[2*ends[-1]+52000]),1):
                    original_rows = [c for c in timeline["cues"][lang] if c["scene"]==index]
                    for key in plan:
                        row=rows[pos]
                        s,e=[round(row[k]*1000) for k in ("start","end")]
                        assert left<=s<e<=right and (pos==0 or rows[pos-1]["end"]<=row["start"])
                        assert set(row["translations"])==set(LANGS)
                        wav.setpos(s*48)
                        buf=wav.readframes((e-s)*48)
                        assert any(buf)
                        if isinstance(key,int):
                            cue=original_rows[key]
                            a,b=[round(cue[k]*RATE) for k in ("start","end")]
                            old=pcm(BASE/f"audio/film{film}/{lang}.wav",a,b-a)
                            assert buf[:len(old)]==old and row["translations"]==cue["translations"]
                        else:
                            expected = clips[(key,lang)]
                            assert buf[:len(expected)] == expected and row["translations"]==LINES[key]
                        pos+=1
            assert pos==len(rows)
            for sublang in LANGS:
                assert (PUBLIC/f"subs/filme{film}/sync-{lang}/{sublang}.vtt").read_bytes()==subtitle(rows,sublang)
            print("verified",film,lang,len(rows),rows[-1]["end"])


if __name__ == "__main__":
    {"prepare":prepare,"assemble":assemble,"verify":verify}[sys.argv[1]]()

