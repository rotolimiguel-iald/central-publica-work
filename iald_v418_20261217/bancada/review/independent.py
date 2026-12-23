from pathlib import Path
import json,hashlib,os,re
W=Path('C:/IALD/Central de Patentes/work/iald_v418_20261217')
D=W.parent
B=W/'bancada'; R=B/'review'
V=D/'iald_v417_20261214'
P=V/'bancada/R3_8/PRE418'
C=D/'cadeia_de_selo/v418'
H=D/'custodia_v418_17dez'
def unique(pairs):
    data=dict(pairs)
    if len(data)!=len(pairs): raise ValueError("duplicate JSON key")
    return data
def read(p): return json.loads(p.read_bytes(),object_pairs_hook=unique)
txt=lambda p:p.read_text(encoding='utf-8-sig')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def ls(p):print(p.name,' '.join(i.name for i in p.iterdir() if '.bak' not in i.name))

pp=C/'PINO_RECIBO_PRE_SELO_v418.json'
pre=read(pp); raw=Path(pre["path"]); pre0=read(raw)
tool=Path(pre['esboco']['path'])
inst=C/'APLICADO_AO_CANONICO_20261217_055240.json'; ins=read(inst)
Q=Path(ins['rodada']['pasta'])
kp=B/'kernel/KERNEL_RECIBO_v418.json'; cp=B/'vinculo/CRITERIOS_v418.json'
K=read(kp)
evt=Path('C:/IALD/PROGRAMA_IALD/eventos.jsonl')

import ast, tokenize, subprocess, io, datetime, sys
def require(cond,msg):
    if not cond: raise ValueError(msg)
def put(name,data):
    dest=R/name
    require(dest.parent==R and dest.resolve()==dest and not dest.exists(),str(dest))
    b=(json.dumps(data,indent=2,ensure_ascii=False)+'\n').encode()
    t=dest.with_suffix('.tmp-'+str(os.getpid()))
    with t.open('xb') as f: f.write(b)
    require(t.read_bytes()==b,name)
    t.rename(dest)
    require(dest.read_bytes()==b,name)
def pin(p):
    p=Path(p)
    return dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p))
def match(o):
    p=Path(o['path'])
    require(sha(p)==o["sha256"] and o.get('bytes',p.stat().st_size)==p.stat().st_size,str(p))
    return p
def digest(b):return hashlib.sha256(b).hexdigest()
def events():
    last="0"*64
    result={}
    for e in map(json.loads,evt.read_bytes().splitlines()):
        n=e["seq"]
        require(e["anterior"]==last and n not in result,("sequence",n))
        last=digest(json.dumps({k:v for k,v in e.items() if k!="hash"},ensure_ascii=False,sort_keys=True).encode())
        require(e["hash"]==last,("chain",n))
        result[n]=e
    return result
def literal(p,key):
    with p.open(encoding="utf-8-sig") as f:
        lines=[]
        for line in f:
            if not line.startswith(key+" = "): continue
            require(not lines,key)
            first=iter([line[len(key)+3:]])
            def collect():
                s=next(first,None) or f.readline()
                lines.append(s)
                return s
            for t in tokenize.generate_tokens(collect):
                if t.type==tokenize.NEWLINE:break
    parsed=ast.parse(''.join(lines).strip(),mode='eval')
    for n in ast.walk(parsed):
        if isinstance(n,ast.Dict):require(len(set(map(ast.literal_eval,n.keys)))==len(n.keys),key+" duplicate")
    return ast.literal_eval(parsed)
