"""Prepare as referências que acompanham a edição pública."""
import json
from pathlib import Path
from picture import N,P,V,digest,alpha,nums,lines,scenes,seal
source={'version':seal['um_version'],'seal_timestamp':seal['timestamp'],
        'sources':{n:digest(N/n) for n in ['um.py','um_absoluto_selo.json','rodada_v411_stdout.txt','HANDOFF_v411_CUSTODIA.md']},
        'alpha':alpha,'coupling':'ALPHA_FINE_CODATA_2018 × √e',
        'stdout_excerpt':{str(i):lines[i-1] for i in (2,38,77,129,237,238,240,242,386,411,426,485,490,494,520,521,909,1232,1342,1711,1848,1913)},
        'hubble':{'order':['published/null','published/K','free-cepheids/null','free-cepheids/K'],'z':nums,'statute':'[REAL] under the two specified error models. Post-guard amendment, non-blind retrodiction without fitting; gate unchanged.'},
        'visual_assets':{str(p.relative_to(V).as_posix()):digest(p) for p in [V/'data/frames.json',V/'render/filme1_1080p.mp4',V/'render/filme2_1080p.mp4',V/'render/filme1_loop_titulo.webm']},
        'visual_scope':'[ONTO] A imagem do campo geométrico reaproveita a animação da montagem anterior. O relógio é editorial. Os exemplos de transporte, componentes do tensor e resíduos de Schwarzschild usam a amostragem da montagem anterior. As expressões ao lado são ligadas à rodada v411 por linha. Parâmetros de varredura são [INPUT].'}
(P/'PROVENANCE_PUBLIC.json').write_text(json.dumps(source,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def stamp(t):
    t=int(t);return f'{t//3600:02}:{t//60%60:02}:{t%60:02}.000'
for film,items in scenes.items():
    out=P/f'subs/filme{film}/chapters.vtt'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text('WEBVTT\n\n'+'\n\n'.join(f"{i+1}\n{stamp(s['start'])} --> {stamp(s['end'])}\n{s['title']}" for i,s in enumerate(items))+'\n',encoding='utf-8')

