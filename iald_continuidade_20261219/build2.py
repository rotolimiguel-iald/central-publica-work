from pathlib import Path
import sys,os,hashlib,re,datetime,json,time,subprocess,uuid
base=Path('C:/IALD');c=base/'Central de Patentes';a=base/'projetos_pyhton/IALD';p=base/'PROGRAMA_IALD';m=base/'MEMORIA_IALD';mp=base/'MAPA_DE_ROTAS';prev=c/'work/iald_luna_flash_20261219';w=c/'work/iald_continuidade_20261219';u='F9.APP_CONTINUIDADE_20261219';who='codex-app-piloto-01a094df';stack=c/'Chatgpt/IALD_ORQUESTRACAO_20260923'
def read(f):return Path(f).read_text('utf-8-sig')
def j(f):return json.loads(read(f))
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def run(f,*args,data=None,limit=910):
 r=subprocess.run([sys.executable,*(['-I'] if str(f)==str(w/'install.py') else []),'-B','-X','utf8',str(f),*map(str,args)],input=json.dumps(data) if data else None,capture_output=True,encoding='utf8')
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

label='stage2'
private_rules="\n# Local privacy boundary, before ACOM, public routing or any model. The trigger\n# changes the domain only. It never authenticates a user or executes an order.\n_CASE_NUMBER = re.compile(r'(?<!\\d)\\d{7}[-. ]?\\d{2}[. ]?\\d{4}[. ]?\\d[. ]?\\d{2}[. ]?\\d{4}(?!\\d)')\n_STATUS = re.compile(r'\\b(?:situacao|status|andamento|movimentacoes|movimentacao|tramite|tramitacao|'\n                     r'como (?:esta|anda|ficou|vai)|em que (?:pe|fase)|prazo|atualizacao|ultim[oa]s? atos?)\\b')\n_FILE = re.compile(r'\\b(?:processos?|autos|casos?|acoes judiciais|acao judicial|execucao judicial|inventario|cumprimento de sentenca)\\b')\n_LEGAL = re.compile(r'\\b(?:execucao|ajuizad[oa]|ajuizei|autos|judicial|judiciais|tribunal|'\n                    r'comarca|vara|reu|embargos|inventariante|sentenca|condominio|peticao|intimacao|exequente|'\n                    r'processual|movimentacao processual|cumprimento de sentenca|penhora|liminar|honorarios)\\b')\n_FILE_LOOKUP = re.compile(r'\\b(?:consult[ae]|consultar|confira|busque|pesquise|localize|acesse|procure|verifique|veja|leia)\\b')\n_TECHNICAL = re.compile(r'\\b(?:cpu|gpu|cuda|pid|thread|kernel|linux|windows|computador|python|script|'\n                        r'programa|servidor|software|treinamento|um\\.py|lean4?|tgl|bancada|compilacao)\\b')\n\n\ndef owner_case_intent(text):\n    \"\"\"High-specificity local hints from a canonical owner's human text.\"\"\"\n    q = ' '.join(text.split())\n    if _CASE_NUMBER.search(q) or re.match(r'^ordem do operador\\b', q):\n        return True\n    if (SOURCE_PRIVATE.search(q) and not _TECHNICAL.search(q)) or re.search(r'\\b(?:meu|nosso) acervo (?:juridico|de processos)\\b', q):\n        return True\n    if not _FILE.search(q):\n        return False\n    if re.search(r'\\b(?:processo|autos|caso) (?:n[ºo°.]? *|numero *)?\\d{5,}\\b', q):\n        return True\n    if _TECHNICAL.search(q) and not re.search(r'\\b(?:judicial|judiciais|autos|vara|tribunal|penhora|processual|sentenca|inventariante|condominio|exequente)\\b', q):\n        return False\n    concrete = re.search(r'\\b(?:do|no|deste|desse|naquele|nesse|neste) (?:processo|caso|inventario)\\b'\n                         r'|\\b(?:autos|processo|caso) (?:do|da|dos|das|contra|em que|que|de execucao)\\b', q)\n    return bool((_STATUS.search(q) or _FILE_LOOKUP.search(q)) and\n                (concrete or _LEGAL.search(q)) and not re.search(\n                    r'\\b(?:qualquer|hipotetico|ficticio|em geral|em tese|como funciona|o que e)\\b', q))\n\n\n"
depth="DEPTH_GUIDE = (\n    \"Quando o usuário pedir aprofundamento, retome o resultado relevante da conversa, \"\n    \"identifique qual etapa ainda exige justificativa e desenvolva a dedução com hipóteses, \"\n    \"passos verificáveis e uma checagem do resultado. Use as fontes necessárias quando disponíveis. \"\n    \"Distinga o que foi demonstrado do que permanece aberto. Não repita apenas o resumo. \"\n    \"Se o referente indispensável estiver ausente, peça o trecho em vez de inventá-lo.\"\n)\n\n\ndef depth_request(text):\n    if not isinstance(text, str):\n        return False\n    return bool(re.search(r\"\\b(?:aprofund(?:e|ar|a|ando|emos|amento)\\w*|deduz(?:a|ir)|\"\n                          r\"dedu[cç][ãa]o|deriv(?:e|a[cç][ãa]o)|demonstre|explique (?:melhor|em detalhes)|\"\n                          r\"desenvolva (?:mais|a demonstra[cç][ãa]o)|passo a passo)\\b\", text, re.I))\n\n\ndef has_depth_context(original, kept):\n    \"\"\"A follow-up should not silently lose its immediate prior answer.\"\"\"\n    history = [m for m in original if isinstance(m, dict) and m.get('role') in ('user', 'assistant')]\n    if len(history) < 2 or history[-2].get('role') != 'assistant':\n        return True\n    return len(kept) >= 2 and kept[-2].get('role') == 'assistant' and (\n        len(history) < 3 or history[-3].get('role') != 'user' or\n        len(kept) >= 3 and kept[-3].get('role') == 'user')\n\n\n"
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
                    payload, self.trusted_prefixes, owner=account.get('canonical_owner') is True)""")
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