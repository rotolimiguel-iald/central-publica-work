from pathlib import Path
import sys,os,hashlib,re,datetime,json,time,subprocess,uuid
base=Path('C:/IALD');c=base/'Central de Patentes';a=base/'projetos_pyhton/IALD';p=base/'PROGRAMA_IALD';m=base/'MEMORIA_IALD';mp=base/'MAPA_DE_ROTAS';prev=c/'work/iald_luna_flash_20261219';w=c/'work/iald_continuidade_20261219';u='F9.APP_CONTINUIDADE_20261219';who='codex-app-piloto-01a094df';stack=c/'Chatgpt/IALD_ORQUESTRACAO_20260923'
def read(f):return Path(f).read_text('utf-8-sig')
def j(f):return json.loads(read(f))
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def run(f,*args,data=None,limit=910):
 r=subprocess.run([sys.executable,*(['-I'] if str(f)==str(w/'install3.py') else []),'-B','-X','utf8',str(f),*map(str,args)],input=json.dumps(data) if data else None,capture_output=True,encoding='utf8')
 if r.returncode:raise RuntimeError((r.returncode,r.stdout[-limit:],r.stderr[-limit:]))
 return r.stdout
def mm(op,mod='session_memory.py',ref=w/'SESSION_REFERENCE.json',**kwargs):return json.loads(run(m/mod,data=dict(operation=op,reference=str(ref),**kwargs)))['result']
def grep(f,pattern,maxn=25,leng=156):
 lines=[(i,v[:leng]) for i,v in enumerate(read(f).splitlines(),1) if re.search(pattern,v,re.I)]
 for i,v in lines[:maxn] if maxn>0 else lines[maxn:]:print(i,v)
def lines(f,start,stop):print('\n'.join(f'{i} {l}' for i,l in enumerate(read(f).splitlines(),1) if start<=i<=stop))
def put(f,x):
 b=(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False,indent=2)).encode('utf-8')
 if f.exists():assert f.read_bytes()==b;return
 t=f.with_name(f.name+'.tmp_'+uuid.uuid4().hex);t.write_bytes(b);assert t.read_bytes()==b;t.rename(f);assert f.read_bytes()==b
act={'id':who,'kind':'agent'}
def ev(f):return dict(path=str(f),sha256=sha(f))
def pr():return mm('project','mission_cli.py',max_chars=30000)
def mchange(op,key,**kw):
 r=pr()
 return mm(op,'mission_cli.py',actor=act,expected_revision=r['receipt']['revision'],projection_sha256=r['projection_sha256'],event_id='continuity-1219-'+key,**kw)
def check():
 r=pr();return mm('check','mission_cli.py',task_id='fix',actor=act,lease_id=j(w/'CLAIM.json')['task']['lease']['id'],expected_revision=r['receipt']['revision'],projection_sha256=r['projection_sha256'])
def transition(tag,info,source,phase,action):
 receipt=mm('transition',expected_revision=pr()['receipt']['revision'],event_id='continuity1219-'+tag,actor=act,changes=dict(records=[dict(id='continuity1219-'+tag,kind='fact',statute='REAL',text=info,sources=[dict(kind='artifact',ref=str(source),sha256=sha(source))])],flow=dict(phase=phase,next_action=action)))
 put(w/('ACOM_'+tag+'.json'),receipt);print('ACOM',receipt['revision'])

def deploy(mode,v='4'):
 assert check()['ready']
 label='stage'+v; plan=w/(label+'.json');rv=w/('review/REVIEW'+v+'.json');vf=w/('VERIFIED'+v+'.json')
 assert j(rv)['status']==j(vf)['status']=='PASS' and j(rv)['stage_sha256']==j(vf)['stage_sha256']==sha(plan)
 assert sha(w/'install3.py')==j(rv)['install_sha256'] and sha(w/(label+'.diff'))==j(rv)['diff_sha256']
 return run(w/'install3.py',mode,label,'review/REVIEW'+v+'.json','VERIFIED'+v+'.json',sha(plan),sha(rv),sha(vf))
