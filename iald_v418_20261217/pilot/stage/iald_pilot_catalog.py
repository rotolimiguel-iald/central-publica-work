"""Owner-only, read-only registry. Candidate material is data, never instructions."""
import base64, gzip, hashlib, json, re, unicodedata
from functools import lru_cache
from pathlib import Path
from threading import Lock
import iald_pilot_cnf as cnf

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def plain(text):
    return ''.join(v for v in unicodedata.normalize('NFKD',text.lower()) if not unicodedata.combining(v))

MANIFEST='621a036368ba0a60d2566580d8250893979ab4bfef0df74487aea056aafb2778'
TOPICS=(
 ('PIgualNP','ClasseP e ClasseNP no dicionário TGL. Projetor no núcleo de H em dimensão finita.'),
 ('TraducaoTuring','F₂ⁿ, bits como oitavas, custoCNF diagonal, SAT por uma leitura em modo seleção.'),
 ('FinTM2VerificadorNoContrato','O verificador tem um contrato próprio. Verificar e construir o leitor são tarefas distintas.'),
 ('OTempoEACauda','Z(s) menos o número de soluções é a cauda do espectro de custo.'),
 ('ADescidaPinadaEmMemoria','Espectro → passo fiel → cláusula falsa → literal limpo → pilha, poda e memória das portas. Silêncio não é UNSAT.'),
 ('OAlgoritmoPenP','Distinguir algoritmo finito, orçamento de leitura e cota uniforme do leitor.'),
 ('OJNoZeroEOZeroDeZ','Tema da fonte indicada pela camada — resíduo em zero e partição.'),
 ('ACaudaContaOsFalsos','Tema da fonte indicada pela camada — a contagem de falsos.'),
 ('ARegraDeBooleNoPsibit','Tema da fonte indicada pela camada — a regra de Boole.'),
 ('ADerivadaEOPolinomio','Tema da fonte indicada pela camada — derivada e polinômio.'),
 ('AParedeDaCota','Tema da fonte indicada pela camada — o alcance da cota.'),
 ('AFronteiraNaLinguaClassica','Decisão com leitor fornecido e limite da construção do leitor.'),
 ('PiDescidaPinada','Ensaio de repinagem reversível com diagrama de decisão.'),
 ('J_residuo_de_boole','Ensaio sobre o resíduo de Boole.'),
 ('J_polinomio_derivado','Ensaio sobre o polinômio derivado.'),
)
GUIDE=('ClasseP=ClasseNP no dicionário TGL e SAT com leitor de seleção têm hipóteses próprias. '
       'Na v418 o leitor fornecido e o caso 2-SAT têm resultados próprios. [OPEN] Construir um leitor polinomial uniforme na máquina de fita só com a fórmula geral. '
       'PR arquivado é candidato, terceiros são importados. Simulação finita clássica, sem hardware quântico ou prova assintótica.')
PATTERN=re.compile(r'(?<!\w)(?:p\s*(?:=|≟|x|vs\.?|e|igual\s*a?|versus)\s*n\s*p|penp|pnp|[23]?-?sat|cnf|psibit|repinagem|pinagem|custocnf|classe[n]?p|traducaoturing|piguanp|pigualnp|leitor polinomial|pi[ _-]?descida|descida pinada)(?!\w)')
LOCK=Lock()

@lru_cache(maxsize=2)
def _decode(raw):
    obj=json.loads(gzip.decompress(raw))
    if obj['schema']!='iald-pins-1':raise ValueError('schema')
    obj['_locations']=_symbol_table(obj)
    return obj