def preliminary():
    ev=events()
    order=H/'app/PEDIDO_APP_v418.json'
    request=read(order)
    e=ev[1926]
    require(e['hash'].startswith(json.loads(request['saida'])['hash']) and e['dados']['um_py']==request['pin']
            and sha(Path(request['texto']))==request['texto_sha256']==e['dados']['pedido_sha256']
            and e['dados']['commit_espelho']==request['commit_espelho'], 'pedido')
    accept=read(P/'ACEITE.json')['dados']
    require(sha(Path(accept['fala']))==ev[1809]['dados']['sha256']==accept['sha256'] and ev[1791]['quem']=='claude-c1','decision')
    hand=C/'RECIBO_HANDOFF_v418.json'
    h=read(hand)
    require(sha(Path(h['handoff']))==h['handoff_sha256'] and sha(inst).startswith(h['instalacao']['sha16']), 'handoff')
    require(sha(pp)==ins['pino_recibo_pre_selo']['sha256'] and ins['pino_recibo_pre_selo']['ok'] is True
            and pre['utilizavel_como_recibo_pre_selo_do_B_n'] is True and match(pre)==raw,'pre')
    require(pre0['versao_alvo']=='v417' and pre0['fase']=='pre_selo' and pre0['modo']=='ensaio'
            and pre0['sandbox'] is False and pre0['producao'] is True and pre0['aplicacao'] is None
            and pre0['veredito']==pre['veredito_exigido']==pre['veredito'],'pre result')
    tests={t['id']:t['resultado'] for t in pre0['bateria_resultado']['testes']}
    require(len(tests)==14 and tests.pop('T17_LEAN_KERNEL')=='NAO_EXECUTADO' and set(tests.values())=={'PASSA'},'pre tests')
    require(sha(match(pre['esboco']))==pre0['script_sha256'] and sha(match(pre['bateria']))==pre0['bateria']['sha256'],'tools')
    proof=C/'PROVA_PRODUCAO_INTACTA_v418_pre_selo.json'
    prod=read(proof)
    require(prod['producao_intacta'] is True,'inventory')
    for name in ['bancada_de_producao','nos']:
        observed=list(prod[name]['fotografias'].values())
        require(len(observed)==3 and len({t['sha256_da_lista'] for t in observed})==1 and all(t['erros_de_leitura']==0 for t in observed),name)
    manifest=match(pre0['manifesto_anterior'])
    current=read(manifest)
    require(current['deployment_id']==pre['valido_enquanto']['bancada_pina']['deployment_id'] and
            sha(manifest)==pre['valido_enquanto']['bancada_pina']['manifesto_sha256'],'B22')
    chain=match(pre['cadeia_de_selos'])
    links=read(chain)['elos']
    require([l['versao'] for l in links]==['v415','v416','v417'] and pre0['salto']['proxima_a_selar']=='v418'
            and pre0['salto']['cadeia']['sha256']==sha(chain),'jump')
    keys={'um_py':'um.py','selo':'um_absoluto_selo.json','kernel_manifesto':'tgl_kernel_proof_manifest.json'}
    ids=[]
    for i,link in enumerate(links):
        version=link['versao']
        paths={name:match(link[key]) for key,name in keys.items()}
        seal=read(paths['um_absoluto_selo.json'])
        require(seal['um_version']==version and all(sha(paths[n])==seal['sha256'][n] for n in ('um.py','tgl_kernel_proof_manifest.json')),version)
        if i==0:
            require(current['canonical']['version']==version and current['canonical']['script']['sha256']==link['um_py']['sha256']
                    and current['canonical']['seal']['sha256']==link['selo']['sha256'],'installed')
        else:
            require(prior['rodada']['selo_sha256']==link['selo']['sha256'] and link['um_py']['sha256'].startswith(prior['um_py_novo']['sha16']),version)
        reg=inst if i==2 else match(link['substituido_na_instalacao_por']['registro'])
        prior=read(reg)
        require(prior['estado']=='APLICADO' and not prior['ensaio'] and prior['base']==version and prior['versao']=='v'+str(416+i),'record '+version)
        backups=[]
        for name,src in paths.items():
            rec=prior['backups'][name]
            backup=Path(rec['backup'])
            require(sha(backup)==rec['sha256']==sha(src),str(backup))
            if i==2:require(sha(B/'base_v417'/name)==sha(src)==pre0['nos'][next(k for k,n in keys.items() if n==name).replace('kernel_manifesto','kernel')]['sha256'],name)
            backups.append(pin(backup))
        ids.append(dict(base=version,alvo=prior['versao'],registro=pin(reg),backups=backups))
    v418=read(Q/'um_absoluto_selo.json')
    require(sha(Q/'um_absoluto_selo.json')==ins['rodada']['selo_sha256'] and v418['um_version']=='v418'
            and v418['sha256']['um.py']==request['pin'] and all(sha(Q/f)==v418['sha256'][f]
            for f in ['um.py','um_absoluto.json','tgl_kernel_proof_manifest.json']), 'v418')
    return dict(fontes=[pin(p) for p in [W/'ORIGINAL.txt',order,hand,Path(h['handoff']),P/'PARA_C1.md',pp,raw,chain,proof,manifest,tool,Q/'um_absoluto_selo.json']],
        elos=ids,pre_passaram=len(tests),pre_nao_executado='T17',handoff_bn=h['bn']['modo'],
        chaves_b22=list(current),quadro_ate=max(ev),portarias_v418=[n for n,e in ev.items() if e['tipo']=='SINCRONIZACAO_BANCADA' and e['dados'].get('versao')=='v418'])

