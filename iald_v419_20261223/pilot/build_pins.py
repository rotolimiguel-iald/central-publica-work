"""Build an offline, content-addressed catalog. Read scientific sources only as bytes."""
import base64
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import re
from uuid import uuid4

HERE = Path(__file__).resolve().parent
W = HERE.parent
WORK = W.parent
APP = Path('C:/IALD/projetos_pyhton/IALD')
OLD = WORK/'iald_seis_etapas_20261214'
RC = WORK/'iald_v418_20261217/pilot'
BASE = APP/'.iald_runtime/science_update/candidates/419'
PKG = BASE/'package'
TOOLS = APP/'canonical_releases/v410_608b7108977e/continuous_update'
REQUEST = WORK/'custodia_v419_23dez/app/PEDIDO_APP_v419.json'
CUSTODY = WORK.parent/'vault/originals_copy/um_unificado_v419/CUSTODY_MANIFEST.json'
STAGE = HERE/'stage'
PILOT = '.iald_runtime/pilot/'
OWNER = PILOT+'owner.json'
VERSION = 'v419'
DOCS = ['program.py','um_forma_canonica_integral.md','resultado_publicado_integral.json',
        'um_selo_publicado_integral.json','um_artigo_publicado_integral.txt']
# Match the v418 lexical locator contract. No Lean or Python evaluation.
HINT = re.compile(r'^[ \t]*(?:@\[[^\n]*?\]\s*)?(?:(?:private|protected|noncomputable|unsafe|partial)\s+)*(def|theorem|abbrev|lemma|class|structure|inductive|instance|opaque|axiom)\s+([^\s\[\{\(:]+)')
NAME = re.compile(r"^[\w][\w']{0,143}$")
PY = re.compile(r'^ *(?:async +)?(def|class) +(\w+)\b')


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(path):
    return json.loads(path.read_bytes())


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def compact(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()


def pretty(value):
    return (json.dumps(value, ensure_ascii=False, indent=2)+'\n').encode()


def save(path, raw):
    require(path.resolve()==path and path.is_relative_to(HERE) and 'review' not in path.parts and raw, 'output')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        require(path.read_bytes() == raw, 'existing output differs: '+path.name)
        return
    tmp = path.with_name(path.name+'.'+uuid4().hex+'.tmp')
    with tmp.open('xb') as f:
        f.write(raw)
    require(tmp.read_bytes() == raw, 'write')
    tmp.rename(path)


def previous():
    plan = read(RC/'PLAN.json')
    review = read(RC/'review/REVIEW.json')
    installed = read(RC/'INSTALLED.json')
    require(review['plan_sha256'] == installed['plan_sha256'] == pin(RC/'PLAN.json')
            and installed['review_sha256']==pin(RC/'review/REVIEW.json')
            and review['verdict'] == review['status'] == installed['status'] == 'PASS'
            and not review['blocking'] and installed['receipt']['financial_match'] is True
            and installed['receipt']['status']=='PASS' and installed['changed']==6
            and plan['identity']==installed['identity']==review['identity']
            and plan['science_sha256']==installed['science_sha256']==read(W/'BASELINE.json')['catalogo']['sha256']
            and plan['installer_sha256']==pin(RC/'install.py')==review['installer_sha256'], 'v418 receipt')
    rows = {e['key']:e for e in plan['rows']}
    require(len(rows)==len(plan['rows'])==5 and OWNER not in rows,'previous public scope')
    rows[OWNER]={'key':OWNER,'after':installed['owner_after']}
    info = read(RC/'CATALOG.json')
    require(info==plan['owner_patch']['new'] and info['manifest']==plan['identity']['manifest_sha256']
            and info['program']==plan['identity']['source_sha256'], 'previous metadata')
    key = PILOT+info['file']
    require(re.fullmatch(r'pins_[0-9a-f]{16}\.json\.gz',info['file']), 'baseline name')
    raw = (RC/'stage'/key).read_bytes()
    require(sha(raw) == info['sha256'] == rows[key]['after'] and
            len(raw) == info['bytes'] == rows[key]['size'], 'v418 catalog')
    prior = json.loads(gzip.decompress(raw))
    require(prior['identity']['release'] == 'v418' and prior['manifest'] == info['manifest']
            and prior['identity']['source_sha256'] == info['program']
            and prior['counts'] == info['counts'] and prior['pr'] == info['pr'], 'v418 metadata')
    return rows, info, prior


def candidates(prior):
    head = prior['pr']['head']
    require(re.fullmatch('[0-9a-f]{40}', head), 'historical commit')
    src = OLD/'github'/head
    require(read(src/'head.json') == prior['pr'], 'historical PR')
    records = read(src/'verified.json')
    pins = {k:v for k,v in prior['pins'].items() if v['layer']=='PR_CANDIDATE'}
    require(len(pins)==len(records)==prior['counts']['PR_CANDIDATE'] and
            set(pins)=={'pr/'+e['path'] for e in records}, 'PR coverage')
    for entry in records:
        item = pins['pr/'+entry['path']]
        raw = base64.b64decode(item['base64'], validate=True)
        blob = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        require(sha(raw)==entry['sha256']==item['sha256'] and len(raw)==entry['bytes']==item['bytes']
                and blob==entry['git_blob']==item['blob'], 'historical blob')
    return pins


def package():
    metadata = read(W/'builder/INTEGRAL_STAGING.json')
    baseline = read(W/'BASELINE.json')
    order = read(REQUEST)
    public = read(W/'PUBLICACAO_CONFERIDA.json')
    candidate = read(BASE/'candidate.json')
    require(Path(metadata['directory'])==BASE and
            metadata['reference_sha256']==pin(W/'SESSION_REFERENCE.json')==pin(BASE/'SESSION_REFERENCE.json') and
            metadata['publication_sha256']==pin(W/'PUBLICACAO_CONFERIDA.json') and
            metadata['custody_sha256']==candidate['custody_sha256']==pin(CUSTODY) and
            metadata['catalog_sha256']==baseline['catalogo']['sha256']==pin(APP/'iald_nucleo_fixo.json'), 'staging')
    for key in ('handoff', 'custodia'):
        require(pin(Path(baseline[key]['path']))==baseline[key]['sha256'], key)
    raw = (PKG/'release.json').read_bytes()
    rel = json.loads(raw)
    ident = rel['identity']
    require(ident['release']==order['versao']==public['release']==VERSION and
            ident['commit']==public['remote_main']==order['commit_espelho'] and
            ident['source_sha256']==baseline['fonte']['sha256']==order['pin'] and
            {k:ident[k] for k in ('release','source_sha256','commit')}==metadata['identity']==candidate['identity']
            and rel['source_manifest_sha256']==candidate['source_manifest_sha256'], 'identity')
    arts = {e['path']:e for e in rel['artifacts']}
    require(len(arts)==len(rel['artifacts']), 'duplicates')
    published = {e['role']:e for e in public['sources']}
    for role,name in [('program',DOCS[0]),('result',DOCS[2]),('seal',DOCS[3])]:
        for key in ('bytes','sha256'):
            require(published[role][key]==arts['documents/'+name][key], role)
    require(published['program']['sha256']==ident['source_sha256'] and
            published['seal']['sha256']==baseline['selo']['sha256'], 'source')
    return rel, arts, sha(raw)


def checked(key, arts):
    path = (PKG/key).resolve(strict=True)
    require(path.is_relative_to(PKG.resolve()) and path.relative_to(PKG.resolve()).as_posix()==key, 'path')
    raw = path.read_bytes()
    require(len(raw)==arts[key]['bytes'] and sha(raw)==arts[key]['sha256'], 'artifact '+key)
    return raw


def index_item(key,raw,layer):
    row = dict(layer=layer,sha256=sha(raw),bytes=len(raw))
    hints, symbols = [], []
    if key.endswith(('.py','.lean')):
        lean = key.endswith('.lean')
        pattern = HINT if lean else PY
        for n,line in enumerate(raw.decode('utf-8-sig').splitlines(),1):
            match = pattern.match(line)
            if not match:
                continue
            kind, name = match.groups()
            if lean:
                hints.append([name,n])
            if NAME.fullmatch(name):
                symbols.append([name,n,kind if lean else 'py_'+kind])
    if hints:
        row['hints'] = hints
    if symbols:
        row['symbols'] = symbols
    return row


def build():
    rows, info, prior = previous()
    rel, arts, manifest = package()
    ident = rel['identity']
    target = VERSION+'_'+manifest[:16]
    require(rel['kernel_root']=='kernel' and rel['kernel_verification']=='kernel_verification.json','structure')
    proof = json.loads(checked(rel['kernel_verification'],arts))
    require(proof['source_sha256']==ident['source_sha256'], 'formal program')
    pins = candidates(prior)
    require({'kernel/'+k for k in proof['files']} == {k for k in arts if k.startswith('kernel/') and k.endswith('.lean')}, 'formal coverage')
    for name, verification in proof['files'].items():
        key = 'kernel/'+name
        raw = checked(key,arts)
        require(verification['file_sha256']==sha(raw) and
                verification['status']=='SOURCE_MATCHES_PUBLISHED_FORMAL_REPORT', 'formal digest')
        imported = 'CLRSLean/' in name or name.startswith('CLRSLean.')
        pins[key] = index_item(key,raw,'THIRD_PARTY' if imported else 'SEALED_RELEASE')
    for name in DOCS:
        key = 'documents/'+name
        raw = checked(key,arts)
        pins[key] = index_item(key,raw,'RELEASE_DOCUMENT')
        if name==DOCS[1]:
            form = raw.decode('utf-8-sig').replace('\r\n','\n')
            start = form.index('## P = nP')
            section = form[start:form.index('\n## ',start+9)]
    def group(data,layer):
        return {k:e['sha256'] for k,e in data.items() if e['layer']==layer}
    require(group(prior['pins'],'THIRD_PARTY')==group(pins,'THIRD_PARTY'), 'imported sources')
    before = group(prior['pins'],'SEALED_RELEASE')
    after = group(pins,'SEALED_RELEASE')
    require(before.keys()<=after.keys() and len(after)-len(before)==310 and len(proof['files'])==3400, 'v419 module delta')
    for unit in ('PIgualNP','TraducaoTuring','ADescidaPinada','ADescidaPinadaEmMemoria','OAlgoritmoPenP',
                 'FinTM2VerificadorNoContrato','AParedeDaCota','AFronteiraNaLinguaClassica'):
        require('kernel/TGLExt/'+unit+'.lean' in after, unit)
    symbols = {name for key in after for name,_ in pins[key].get('hints',[])}
    for name in ('p_igual_np_nas_classes_do_dicionario','p_igual_np_no_modo_selecao','uma_leitura_decide_SAT',
                 'a_maquina_com_o_leitor_decide_SAT'):
        require(name in symbols, name)
    counts = dict(Counter(e['layer'] for e in pins.values()))
    totals = Counter()
    for item in pins.values():
        if item.get('symbols'):
            totals[item['layer']] += len(item['symbols'])
    payload = dict(schema='iald-pins-1',symbol_schema='source-locations-v1',release=target,
                   identity=ident,manifest=manifest,pr=prior['pr'],counts=counts,pins=pins,
                   canonical_section=section,symbol_counts=dict(totals))
    raw = gzip.compress(compact(payload),compresslevel=5,mtime=0)
    name = 'pins_'+sha(raw)[:16]+'.json.gz'
    require(len(pins)==len(proof['files'])+len(DOCS)+prior['counts']['PR_CANDIDATE'], 'catalog size')
    require(name!=info['file'] and not (APP/PILOT/name).exists(), 'new filename')
    require(pin(PKG/'release.json')==manifest, 'concurrent change')
    meta = dict(file=name,sha256=sha(raw),bytes=len(raw),counts=counts,manifest=manifest,
                program=ident['source_sha256'],pr=prior['pr'])
    save(STAGE/PILOT/name,raw)
    save(HERE/'CATALOG.json',compact(meta))
    save(HERE/'INDEX.json',pretty(dict(identity=dict(ident,manifest_sha256=manifest),release=target,
         previous_catalog=info,previous_owner_sha256=rows[OWNER]['after'],symbols=dict(totals),
         added=len(after.keys()-before.keys()),changed=sum(after[k]!=v for k,v in before.items()),
         public_catalog_sha256=pin(HERE/'CATALOG.json'),builder_sha256=pin(Path(__file__)))))
    print(target,counts,dict(totals),name)


if __name__=='__main__':
    build()