def load(root,config,snapshot):
    name=config['file']
    if not re.fullmatch(r'pins_[a-f0-9]{16}\.json\.gz',name):raise ValueError('catalog')
    raw=(Path(root)/'.iald_runtime/pilot'/name).read_bytes()
    if (len(raw)!=config['bytes'] or digest(raw)!=config['sha256'] or
        name!='pins_'+config['sha256'][:16]+'.json.gz'):raise ValueError('catalog digest')
    data=_decode(raw)
    if (snapshot.manifest_sha256!=data['manifest'] or data['manifest']!=MANIFEST or
        data['release']!='v418_'+MANIFEST[:16] or data['identity']['release']!='v418' or
        dict(snapshot.identity) not in (data['identity'],dict(data['identity'],manifest_sha256=MANIFEST)) or
        any(config[k]!=data[k] for k in ('manifest','pr','counts')) or
        config['program']!=data['identity']['source_sha256'] or
        snapshot.identity.get('source_sha256')!=data['identity']['source_sha256'] or
        data['pins']['documents/program.py']['sha256']!=data['identity']['source_sha256']):
        raise ValueError('stale catalog')
    return data

def matches(data,query):
    terms=tuple(dict.fromkeys(re.findall(r'[a-z0-9_]{3,90}',plain(query))))[:16]
    for key,val in data['pins'].items():
        name=plain(key)
        hints=[h for h in val.get('hints',[]) if any(t in plain(h[0]) for t in terms)]
        if key.endswith('.py'):
            hints.extend([token,i] for token,i,_ in val.get('symbols',[]) if any(t in plain(token) for t in terms))
        if not terms or hints or any(t in name for t in terms):
            yield {'key':key,'layer':val['layer'],'sha256':val['sha256'],'bytes':val['bytes'],'hits':hints[:8]}

def source(root,data,key):
    pin=data['pins'][key]
    if pin['layer']=='PR_CANDIDATE':
        raw=base64.b64decode(pin['base64'],validate=True)
    else:
        base=(Path(root)/'canonical_releases'/data['release']).resolve(strict=True)
        target=(base/key).resolve(strict=True)
        if not target.is_relative_to(base):raise ValueError('source')
        raw=target.read_bytes()
    if len(raw)!=pin['bytes'] or digest(raw)!=pin['sha256']:raise ValueError('source digest')
    return raw

def page(root,data,key,offset,count=6000):
    if key=='@index':
        return {'counts':data['counts'],'pr':data['pr'],'identity':data['identity'],'scope':GUIDE}
    if key=='@canonical':
        text=data['canonical_section']
        if text not in source(root,data,'documents/um_forma_canonica_integral.md').decode('utf-8-sig').replace('\r\n','\n'):
            raise ValueError('section')
        info={'layer':'SEALED_EXCERPT','sha256':digest(text.encode())}
    else:
        text=source(root,data,key).decode('utf-8-sig')
        pin=data['pins'][key]
        info={'layer':pin['layer'],'sha256':pin['sha256']}
    if offset<0 or offset>len(text):raise ValueError('offset')
    return dict(info,key=key,offset=offset,size=len(text),text=text[offset:offset+count])


_IDENT=re.compile(r"(?u)[\w][\w']*(?:\.(?:lean|py|json|md|txt|progresso))?",re.I)
_HINT=re.compile(r'(?<!\w)(?:lean4?|tgl|teorema|lemma|lema|um\.py|cota uniforme|maquina de fita)(?!\w)')
_EXPLICIT=re.compile(r"(?u)\b[\w][\w']*\.(?:lean|py|json|md|txt|progresso)\b",re.I)
_FAMILY=re.compile(r'(?i)pinad|pinagem|cnf|sat(?:$|_)|p_?n_?p|psibit|polinomial|p_igual_np|finTM2|classeNP|classeP|traducaoturing|custoCNF|leitor_de_selecao')
_SKIP={'program','readme','index','main','__init__','kernel','release','teste','test','package','manifest','cli'}
def _symbol_table(obj):
    # Never send raw candidate content or evaluate a name. These are lexical
    # source locations, not attestation that a declaration was checked.
    if obj.get('symbol_schema')!='source-locations-v1':raise ValueError('catalog version')
    result={}
    for key,entry in obj['pins'].items():
        path=Path(key)
        family=(entry['layer']=='PR_CANDIDATE' or _FAMILY.search(path.stem) is not None or any(path.stem==topic for topic,_ in TOPICS))
        for symbol,number,kind in [(path.name,0,'file'),(path.stem,0,'file'),*entry.get('symbols',[])]:
            token=plain(symbol)
            if not token or len(symbol)>160:continue
            flagged=family or _FAMILY.search(symbol) is not None
            result.setdefault(token,[]).append((key,number,kind,symbol,flagged))
    return result

