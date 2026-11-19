"""Encode and mux from a single set of chapter masters. Captions are selected by the offline player."""
import argparse,os,subprocess as sp
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
W=Path(__file__).parent
R=Path('C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/video_um')
PUB=R/'delivery_v411/render'
FF=R/'node_modules/@ffmpeg-installer/win32-x64/ffmpeg.exe'
def encode(film,lang,mode):
    folder=W/('picture_final' if lang=='pt-BR' else 'picture_en')
    master=folder/f'f{film}_1080.mp4'
    wave=W/f'som/f{film}_{lang}.wav'
    def job(output,args):
        stage=folder/('encode_'+output.name)
        with (folder/(output.name+'.log')).open('wb') as log:
            sp.run([str(FF),'-hide_banner','-nostdin','-loglevel','error','-y',*map(str,args),str(stage)],check=True,stdout=log,stderr=sp.STDOUT)
        stage.replace(output)
        print(output,flush=True)
    if mode=='encode':
        job(folder/f'f{film}_720.mp4',['-threads','3','-i',master,'-an','-vf','scale=1280:720','-c:v','libx264','-preset','veryfast','-crf','22','-threads','4'])
        job(folder/f'f{film}_1080.webm',['-threads','3','-i',master,'-an','-c:v','libvpx-vp9','-deadline','realtime','-cpu-used','8','-row-mt','1','-tile-columns','2','-threads','6','-g','96','-b:v','950k','-crf','38'])
    else:
        for size,ext in [('1080','mp4'),('720','mp4'),('1080','webm')]:
            if mode in ('mp4','webm') and ext!=mode: continue
            suffix='' if lang=='en' else '_pt-BR'
            output=PUB/f'filme{film}_{size}p{suffix}.{ext}'
            opts=['-threads','2','-i',folder/f'f{film}_{size}.{ext}','-i',wave,'-map','0:v:0','-map','1:a:0','-c:v','copy','-metadata:s:a:0','language='+('eng' if lang=='en' else 'por'),'-metadata','title='+f'TGL v411 | Film {film} | {lang}']
            if ext=='mp4':opts+=['-c:a','aac','-b:a','128k','-movflags','+faststart']
            else:opts+=['-c:a','libopus','-b:a','80k']
            job(output,opts)
if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('mode',choices=['encode','mux'])
    arg.add_argument('lang',choices=['pt-BR','en'])
    arg.add_argument('film',type=int,nargs='*')
    params=arg.parse_args()
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(lambda i:encode(i,params.lang,params.mode),params.film or [1,2]))