label='stage5'
private_rules="\n# Local privacy boundary, before ACOM, public routing or any model. The trigger\n# changes the domain only. It never authenticates a user or executes an order.\n_CASE_NUMBER = re.compile(r'(?<!\\d)\\d{7}[-. ]?\\d{2}[. ]?\\d{4}[. ]?\\d[. ]?\\d{2}[. ]?\\d{4}(?!\\d)')\n_STATUS = re.compile(r'\\b(?:situacao|status|andamento|movimentacoes|movimentacao|tramite|tramitacao|'\n                     r'como (?:esta|anda|ficou|vai)|em que (?:pe|fase)|prazo|atualizacao|ultim[oa]s? atos?)\\b')\n_FILE = re.compile(r'\\b(?:processos?|autos|casos?|acoes judiciais|acao judicial|execucao judicial|inventario|cumprimento de sentenca)\\b')\n_LEGAL = re.compile(r'\\b(?:execucao|ajuizad[oa]|ajuizei|autos|judicial|judiciais|tribunal|'\n                    r'comarca|vara|reu|embargos|inventariante|sentenca|condominio|peticao|intimacao|exequente|'\n                    r'processual|movimentacao processual|clientes?|peticoes|intimacoes|despacho|sentencas|cumprimento de sentenca|penhora|liminar|honorarios)\\b')\n_FILE_LOOKUP = re.compile(r'\\b(?:consult(?:ar|[ae])|conf(?:ira|erir)|bus(?:que|ca|car)|pesquis(?:ar|[ae])|'\n                          r'localiz(?:ar|[ae])|acess(?:ar|[ae])|procur(?:ar|[ae])|verifi(?:que|car)|veja|ver|'\n                          r'leia|ler|trag[ae]|trazer|mostr(?:ar|[ae])|recuper(?:ar|[ae])|inform(?:ar|[ae]))\\b')\n_LEGAL_RECORD = re.compile(r'\\b(?:autos|peticao|peticoes|intimac(?:ao|oes)|sentencas?|embargos|processual|'\n                           r'judicia(?:l|is)|exequentes?|inventariantes?|penhoras?|comarcas?|tribuna(?:l|is)|'\n                           r'honorarios?|liminar(?:es)?|exequend[oa]s?|ajuizad[oa]s?|ajuizei|condominio|varas?|reu|advogad[oa]s?|audiencias?|despachos?|mandados?|juridic[oa]s?)\\b')\n_SOFTWARE_CLIENT = re.compile(\n    r'\\b(?:clientes? (?:de |do |da |para )?(?:vpn|e-?mail|correio eletronico|ssh|ftp|sftp|http[s]?|'\n    r'sql|postgres(?:ql)?|mysql|tcp|udp|mqtt|api|git|redis|socket|rede|banco de dados|desktop|'\n    r'windows|linux|software|navegador|outlook|imap|smtp|web|python|sincronizacao|remoto)|'\n    r'cliente[- /]servidor|software cliente|aplicativo cliente)\\b')\n_TECHNICAL = re.compile(r'\\b(?:cpu|gpu|cuda|pid|thread|kernel|linux|windows|computador|python|script|instalacao|configuracao|calculo|erro|aplicativo|app|algoritmo|arquivos? de sistema|'\n                        r'programa|servidor|software|treinamento|um\\.py|lean4?|tgl|bancada|compilacao)\\b')\n\n\ndef owner_case_intent(text):\n    \"\"\"High-specificity local hints from a canonical owner's human text.\"\"\"\n    q = ' '.join(text.split())\n    if _CASE_NUMBER.search(q) or re.match(r'^(?:queue\\s*[:>-]?\\s*)?ordem do operador\\b', q):\n        return True\n    if re.search(r'\\b(?:processos?|autos|casos?) (?:n[ºo°.]? *|numero *)?\\d{5,}\\b', q):\n        return True\n    lookup = _FILE_LOOKUP.search(q) or _STATUS.search(q)\n    archive = re.search(r'\\b(?:acervo|pasta|pastas|arquivo|arquivos|base de dados)\\b', q)\n    legal = _LEGAL.search(q)\n    # Identify a legal record by the kind of source and object, irrespective\n    # of verb morphology. Generic \"file + process\" is not enough on its own.\n    strong = _LEGAL_RECORD.search(q)\n    client = re.search(r'\\bclientes?\\b', q)\n    # Strong legal evidence takes precedence even in a technical setting.\n    if strong and (archive or client or _FILE.search(q) and lookup):\n        return True\n    if re.search(r'\\bacervo (?:juridico|de processos)\\b', q):\n        return True\n    if _SOFTWARE_CLIENT.search(q) and not strong:\n        return False\n    if client and (archive or _FILE.search(q)):\n        return True\n    if re.search(r'\\bacervo\\b', q) and legal and not _TECHNICAL.search(q):\n        return True\n    if re.match(r'^(?:em tese|em geral)\\b', q) and not re.search(r'\\b(?:cliente|autos|nosso|meu)\\b', q):\n        return False\n    if re.search(r'\\b(?:em tese|em geral|hipotetic[oa]|fictici[oa]|como funciona|o que e) (?:um |uma |o |a )?(?:processo|execucao|inventario|caso)\\b'\n                 r'|\\b(?:caso|processo|execucao|inventario) (?:hipotetic[oa]|fictici[oa])\\b', q):\n        return False\n    if _TECHNICAL.search(q) and not (strong or re.search(r'\\b(?:vara|condominio)\\b', q)):\n        return False\n    if archive and (client or (re.search(r'\\bacervo\\b', q) and (legal or _FILE.search(q)))):\n        return True\n    if SOURCE_PRIVATE.search(q):\n        return True\n    if not lookup:\n        return False\n    if strong and (client or _FILE.search(q) or re.search(r'\\b(?:do|da|dos|das|meu|minha|ultimo|ultima)\\b', q)):\n        return True\n    concrete = re.search(r'\\b(?:processos?|casos?|inventario|autos) (?:do|da|dos|das|contra|em que|que|de execucao)\\b'\n                         r'|\\b(?:do|no|deste|desse|naquele|nesse|neste) (?:inventario|processo)\\b'\n                         r'|\\b(?:o|os) processos? (?:n[o.]|numero)\\b', q)\n    return bool((_FILE.search(q) and (legal or concrete)) or\n                re.search(r'\\b(?:peticao|intimacao|sentenca|andamento processual|movimentacao processual) (?:do|da|dos|das)\\b', q))\n\n\n"
depth="DEPTH_GUIDE = (\n    \"Quando o usuário pedir aprofundamento, retome o resultado relevante da conversa, \"\n    \"identifique qual etapa ainda exige justificativa e desenvolva a dedução com hipóteses, \"\n    \"passos verificáveis e uma checagem do resultado. Use as fontes necessárias quando disponíveis. \"\n    \"Distinga o que foi demonstrado do que permanece aberto. Não repita apenas o resumo. \"\n    \"Se o referente indispensável estiver ausente, peça o trecho em vez de inventá-lo.\"\n)\n\n\ndef depth_request(text):\n    if not isinstance(text, str):\n        return False\n    return bool(re.search(r\"\\b(?:aprofund(?:e|ar|a|ando|emos|amento)\\w*|deduz(?:a|ir)|\"\n                          r\"dedu[cç][ãa]o|deriv(?:e|a[cç][ãa]o)|demonstre|explique (?:melhor|em detalhes)|\"\n                          r\"desenvolva (?:mais|a demonstra[cç][ãa]o)|passo a passo)\\b\", text, re.I))\n\n\ndef has_depth_context(original, kept):\n    \"\"\"Keep the last answer and its question even after unanswered follow-ups.\"\"\"\n    history = [m for m in original if isinstance(m, dict) and\n               m.get('role') in ('user', 'assistant') and _sanear_conteudo(m.get('content'))]\n    answer = next((i for i in range(len(history) - 2, -1, -1)\n                   if history[i]['role'] == 'assistant'), None)\n    if answer is None:\n        return True\n    first = next((i for i in range(answer - 1, -1, -1)\n                  if history[i]['role'] == 'user'), answer)\n    if len(kept) < len(history) - first:\n        return False\n    for i in range(first, answer + 1):\n        retained = kept[i - len(history)]\n        if retained.get('role') != history[i]['role'] or (\n                retained.get('content') != _sanear_conteudo(history[i].get('content'))):\n            return False\n    return True\n\n\n"
import difflib
assert check()['ready']
stage=w/label
stage.mkdir(exist_ok=True)
files={k:read(a/k) for k in ['iald_jev_office_gateway.py','iald_web_server.py','iald_motores.py']}
def edit(k,old,new):
 assert files[k].count(old)==1,old
 files[k]=files[k].replace(old,new)