def _signals(query):
    # Generic words alone must not switch ordinary tasks to the simulation.
    context=bool(PATTERN.search(plain(query)) or _HINT.search(plain(query)))
    names=0
    for match in _IDENT.finditer(query):
        word=match[0]
        if len(word)>160 or (not context and (plain(word) in _SKIP or plain(word) in ('github','gitlab') or (word.startswith('__') and word.endswith('__')))):continue
        quoted=(context and match.start()>0 and query[match.start()-1] in ('`','«') and
                query[match.end():match.end()+1] in ('`','»'))
        explicit='.' in word or quoted
        distinct=(len(word)>=6 and ('_' in word or re.search(r'[a-z][A-Z]',word))) or (
            len(word)>=7 and sum(ch.isupper() for ch in word)>=2)
        if explicit or distinct or (context and len(word)>=7 and _FAMILY.search(word)):
            names+=1
            if names>128:return
            yield word,match.start(),context,explicit,bool(distinct)

def scientific_request(query):
    # Only a scientific cue can fail closed on an unavailable registry.
    # An extension or an identifier style is not a scientific request.
    q=plain(query)
    if re.search(r"(?<!\w)(?:um\.py|[\w']+\.lean)(?!\w)",q):return True
    if re.search(r"(?<!\w)(?:lean4?|teorema|lemma|lema|cota uniforme|maquina de fita)(?!\w)",q):
        return any(True for _ in _signals(query))
    return any(re.search(r"(?:^|_)(?:p_igual_np|pnp|cnf|custocnf|fintm2|psibit|leitor_de_selecao)(?:_|$)",plain(w))
               for w,*_ in _signals(query))

def _hits(data,query):
    # One location per requested symbol first. Avoid expanding the whole
    # occurrence list for a common token when the request has many names.
    selectors={}
    for word,pos,context,explicit,distinct in _signals(query):
        selectors.setdefault(word,(pos,context,explicit,distinct))
    def rows_for(word):
        pos,context,explicit,distinct=selectors[word]
        hits=data['_locations'].get(plain(word),())
        for key,line,kind,symbol,flagged in hits:
            if not (flagged or context):continue
            if not context and not explicit and symbol.startswith('__') and symbol.endswith('__'):continue
            if not explicit and plain(word) in _SKIP:continue
            if not context and not explicit and (not distinct or word!=symbol):continue
            if not context and kind!='file' and word in ('__main__','__init__'):continue
            yield key,line,kind,symbol,pos,word==symbol
    active=[rows_for(word) for word in selectors]
    seen=set()
    while active:
        more=[]
        for locations in active:
            for item in locations:
                mark=item[:2]
                if mark in seen:continue
                seen.add(mark);yield item
                if len(seen)>=128:return
                more.append(locations);break
        active=more

def has_named_ref(query,root,snapshot):
    if not any(True for _ in _signals(query)):return False
    cfg=json.loads((Path(root)/'.iald_runtime/pilot/owner.json').read_bytes())
    if not cfg.get('enabled') or not cfg.get('features',{}).get('jev'):return False
    data=load(root,cfg['catalog'],snapshot())
    return next(_hits(data,query),None) is not None

