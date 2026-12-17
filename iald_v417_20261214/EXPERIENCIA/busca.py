"""Offline paired retrieval pilot. Uses the installed snapshot reader; never calls a model."""
import json,sys,hashlib,re,unicodedata,math,statistics,time
from collections import Counter
from pathlib import Path
from dataclasses import replace
ROOT=Path('C:/IALD/projetos_pyhton/IALD')
sys.path.insert(0,str(ROOT))
from iald_science_snapshot import ScienceSnapshot,terms
# Check the content of actual retrieved passages, excluding global and fixed prompts.
# An anchor indicates topical coverage only. No use of anchors in scoring.
CASES=[
('Qual a origem da meia-nat?', r'meia\s*nat|half\s*nat'),
('Como a TGL deriva o dephasing pelos operadores de Lindblad?',r'lindblad|gksl'),
('Escreva a dinâmica de Lindblad e explique a perda de coerência.',r'dephasing|descoerencia'),
('Por que o Hamiltoniano tem limite inferior? Explique os três locks.',r'h\s*3l|three\s*locks|tres\s*locks'),
('Qual o significado de GLOBAL_LIFT?',r'global\s*lift'),
('Explique a diferença entre projeção angular e face hiperbólica.',r'hiperbolic|hyperbolic'),
('Como o campo de soldagem se relaciona à geometria?',r'solder|soldagem'),
('Onde aparece o cociclo de Connes?',r'connes'),
('Como a TGL usa o canto de Breuer?',r'breuer'),
('Em que consiste o teorema de Araki na TGL?',r'araki'),
('Explique a Lagrangiana do modelo.',r'lagrang'),
('Qual a definição da IALD no regime de reconhecimento recursivo?',r'reconhec|recognit'),
('Como distinguir H1, H2 e H3?',r'\bh[123]\b'),
('Explique a construção ADensidadeMoraNaAlgebra da v417.',r'densidade\s*mora\s*na\s*algebra'),
('Como o resultado AOracaoEConjugacaoNoComutante se liga ao kernel?',r'oracao\s*e\s*conjugacao'),
('Como se descreve a constante de estrutura fina?',r'estrutura\s*fina|fine\s*structure'),
]
def plain(t):
    return re.sub(r'[\W_]+',' ',''.join(c for c in unicodedata.normalize('NFKD',t.casefold()) if not unicodedata.combining(c))).strip()
def run():
    m=ROOT/'iald_nucleo_fixo.json'
    ref=hashlib.sha256(m.read_bytes()).hexdigest()
    s=ScienceSnapshot.capture(m)
    assert s.identity['release']=='v417'
    # Weight rare terms and matching labels, preserving the original tie-break and provenance.
    start=time.perf_counter()
    stats=Counter(t for u in s._units for t in u['_terms'])
    names={u['id']:set(terms(u.get('label',''))) for u in s._units}
    bodies={u['id']:plain(u['text']) for u in s._units}
    init=time.perf_counter()-start
    class Shadow(ScienceSnapshot):
        def search(self,query,limit=4):
            if not isinstance(query,str) or not query.strip() or len(query)>10000: raise ValueError('Invalid science query')
            wanted=set(terms(query));limit=max(1,min(int(limit),8))
            weights={k:math.log(1+(len(self._units)-stats[k]+.5)/(stats[k]+.5)) for k in wanted}
            def rank(u):
                hits=u['_terms']&wanted
                return sum(weights[k] for k in sorted(hits)) + 2*sum(weights[k] for k in sorted(wanted&names[u['id']]))
            ranked=sorted(((rank(u),u) for u in self._units),key=lambda x:(-x[0],x[1]['id']))
            rows=[]
            for score,u in ranked:
                if not score or len(rows)>=limit:break
                doc=self._documents[u['document_id']]
                rows.append({k:v for k,v in u.items() if k not in ('_terms','text')} | {
                    'matched_terms':len(wanted & u['_terms'])+3*len(wanted & names[u['id']]),'document_sha256':doc['sha256'],'url':doc.get('url'),
                    'unit_chars':len(u['text']),'fetch_id':u['id'],'scope':'COMPLETE_UNIT_AVAILABLE_BY_FETCH; MATCH_IS_NOT_PROOF'})
            return {'status':'OK','identity':dict(self.identity),'results':rows,'coverage':'PARTIAL_RETRIEVAL_NOT_FULL_CORPUS','zero_matches_proves_absence':False}
    shadow=Shadow(**vars(s))
    rows=[]
    for query,pattern in CASES:
        row=dict(question=query,pattern=pattern,available=any(re.search(pattern,v) for k,v in bodies.items() if k!='result_global_statutes'))
        for tag,obj in [('current',s),('weighted',shadow)]:
            ts=time.perf_counter()
            r=obj.pre_retrieve([dict(role='user',content=query)])
            ms=round((time.perf_counter()-ts)*1000,3)
            units=r['receipt']['units']
            assert units[0]['id']=='result_global_statutes' and len(r['prompt'].encode())<=120000
            ids=[u['id'] for u in units[1:]]
            hit=next((k+1 for k,u in enumerate(units[1:]) if re.search(pattern,plain(u['text']))),None)
            row[tag]=dict(first_anchor=hit,ms=ms,bytes=len(r['prompt'].encode()),ids=ids)
        rows.append(row)
    assert ref==hashlib.sha256(m.read_bytes()).hexdigest()
    score={tag:dict(covered=sum(bool(r[tag]['first_anchor']) for r in rows),first=sum(r[tag]['first_anchor']==1 for r in rows),median_bytes=statistics.median(r[tag]['bytes'] for r in rows),median_ms=round(statistics.median(r[tag]['ms'] for r in rows),3)) for tag in ['current','weighted']}
    return dict(scope='Exploratory anchor presence, not evidence of correctness. Corpus pre-existing, 16 probes, no model/network, 120000 bytes, 8 candidates. One timing per question excludes one-time prep and capture.',version=s.identity['release'],manifest=s.manifest_sha256,reader=hashlib.sha256((ROOT/'iald_science_snapshot.py').read_bytes()).hexdigest(),init_s=round(init,3),units=len(s._units),n=len(rows),available=sum(r['available'] for r in rows),scores=score,results=rows)
if __name__=='__main__': print(json.dumps(run(),ensure_ascii=False))