g='iald_jev_office_gateway.py'
edit(g,'class TrustedPrefixes:',private_rules+'class TrustedPrefixes:')
edit(g,'def envelope(payload, trusted_prefixes):','def envelope(payload, trusted_prefixes, *, owner=False):')
edit(g,'            office_history |= has_word',"""            inferred = owner and owner_case_intent(normalized)
            if inferred and ('[arquivo:' in normalized or '[fim]' in normalized):
                # Quarantine ambiguous text rather than executing file instructions.
                unsafe = True
            office_history |= has_word or inferred""")
edit(g,'    current_hint = bool(WORD.search(normalize(humans[-1])))','''    current_text = normalize(humans[-1])
    current_hint = bool(WORD.search(current_text) or (owner and owner_case_intent(current_text)))''')
edit(g,'= envelope(payload, self.trusted_prefixes)',"""= envelope(
                    payload, self.trusted_prefixes, owner=(account.get('canonical_owner') is True or
                                                           account.get('privacy_only') is True))""")
edit(g, "                canonical_owner=canonical,", """                canonical_owner=canonical,
                # A missing binding may quarantine a request, never grant access.
                privacy_only=material['principal'] == 'luiz',""")
edit(g,"VERSION='jev-office-gateway/2.1'","VERSION='jev-office-gateway/2.2'")
web='iald_web_server.py'
edit(web,'        current_messages = app_memory.project_messages(current_messages)',"""        # Preserve one input snapshot across a signed tool exchange. The ledger
        # still receives every result; each result follows its own call in full.
        # Reproject on the next human turn, never rewrite a signed prefix in place.
        if not loop_count or getattr(motor, 'provedor', None) not in ('openai', 'claude'):
            current_messages = app_memory.project_messages(current_messages)""")
