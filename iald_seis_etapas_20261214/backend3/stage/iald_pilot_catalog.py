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

TOPICS=(
 ('PIgualNP','ClasseP e ClasseNP no dicionário TGL. Projetor no núcleo de H em dimensão finita.'),
 ('TraducaoTuring','F₂ⁿ, bits como oitavas, custoCNF diagonal, SAT por uma leitura em modo seleção.'),
 ('FinTM2VerificadorNoContrato','O verificador tem um contrato próprio. Verificar e construir o leitor são tarefas distintas.'),
 ('OTempoEACauda','Z(s) menos o número de soluções é a cauda do espectro de custo.'),
 ('ADescidaPinadaEmMemoria','Espectro → passo fiel → cláusula falsa → literal limpo → pilha, poda e memória das portas. Silêncio não é UNSAT.'),
 ('OAlgoritmoPenP','Distinguir algoritmo finito, orçamento de leitura e cota uniforme do leitor.'),
 ('OJNoZeroEOZeroDeZ','Candidato sobre resíduo em zero e partição.'),
 ('ACaudaContaOsFalsos','Candidato sobre a contagem de falsos.'),
 ('ARegraDeBooleNoPsibit','Candidato sobre a regra de Boole.'),
 ('ADerivadaEOPolinomio','Candidato sobre derivada e polinômio.'),
 ('AParedeDaCota','Candidato sobre o alcance da cota.'),
 ('PiDescidaPinada','Ensaio de repinagem reversível com diagrama de decisão.'),
 ('J_residuo_de_boole','Ensaio sobre o resíduo de Boole.'),
 ('J_polinomio_derivado','Ensaio sobre o polinômio derivado.'),
)
GUIDE=('ClasseP=ClasseNP no dicionário TGL e SAT com leitor de seleção têm hipóteses próprias. '
       'Na v417 a cota polinomial uniforme do leitor na máquina de fita com apenas a fórmula permanece aberta. '
       'PR é candidato, terceiros são importados. Simulação finita clássica, sem hardware quântico ou prova assintótica.')
PATTERN=re.compile(r'(?<!\w)(?:p\s*(?:=|≟|x|vs\.?|e|igual\s*a?|versus)\s*n\s*p|penp|pnp|[23]?-?sat|cnf|psibit|repinagem|pinagem|custocnf|classe[n]?p|traducaoturing|piguanp|pigualnp|leitor polinomial|pi[ _-]?descida|descida pinada)(?!\w)')
LOCK=Lock()

@lru_cache(maxsize=2)
def _decode(raw):
    obj=json.loads(gzip.decompress(raw))
    if obj['schema']!='iald-pins-1':raise ValueError('schema')
    return obj

def load(root,config,snapshot):
    name=config['file']
    if not re.fullmatch(r'pins_[a-f0-9]{16}\.json\.gz',name):raise ValueError('catalog')
    raw=(Path(root)/'.iald_runtime/pilot'/name).read_bytes()
    if digest(raw)!=config['sha256']:raise ValueError('catalog digest')
    data=_decode(raw)
    if (snapshot.manifest_sha256!=data['manifest'] or
        snapshot.identity.get('source_sha256')!=data['identity']['source_sha256'] or
        data['pins']['documents/program.py']['sha256']!=data['identity']['source_sha256']):
        raise ValueError('stale catalog')
    return data

def matches(data,query):
    terms=tuple(dict.fromkeys(re.findall(r'[a-z0-9_]{3,90}',plain(query))))[:16]
    for key,val in data['pins'].items():
        name=plain(key)
        hints=[h for h in val.get('hints',[]) if any(t in plain(h[0]) for t in terms)]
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
    picks=sorted(relevant)[:5]
    return [{'unit':Path(k).name,'layer':data['pins'][k]['layer'],'sha256':data['pins'][k]['sha256'],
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
            'O compromisso dos arquivos não é uma leitura integral. '+json.dumps(note,ensure_ascii=False,separators=(',',':')))