def external_check(idx,tree,ext):
    gitroot=Path("C:/IALD/Artigo/.iald_session/goal_p_np_deps/clrs_reference")
    env={k:v for k,v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_ALLOW_PROTOCOL="",GIT_NO_LAZY_FETCH="1",GIT_TERMINAL_PROMPT="0",GIT_OPTIONAL_LOCKS="0",
               GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull)
    def git(*args,payload=b''):
        return subprocess.run(['git','--no-lazy-fetch','--no-replace-objects','--git-dir='+str(gitroot/'.git'),*args],
                  input=payload,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,timeout=120,env=env).stdout
    commit=idx['commit']
    require(re.fullmatch('[a-f0-9]{40}',commit),'git id')
    listing={}
    for line in git('ls-tree','--full-tree','-rz',commit).split(b'\0'):
        if not line:continue
        meta,path=line.split(b'\t',1)
        mode,kind,oid=meta.split()
        if kind==b'blob' and mode in (b'100644',b'100755'):
            listing[path.decode()]=oid.decode()
    rows=idx['files']
    require(sorted(r[0] for r in rows)==sorted(ext) and all(listing[r[1]]==r[3] for r in rows),'tree')
    stream=io.BytesIO(git('cat-file','--batch',payload=''.join(r[3]+'\n' for r in rows).encode()))
    changes=0
    regex=r"^((?:(?:public|private)[ \t]+)?(?:meta[ \t]+)?import[ \t]+(?:all[ \t]+)?)CLRSLean(?=(?:\.[A-Za-z0-9_.«»']+)?[ \t]*\r?$)"
    for rel,src,orig,blob,integrated,expected in rows:
        require(src.startswith("src/CLRSLean/") and rel=='TGLExt/'+src[4:],src)
        oid,kind,size=stream.readline().split()
        b=stream.read(int(size))
        require(oid.decode()==blob and kind==b'blob' and len(b)==int(size) and stream.read(1)==b'\n'
                and hashlib.sha1(b'blob '+size+b'\0'+b).hexdigest()==blob and digest(b)==orig,rel)
        body,n=re.subn(regex,r'\1TGLExt.CLRSLean',b.decode(),flags=re.M)
        nl='\r\n' if b'\r\n' in b else '\n'
        header=nl.join(['/-',f"Third-party source, included with attribution. Library: {idx['library']} ({idx['repository']}), commit {commit}.",
            f"Original file: {src} (sha256 {orig}; git blob {blob}).",
            f"Changed here: only the module path of the imports of the library's own modules (CLRSLean.* to TGLExt.CLRSLean.*), {n} line(s). Nothing else.",
            '-/',''])
        actual=(tree/rel).read_bytes()
        require(expected==n and actual==(header+body).encode() and digest(actual)==integrated,rel)
        changes+=n
    require(not stream.read(),'git stream')
    return changes

