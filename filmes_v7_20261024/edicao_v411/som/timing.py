"""Inspect edit density without writing media."""
from edit import CUT, LOCAL, LINES, EPILOGUE, measure, new_audio
for lang in LOCAL:
    lengths = {key:len(new_audio(key,lang))/96000 for key in LINES}
    for f, plan in CUT.items():
        timeline, starts, ends=measure(f)
        bins=list(zip(starts+[ends[-1]],ends+[ends[-1]+26000]))
        for n,(keys,(start,end)) in enumerate(zip(plan+[EPILOGUE],bins),1):
            cues=[c for c in timeline["cues"][lang] if c["scene"]==n]
            total=sum(lengths[k] if isinstance(k,str) else cues[k]["end"]-cues[k]["start"] for k in keys)
            print(lang,f,n,round(2*(end-start)/1000-total,1),'seconds free')

