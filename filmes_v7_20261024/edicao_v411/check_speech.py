"""ASR limitado aos filmes públicos; usa somente o modelo de transcrição local."""
import sys,os,json,subprocess
from pathlib import Path
W=Path(__file__).parent
V=W.parent/'voice_test'
sys.path.insert(0,str(V))
import offline_preview as asr
import torch
torch.set_num_threads(5)
torch.set_num_interop_threads(1)
model_root=next(x['path'] for x in json.loads((V/'MODEL_DOWNLOADS.json').read_bytes())['models'] if x['repo']=='openai/whisper-small')
model=asr.make_asr(model_root)
R=Path('C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/video_um')
P=R/'delivery_v411'
data=json.loads((P/'captions.js').read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
results={}
for lang,spoken,suf in [('pt-BR','portuguese','_pt-BR'),('en','english','')]:
    arr=data['1'][lang]
    for lab,c in [('opening',arr[0]),('coupling',next(row for row in arr if 'estrutura fina' in row['translations']['pt-BR']))]:
        wav=W/'auditoria'/f'asr_{lang}_{lab}.wav'
        audio=P/f'render/filme1_1080p{suf}.mp4'
        subprocess.run([str(R/'node_modules/@ffmpeg-installer/win32-x64/ffmpeg.exe'),'-loglevel','error','-y','-ss',str(c['start']),'-i',str(audio),'-t',str(c['end']-c['start']),'-vn','-ar','16000','-ac','1',str(wav)],check=True)
        item=asr.transcribe(model,wav,spoken)
        results[lang+'_'+lab]={'expected':c['translations'][lang],'asr':item['text'],'start':c['start'],'end':c['end']}
        print(lang,lab,item['text'],flush=True)
(W/'auditoria/ASR_CLIPS.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')