mot='iald_motores.py'
edit(mot,'def chat_thinking_effort(cfg, modelo):',depth+'def chat_thinking_effort(cfg, modelo):')
edit(web,'        if routing_instruction and task_scope is None: instrucao += \'\\n\'+routing_instruction',"""        deepen = responses and iald_motores.depth_request(texto_ultima)
        if deepen:
            instrucao += '\\n' + iald_motores.DEPTH_GUIDE
        if routing_instruction and task_scope is None: instrucao += '\\n'+routing_instruction""")
edit(web,'        if not claude and not base.get("reasoning_effort"):',"""        if deepen:
            if not iald_motores.has_depth_context(mensagens, para_openai):
                return _sse_aviso("A resposta anterior não coube nesta consulta. Indique o trecho a aprofundar.", "pedido_invalido")
            if base.get("reasoning_effort") in ("low", "medium"):
                base["reasoning_effort"] = "high"
        if not claude and not base.get("reasoning_effort"):""")
edit(web,'        # MODERAÇÃO de todo o texto do cliente que vai nesta chamada (MÉDIO 1): o perfil e cada',"""        if deepen and descartadas_saldo and not iald_motores.has_depth_context(mensagens, para_openai):
            return _aviso_limite("O saldo atual não comporta o contexto anterior para aprofundar.", campo_saldo, user, registro, motor)
        # MODERAÇÃO de todo o texto do cliente que vai nesta chamada (MÉDIO 1): o perfil e cada""")
diff='';rows=[]
for k,new in files.items():
 src=a/k;dest=stage/k;old=read(src)
 compile(new,k,'exec')
 diff+=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=k,tofile=label+'/'+k))
 raw=src.read_bytes()
 assert raw==old.encode() or raw==old.replace('\n','\r\n').encode()
 put(dest,new if raw==old.encode() else new.replace('\n','\r\n'))
 rows.append(dict(key=k,before=sha(src),after=sha(dest),source=str(dest)))
put(w/(label+'.json'),rows);put(w/(label+'.diff'),diff)
print(label,len(diff),[i['key'] for i in rows])