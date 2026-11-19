from concurrent.futures import ThreadPoolExecutor
import picture as p,encode
if __name__=='__main__':
    lang='en' if p.EN else 'pt-BR'
    for f in (1,2):
        with ThreadPoolExecutor(2) as pool:
            tasks=[(f,i,s) for i,s in enumerate(p.scenes[f]) if s['key'] in ('transport','gravity','throat','spin')]
            list(pool.map(lambda task:p.make_scene(task,True),tasks))
        p.assemble(f)
        encode.encode(f,lang,'encode')
    if not p.EN:p.loops()