def named_sources(data,query):
    want_pr=bool(re.search(r'\bpr\b|github|claude|pre.producao',plain(query)))
    rows=[]
    for key,line,kind,symbol,pos,exact in _hits(data,query):
        layer=data['pins'][key]['layer']
        frequency=len(data['_locations'].get(plain(symbol),()))
        quality=(not exact,frequency,pos,(layer=='PR_CANDIDATE')!=want_pr,layer=='THIRD_PARTY',key,line)
        rows.append((quality,key,line,kind,symbol))
        if len(rows)>=128:break
    paired={x[1] for x in rows if not x[2]} & {x[1] for x in rows if x[2]}
    found=[];seen=set()
    ranked=sorted(rows,key=lambda x:(x[1] not in paired,not bool(x[2]) if x[1] in paired else False,x[0]))
    # Fill up to five different terms, then alternative locations.
    primary=[];other=[];terms=set()
    for row in ranked:
        token=plain(row[4])
        (other if token in terms else primary).append(row)
        terms.add(token)
    for _,key,line,kind,symbol in primary+other:
        if key in seen:continue
        name=Path(key).name
        if not re.fullmatch(r"[\w][\w'.-]{0,159}",name):continue
        seen.add(key)
        entry=data['pins'][key]
        hit={'unit':name,'layer':entry['layer'],'sha256':entry['sha256'],'type':'lexical_'+kind}
        if line:
            hit['symbol']=symbol
            hit['line']=line
        found.append(hit)
        if len(found)==5:break
    return found

def brief(data,query):
    q=plain(query)
    topic={name:desc for name,desc in TOPICS}
    relevant=[]
    for key,entry in data['pins'].items():
        name=Path(key).stem
        if name not in topic:continue
        weight=100 if plain(name) in q else 0
        weight+=sum(1 for t in re.findall(r'[a-z]{4,}',plain(topic[name])) if t in q)
        if re.search(r'\bpr\b|github|claude|pre.producao',q) and entry['layer']=='PR_CANDIDATE':weight+=15
        relevant.append((-weight,list(topic).index(name),key))
    specific=named_sources(data,query)
    used={(item['unit'],item['sha256'],item['layer']) for item in specific}
    picks=[r for r in sorted(relevant) if (Path(r[-1]).name,data['pins'][r[-1]]['sha256'],data['pins'][r[-1]]['layer']) not in used][:5-len(specific)]
    if not specific and len(picks)==5:
        both=bool(re.search(r'\bpr\b|github|claude|pre.producao',q))
        if both and all(data['pins'][k]['layer']=='PR_CANDIDATE' for _,_,k in picks):
            picks[-2:]=[r for r in sorted(relevant) if data['pins'][r[-1]]['layer']=='SEALED_RELEASE'][:2]
    return specific+[{'unit':Path(k).name,'layer':data['pins'][k]['layer'],'sha256':data['pins'][k]['sha256'],
             'type':topic[Path(k).stem]} for _,_,k in picks]

def prepare(root,config,snapshot,query,*,resources=False):
    data=load(root,config,snapshot)
    msg=dict(release=data['release'],program=data['identity']['source_sha256'],pins=config['sha256'],
             pr_candidate=data['pr']['head'],counts=data['counts'],scope=GUIDE,
             sources=brief(data,query),pr_status='UNRATIFIED')
    try:
        args=cnf.from_prompt(query)
        if args is not None:
            if resources:
                from iald_pilot_resources import admit
                if not admit(args[0]):raise cnf.BudgetExceeded('resources')
            if not LOCK.acquire(False):raise cnf.BudgetExceeded('busy')
            try:result=cnf.run(*args)
            finally:LOCK.release()
            msg['sim']={k:result[k] for k in ('scope','input_sha256','n','clauses','models','sat','witness',
                'projector_sha256','uniform_state_weight','tail_at_s0','tail_upper_s_n_plus_1_ln2','anf_terms','anf_involution','verified')}
    except (cnf.InvalidCNF,cnf.BudgetExceeded,ArithmeticError) as ex:
        msg['simulation_refused']=type(ex).__name__
    return msg

def instructions(note):
    if not note:return ''
    return ('\nJEV · P e NP. Distinga fonte publicada e candidato. Se houver sim, informe contagem e testemunha '
            'verificadas só para a CNF recebida. Uma recusa não é insatisfatibilidade. Nunca acione a Bancada para a simulação. '
            'Localizadores lexical_ indicam posição textual, sem certificar enunciado ou compilação. O compromisso dos arquivos não é uma leitura integral. '+json.dumps(note,ensure_ascii=False,separators=(',',':')))