def kernel():
    delta=read(B/'DELTA.json')
    for x in delta['sources']+read(B/'T17_INPUT.json')['pins']+[delta['reader_only']]:match(x)
    prev=B/'base_v417'
    tree=Path(K['arvore'])
    require(tree.resolve().is_relative_to(B),'tree outside W')
    old=read(prev/'tgl_kernel_proof_manifest.json')
    man=read(Q/'tgl_kernel_proof_manifest.json')
    before=old['formal_files_sha256']
    after=man['formal_files_sha256']
    adds=set(after)-before.keys()
    changed=sorted(p for p in before if after.get(p)!=before[p])
    require(changed==['TGLExt.lean'] and set(before)<=after.keys() and len(adds)==delta['added']==115
            and not delta['removed'] and delta['modified']==changed and K['formal_files_antes']==before,'delta')
    for p,h in after.items():
        require(not Path(p).anchor and '..' not in Path(p).parts and sha(tree/p)==sha(Q/'tgl_kernel'/p)==h,p)
    require({p.relative_to(tree).as_posix() for p in tree.rglob('*.lean')}=={p for p in after if p.endswith('.lean')},'lean set')
    cand=read(C/'CANDIDATO_v418.json')
    cat=C/'PEDRAS_PRS_v418.json'
    require(cand['base_sha256']==sha(prev/'um.py') and cand['sha256']==sha(Q/'um.py')
            and sha(cat)==cand['pedras_v418_sha256'] and cand['hash_formal_previsto']==man['formal_source_hash']
            and cand['novas_de_terceiros']==cand['n_terceiros']==0,'candidate')
    stones=read(cat)['pedras']
    require(sorted(r['rel'] for r in stones)==sorted(adds)==sorted(p['path'] for p in K['pedras']),'N1l')
    for r in stones:
        src=Path(r['fonte_congelada'])
        require(src.resolve().is_relative_to(C) and sha(src)==r['sha256_congelada'] and r['sha256_limpa']==after[r['rel']],r['rel'])
    fp=digest(json.dumps(before,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
    require(K['nos_kernel_impressao']['antes']==K['nos_kernel_impressao']['depois']==fp,'fingerprint')
    for key,rel in [('raiz','TGLExt.lean'),('audit','TGL/Audit.lean')]:
        require(K[key]['path']==rel and K[key]['sha256_antes']==before[rel] and K[key]['sha256_depois']==after[rel],rel)
    require(K['contrato']=='KERNEL_RECIBO_R3_2' and K['versao']=='v418' and not delta['exception_used']
            and 'terceiros' not in K and 'modulos_de_auditoria' not in K and not delta['third_party_delta']
            and all(type(K[f]) is int and K[f]==0 for f in ('rc','sorry','erros')), 'standard contract')
    core=read(Q/'um_absoluto.json')['core']
    kf=core['kernel_formalization']
    third=core['third_party_v417']
    rec=core['biblioteca_de_terceiros_v417']
    seal=read(Q/'um_absoluto_selo.json')
    idx=literal(Q/'um.py','_V417_THIRD_PARTY')
    require(idx==literal(prev/'um.py','_V417_THIRD_PARTY'),'changed program index')
    ext={p for p in after if p.startswith('TGLExt/CLRSLean/')}
    require(len(ext)==len(idx['files'])==third['n_files_in_the_kernel']==third['n_files_in_the_index']==689
            and not ext & adds and all(before[p]==after[p] for p in ext)
            and all(third[t]==v for t,v in seal['third_party_v417'].items())
            and all(idx[t]==third[t] for t in ('library','repository','commit')) and rec['all_verified'] is True
            and rec['extras']==dict(biblioteca=idx['library'],repositorio=idx['repository'],commit=idx['commit'],n_arquivos=len(ext),n_declaracoes=third['n_declarations'])
            and third['all_files_pinned'] and third['all_headers_name_the_commit'] and third['n_flags_on_third_party']==0
            and rec['kernel']['bandeiras']==[0,0] and delta['provenance']==dict(rec['extras'],fora_do_trio=0),'sealed third parties')
    moves=external_check(idx,tree,ext)
    require(all(kf[k]==man[k] for k in ('formal_files_sha256','axiom_report','build_stdout_sha256','audit_stdout_sha256')),'core')
    for key,kind in [('build_full_log','build'),('audit_log','audit')]:
        path=match(K[key])
        require(sha(path)==sha(Q/('tgl_kernel_'+kind+'_capture.txt')),key)
        data=path.read_bytes().replace(b'\r\n',b'\n')
        out=data.split(b'--- STDOUT ---\n',1)[1].rsplit(b'\n--- STDERR ---',1)[0]
        require(digest(out)==man[kind+'_stdout_sha256'],kind)
    audit=out.decode()
    sources=unique([(n,m.replace('.','/')+'.lean') for n,m in re.findall(r'(?m)^TGL_DECL_SOURCE\t([^\t\n]+)\t([^\t\n]+)$',audit)])
    report=man['axiom_report']
    require(report.keys()==sources.keys() and sources==kf['declaration_sources_v394'] and set(sources.values())<=after.keys(),'audit origin')
    prints=re.findall(r"(?m)^'([^\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",audit)
    require({n for n,a in prints}==report.keys() and all(sorted(item.strip() for item in a.split(',') if item.strip())==sorted(report[n]) for n,a in prints),'print coverage')
    count=sum(v in ext for v in sources.values())
    require(all(set(a)<={'Classical.choice','propext','Quot.sound'} for a in report.values()) and
            count==third['n_declarations']==45313 and third['n_outside_the_trio']==0,'external coverage')
    old_ar=old['axiom_report']
    require(all(set(report[n])==set(a) for n,a in old_ar.items()),'old signature')
    totals=re.findall(r'TGL_AXIOM_COVERAGE_TOTAL decl=(\d+) thm=(\d+) fora_do_trio=(\d+)',audit)
    cov=cand['cobertura']
    require(totals==[(str(cov['decl']),str(cov['thm']),'0')] and len(sources)==cov['decl']
        and all(kf['axiom_coverage_v392'][k]==n for k,n in cov.items()) and cov['fora_do_trio']==0
        and delta['audit']==dict(declaracoes=len(report),teoremas=cov['thm'],leituras=len(prints),fora_do_trio=0,declaracoes_de_terceiros=count),'totals')
    flags=literal(Q/'um.py','_LEAN_THEOREM_FLAGS')
    old_flags=literal(prev/'um.py','_LEAN_THEOREM_FLAGS')
    rows=read(C/'kernel/FLAGS_v418.json')['flags']
    extra=unique([(k,d) for k,d,m,_ in rows])
    require(not extra.keys() & old_flags.keys() and flags==old_flags|extra and len(extra)==cand['n_bandeiras']
            and all(kf[k] is True and sources[d] not in ext for k,d in flags.items()),'flags')
    require(all(sources[d]==m.replace('.','/')+'.lean' for k,d,m,_ in rows) and {sources[d] for d in extra.values()}==adds,'modules')
    specs=unique([(s['nome'],s) for s in literal(Q/'um.py','_V418_SPECS')])
    require(sorted(specs)==sorted(cand['registros_v418']),'specs')
    for name,s in specs.items():
        ref=extra if name=='pedras_v418' else {}
        require(sorted(s['kernel_flags'])==sorted(ref) and sorted(s['kernel_decls'])==sorted(ref.values())
            and core[name]['all_verified'] and core[name]['kernel']['bandeiras']==[len(ref)]*2,name)
    witnesses=0
    for item in K['pedras']:
        p=item['path']
        names=item['declaracoes']
        require(names and len(names)==len(set(names)) and item['sha256']==after[p],p)
        text=txt(tree/p)
        for name in names:
            short=name.split('.')[-1].strip('«»')
            require(sources[name]==p and re.search(r"(?<![\w'.])"+re.escape(short)+r"(?![\w'])",text),name)
        witnesses+=len(names)
    old_names={x.lstrip('@') for x in re.findall(r'(?m)^[ \t]*#print[ \t]+axioms[ \t]+(\S+)',txt(prev/'Audit.lean'))}
    require(sha(prev/'Audit.lean')==before['TGL/Audit.lean'] and old_names<=old_ar.keys(),'old audit')
    base=read(prev/'um_absoluto.json')['core']['kernel_formalization']['axiom_coverage_v392']
    expect=dict(j1_declaracoes=cov['decl']-base['decl'],j1_teoremas=cov['thm']-base['thm'],j1_fora_do_trio=0,
                audit_entradas_antigas_identicas=len(old_names),tokens_proibidos=0,r1_ausente=True,declaracoes_novas_no_trio=True)
    criteria=read(cp)
    require(criteria['esperados']==expect=={k:v['medido'] for k,v in K['criterios'].items()} and criteria['versao']=='v418'
       and criteria['preenchido'] is True and kf['source_forbidden_tokens_absent'] is True and not kf['source_forbidden_tokens_found']
       and not (tree/'TGLExt/TheSingularityReadsTheAttractor.lean').exists()
       and criteria['x19']=='nao' and not any(a.endswith('/LightNetStandardWedgeDataBGL.lean') for a in adds),'criteria')
    return dict(fontes=[pin(p) for p in [kp,cp,B/'DELTA.json',B/'verify_delta.py',B/'T17_INPUT.json',B/'T17_SHORT.json',B/'T17_SHORT.log',B/'T17.log',cat,
        C/'kernel/FLAGS_v418.json',C/'CANDIDATO_v418.json',Q/'um.py',Q/'um_absoluto.json',Q/'tgl_kernel_proof_manifest.json']],
        contrato=K['contrato'],arquivos=len(after),adicionados=len(adds),alterados=changed,removidos=[],
        testemunhos=witnesses,terceiros=len(ext),linhas_relocadas=moves,commit=idx['commit'],audit=delta['audit'],
        bandeiras_anteriores=len(old_flags),bandeiras_novas=len(extra),bandeiras_totais=len(flags),criterios=expect,
        alcance="Tokens proibidos conferidos pelo resultado selado e pelo gerador. Sem executar um.py, sem recompilar Lean.",
        errata="O gerador v415 rotula v413 em nos_kernel_impressao.definicao e v413/v415 na nota. O mapa e o hash são da v417 e a prova é do delta v417 para v418. Preservar os bytes emitidos.")

if __name__=="__main__":
    result=dict(estado="CONFERENCIA_TECNICA_PARCIAL",script=pin(Path(__file__)),cadeia=preliminary(),kernel=kernel())
    put("MEDICOES.json",result)
    print("OK",result['cadeia']['quadro_ate'],result['kernel']['testemunhos'])
