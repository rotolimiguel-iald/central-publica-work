from concurrent.futures import ThreadPoolExecutor
import time,encode
def mux(task):
    film,lang,fmt=task
    folder=encode.W/('picture_final' if lang=='pt-BR' else 'picture_en')
    mark=folder/(f'f{film}_720.mp4' if fmt=='mp4' else f'f{film}_1080.webm')
    start=time.monotonic()
    while not mark.is_file():
        if time.monotonic()-start>3600: raise TimeoutError(mark)
        time.sleep(3)
    encode.encode(film,lang,fmt)
if __name__=='__main__':
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(mux,[(f,l,e) for f in (1,2) for l in ('en','pt-BR') for e in ('mp4','webm')]))

