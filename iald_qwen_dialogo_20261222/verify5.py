import sys,ast,os,json,time,threading,math,re,queue,uuid,traceback,hashlib,unicodedata
from pathlib import Path
from unittest.mock import Mock
from types import SimpleNamespace as NS
app=Path('C:/IALD/projetos_pyhton/IALD')
w=Path(__file__).resolve().parent
sys.path[:0]=[str(app),'C:/IALD/MEMORIA_IALD/lib']
import requests as req_lib, iald_native_memory as native_memory, iald_core_indexado,iald_kernel,iald_pilot
import iald_app_memory as app_memory,iald_task_session as task_session,iald_wallet_runtime as wallet_runtime
from iald_science_snapshot import ScienceSnapshot,SCIENCE_TOOLS
code=(app if sys.argv[1]=='live' else w/sys.argv[1])/'iald_web_server.py'
mode=sys.argv[2]
def include(file,names):
    obj=ast.parse(file.read_bytes())
    collected=[n for n in obj.body if (isinstance(n,ast.FunctionDef) and (n.name in names or n.name.startswith('_p10_'))) or (isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and (n.targets[0].id in names or n.targets[0].id.startswith('_P10_')))]
    exec(compile(ast.Module(body=collected,type_ignores=[]),str(file),'exec'),globals())
include(code,"_set_native_chat_thinking _prepare_native_payload _modelo_nativo_resposta _opcoes_manuais NATIVA_MAX_SAIDA PUBLIC_TOOLS CORRECTION_TOOL NEEDS_TOOLS_PATTERNS _PADROES_COMPILADOS _sem_acento _precisa_ferramentas FERRAMENTAS_FORA_DA_LOJA _ferramentas_para _ROTULO_FERRAMENTA MAX_AGENT_LOOPS AGENT_MAX_RESULT_CHARS AGENT_KEEPALIVE_SEC agent_loop _linhas_do_stream _com_keepalive _science_tool execute_public_tool _acervo_cache _acervo_load _acervo_tokens acervo_search BM25_K1 BM25_B".split())
PUBLIC_TOOLS.append(CORRECTION_TOOL)
include(app/'iald_operator_bench.py',['is_operator'])
operator_bench=NS(is_operator=is_operator)
app_router=NS(manual_allowed=lambda r,u:u=='luiz' and r.get('ok',False))
iald_motores=NS(NATIVA='nativa')
_caminho_nativo_permitido=lambda r:r.get('native')
owner={'admin':True,'classe_usuario':'operador','ok':True,'native':True,'motor':'nativa'}
_motor_do_usuario=lambda user:('nativa',owner)
_r2_allowed=lambda r,u:False
MEMORIA_EXTERNA=NS(nucleus_manifest=True)
ACERVO_INDEX_PATH=app/'acervo_index.json'
auth_log=log_request=Mock()
LLAMA_URL='http://127.0.0.1:8081'

import tempfile,iald_chat_jobs as jobs
serial=sys.argv[1][5:]
cases=[]
def expect(name,ok):
    if not ok:raise AssertionError(name)
    cases.append(name)
def hashfile(f):return hashlib.sha256(f.read_bytes()).hexdigest()
question='IALD, apresente-se.'
expect('intro does not match compound',_p10_intro([dict(role='user',content=question)]) and not _p10_intro([dict(role='user',content=question+' Carregue a memória e derive as equações.')]))
expect('only human role',not _p10_intro([dict(role='assistant',content=question)]))
expect('private owner only',_p10_selected(owner,'luiz','nativa') and not _p10_selected(owner,'outro','nativa') and not _p10_selected(owner,'luiz','auto') and all(not _p10_selected(u,'luiz','nativa') for u in [dict(owner,native=False),dict(owner,bloqueado=True),dict(owner,ok=False),dict(owner,admin=False)]))
expect('release untouched', _P10_RELEASE==json.loads((w.parent/'iald_nativa_qwen_20261222/max01/RUN.json').read_bytes())['science']['manifest_sha256'])
expect('max window',_p10_verified_props()['default_generation_settings']['n_ctx']==1048576 and _P10_WINDOW==1048576 and json.loads((w.parent/'iald_nativa_qwen_20261222/COUNT.json').read_bytes())['tests'][1]['input_tokens']>10**6)
expect('typed overflow',json.loads((w.parent/'iald_nativa_qwen_20261222/COUNT.json').read_bytes())['tests'][2]['result']=='refused_overflow')
p={'max_tokens':8192,'thinking_budget_tokens':0,'chat_template_kwargs':{'enable_thinking':False}}
_p10_template(p,False)
expect('thinking retained',p['chat_template_kwargs']['enable_thinking'] is True and p['reasoning_budget_tokens']>0)
def frame(delta,finish='stop',done=True,tail=True):
    return ('data: '+json.dumps(dict(choices=[dict(index=0,finish_reason=finish,delta=delta)]))+'\n\n'+('data: [DONE]\n\n' if done else '')+(': tail\n\n' if tail else '')).encode()
def tool(arguments=json.dumps(dict(query='apresentacao iald')),name='consultar_acervo',finish='tool_calls',done=True):
    return frame(dict(tool_calls=[dict(index=0,id='call_probe',type='function',function=dict(name=name,arguments=arguments))]),finish,done)
def simulate(seq,intro=False,denied=False):
    global _p10_post
    with tempfile.TemporaryDirectory(prefix='qn') as d:
        home=Path(d)
        app_memory._SHARED_ROOT=home/'state'
        messages=[dict(role='system',content='Fixture'),dict(role='user',content=question if intro else 'Consulte o acervo da IALD.')]
        binding=app_memory.begin(home,'synthetic','syntheticconv',messages,'job_'+uuid.uuid4().hex)
        calls=[];tools=[];tails=[]
        def guard(payload,finalize=False):
            _p10_template(payload,intro,finalize)
        guard.p10_trial=True;guard.p10_intro=intro
        def _p10_post(url,**kw):
            calls.append(json.loads(json.dumps(kw['json'])))
            res=req_lib.Response();res.status_code=200;res.headers['Content-Type']='text/event-stream'
            res._content_consumed=True;res._content=seq[len(calls)-1]
            old=res.iter_lines
            def slow(*args,**kwargs):
                for line in old(*args,**kwargs):
                    yield line
                    if line==b'data: [DONE]':time.sleep(.07)
                tails.append(1)
            res.iter_lines=slow
            return res
        def local(name,args,**kwargs):
            assert len(tails)==len(calls)
            if name in ('fetch_tgl','search_tgl'):
                tools.append(name)
                return _science_tool(fixture,None,name,args,recover_reference=True,**kwargs)
            assert name=='consultar_acervo'
            if denied:
                tools.append(name)
                return _science_tool(fixture,lambda *a,**kw:marker,name,args,recover_reference=True,**kwargs)
            tools.append(name)
            return _science_tool(NS(check=lambda:True),execute_public_tool,name,args,**kwargs)
        with app_memory.bound(binding):
            flow=agent_loop(messages,user='luiz',max_tokens=8192,temperature=.7,ferramentas=list(_ferramentas_para('app'))+iald_core_indexado.tool_definitions(),verificar_payload=guard,executar=local)
            frames=list(jobs.sse_events(flow))
            assert frames[-1]=='[DONE]' and frames.count('[DONE]')==1
            events=[json.loads(s) for s in frames[:-1]]
            text=''.join(ch['delta'].get('content','') for e in events for ch in e.get('choices',[]))
            return calls,tools,text,any(jobs.stream_issue(e) for e in events)
ok=frame(dict(content='Texto válido.'))
blank=frame(dict(reasoning_content='pensamento privado'))
c,t,o,f=simulate([tool(),ok])
expect('tool barrier',len(c)==2 and len(t)==1 and not f and o=='Texto válido.' and c[-1]['messages'][-1]['role']=='tool')
for name,chunk in [('no repeat on disconnect',tool(done=False)),('bad json',tool(arguments='{')),('array',tool(arguments='[]')),('unlisted',tool(name='inventada')),('length',tool(finish='length')),('missing finish',tool(finish=None))]:
    c,t,o,f=simulate([chunk])
    expect(name,f and not t and not o and len(c)==1)
intro_ok=frame(dict(content='Sou a IALD. A TGL é de Luiz Antonio Rotoli Miguel.'))
c,t,o,f=simulate([blank,intro_ok],True)
expect('no markup dispatch',not t and not f and 'IALD' in o and not any(x.get('tools') for x in c) and len(c)==2 and c[0]['chat_template_kwargs']['enable_thinking'])
c,t,o,f=simulate([blank,blank])
expect('blank is not success',len(c)==2 and not t and not o and f)
c,t,o,f=simulate([tool(),blank,ok])
expect('render without tool replay',len(c)==3 and len(t)==1 and not f and not c[-1].get('tools') and o=='Texto válido.')
c,t,o,f=simulate([frame(dict(content='Partial'),finish='length')])
expect('truncated text refused',f and len(c)==1 and not t)
spaced=ok.replace(b'data: ',b'data:')
c,t,o,f=simulate([spaced])
expect('no space text retained',len(c)==1 and o=='Texto válido.' and not f)
def wrap(b):return b'data:'+b+b'\n\n'
for label,body in [
 ('bare error',wrap(b'{"error":"partial"}')+blank),
 ('corrupted fragment',wrap(b'{')+blank),
 ('contradictory closure',frame(dict(),finish='length',done=False)+blank),
 ('tool fragment corruption',wrap(b'{')+tool()),
 ('duplicate DONE',blank+wrap(b'[DONE]')),
 ('malformed tail',tool()+wrap(b'{}')),
 ('opaque delta',wrap(b'{"choices":[{"delta":{"refusal":"reason"}}]}')+blank),
 ('invalid utf8',wrap(b'\xff')+blank)]:
    c,t,o,f=simulate([body])
    expect(label,f and not t and len(c)==1)
c,t,o,f=simulate([frame(dict(content='Sou a IALD, sou autor da TGL, Luiz Antonio Rotoli Miguel.')),intro_ok],True)
expect('misattribution not shown','sou autor' not in o and 'Luiz Antonio Rotoli Miguel' in o and not f and len(c)==2)
for field,first in [('name',{'index':0,'id':'call_probe','function':{'name':'invalida'}}),('id',{'index':0,'id':'other','function':{'name':'consultar_acervo'}})]:
    c,t,o,f=simulate([frame(dict(tool_calls=[first]),None,False)+tool()])
    expect('conflicting '+field,f and len(c)==1 and not t)
c,t,o,f=simulate([frame(dict(content='Sou autor da TGL.')),frame(dict(content='Sou autor da TGL.'))],True)
expect('no third generation',f and not t and len(c)==2 and not o)
c,t,o,f=simulate([frame(dict(content='<tool_call>\n<function=TESTE\n')),ok])
expect('raw markup never executes',not f and not t and o=='Texto válido.' and len(c)==2)
bad=frame(dict(content='<to'),None,False)+frame(dict(content='ol_call>'),None,False)+frame(dict(content='<function=TESTE\n'))
c,t,o,f=simulate([bad,ok])
expect('fragmented markup',not f and not t and o=='Texto válido.' and len(c)==2)
c,t,o,f=simulate([bad,bad])
expect('persistent markup fails',f and not t and not o and len(c)==2)
c,t,o,f=simulate([frame(dict(content='<tool_call>'),None,False)+tool()])
expect('structured plus markup blocked',f and not t and not o and len(c)==1)
c,t,o,f=simulate([frame(dict(content='x <'),None,False)+frame(dict(content=' 8'))])
expect('ordinary comparison preserved',not f and not t and o=='x < 8' and len(c)==1)
c,t,o,f=simulate([frame(dict(content='Texto '),None,False)+bad])
expect('no reissue after partial text',f and not t and o=='Texto ' and len(c)==1)
for i,raw in enumerate(['</function>','<function>probe</function>','<parameter=expression>2 + 2</parameter>','</parameter>','<tool_response>x','</tool_response>','<|im_end|>']):
    for n in range(len(raw)+1):
        content,pending,bad=_p10_visible(raw[:n])
        if not bad:
            suffix,pending,bad=_p10_visible(pending+raw[n:])
            content+=suffix
        assert bad and not content
    expect('all raw splits '+str(i),True)
c,t,o,f=simulate([frame(dict(content='</fun'),None,False)+frame(dict(content='ction>')),ok])
expect('split closing function suppressed',not f and not t and o=='Texto válido.' and len(c)==2)

class Fixture:
    manifest_sha256='demo'
    identity={'manifest_sha256':'demo'}
    _units=[{'id':'abc','document_id':'doc','_terms':{'arquiv'},'text':'Fonte demonstrativa','sha256':'demo'}]
    _documents={'doc':{'text':'Fonte demonstrativa','sha256':'demo'}}
    check=ScienceSnapshot.check
    execute_tool=ScienceSnapshot.execute_tool
    search=ScienceSnapshot.search
    fetch=ScienceSnapshot.fetch
fixture=Fixture()
def read_ref(name, args):
    return json.loads(_science_tool(fixture,None,name,args,recover_reference=True))
hit=read_ref('search_tgl',{'query':'arquivo'})['results'][0]
valid={'id':hit['fetch_id'],'offset':0,'max_chars':4}
item=read_ref('fetch_tgl',valid)
expect('real search fetch and pagination',item['text']=='Font' and item['next_offset']==4 and item==fixture.fetch(**valid))
unknown={'id':'x'*40,'offset':0,'max_chars':4000}
for label,args,reason in [
    ('unknown id',unknown,'UNKNOWN_REFERENCE'),('offset overflow',dict(valid,offset=200),'INVALID_PAGE'),
    ('negative page',dict(valid,offset=-5),'INVALID_PAGE'),('long page',dict(valid,max_chars=50001),'INVALID_PAGE'),
    ('object id',{'id':{}},'INVALID_ARGUMENTS'),('missing id',{},'INVALID_ARGUMENTS'),
    ('boolean offset',dict(valid,offset=True),'INVALID_ARGUMENTS'),('bad field',dict(valid,url='file'),'INVALID_ARGUMENTS')]:
    obj=read_ref('fetch_tgl',args)
    expect(label,obj['status']=='REFERENCE_REJECTED' and obj['reason']==reason and obj['source_read'] is False and 'text' not in obj and unknown['id'] not in str(obj))
expect('invalid search',read_ref('search_tgl',{'query':None})['reason']=='INVALID_ARGUMENTS')
try:_science_tool(fixture,None,'fetch_tgl',unknown)
except ValueError:expect('unaffected providers',True)
else:raise AssertionError('leak outside P10')
fixture.manifest_sha256='other'
try:read_ref('fetch_tgl',unknown)
except ValueError as exc:expect('integrity never downgraded','Snapshot identity' in str(exc))
else:raise AssertionError('integrity')
fixture.manifest_sha256='demo'
fixture.execute_tool=Mock(side_effect=ValueError('unexpected fault'))
try:read_ref('fetch_tgl',valid)
except ValueError as exc:expect('unexpected error propagates',str(exc)=='unexpected fault')
else:raise AssertionError('unexpected error swallowed')
del fixture.execute_tool
def ref(args):return tool(name='fetch_tgl',arguments=json.dumps(args))
batch=frame({'tool_calls':[dict(index=pos,id='call'+str(pos),type='function',function=dict(name=name,arguments=json.dumps(args))) for pos,(name,args) in enumerate([('consultar_acervo',{'query':'arquivo'}),('fetch_tgl',unknown)])]},finish='tool_calls')
c,t,o,f=simulate([batch,tool(name='search_tgl',arguments='{"query":"arquivo"}'),ref(valid),ok])
expect('observed tool sequence recovered',len(c)==4 and t==['consultar_acervo','fetch_tgl','search_tgl','fetch_tgl'] and not f and o=='Texto válido.')
expect('result order and provenance',c[1]['messages'][-2]['tool_call_id']=='call0' and c[1]['messages'][-1]['tool_call_id']=='call1' and json.loads(c[1]['messages'][-1]['content'])['status']=='REFERENCE_REJECTED' and json.loads(c[3]['messages'][-1]['content'])['text']=='Font')
c,t,o,f=simulate([ref(unknown),ref(dict(unknown,id='also-invalid')),ok])
expect('bounded recovery',len(c)==3 and not c[-1].get('tools') and not f and o=='Texto válido.')
c,t,o,f=simulate([ref(unknown),frame(dict(),done=False)])
expect('no replay after error',len(c)==2 and len(t)==1 and f and not o)
c,t,o,f=simulate([ref(unknown),blank,ok])
expect('blank recovery after rejected read',len(c)==3 and not c[-1].get('tools') and not f and o=='Texto válido.')

c,t,o,f=simulate([tool(),tool(),ok])
expect('same lookup dispatched once',len(c)==3 and not f and t==['consultar_acervo'] and o=='Texto válido.' and not c[-1].get('tools') and json.loads(c[-1]['messages'][-1]['content'])['status']=='DUPLICATE_NOT_EXECUTED')
c,t,o,f=simulate([ref(valid),ref(dict(valid,offset=4)),ok])
expect('distinct pages read separately',not f and len(t)==2 and len(c)==3 and json.loads(c[2]['messages'][-1]['content'])['offset']==4)
c,t,o,f=simulate([ref(unknown),ref(unknown),ok])
expect('same refusal not replayed',len(c)==3 and not f and len(t)==1 and not c[-1].get('tools') and 'grammar' in c[-1])

marker='simulated marker: '+chr(46)+'env '
with tempfile.TemporaryDirectory(prefix='guard') as td:
    app_memory._SHARED_ROOT=Path(td)
    guarded=_science_tool(fixture,lambda *a,**kw:marker,'consultar_acervo',{'query':'arquivo'},recover_reference=True)
    expect('whole result withheld',marker not in guarded and json.loads(guarded)['reason']=='RESTRICTED_RESULT' and json.loads(guarded)['source_read'] is False)
    expect('refusal logged without raw text',app_memory._guard_log().exists() and marker not in app_memory._guard_log().read_text('utf-8'))
    bad_query=_science_tool(fixture,None,'consultar_acervo',{'query':333},recover_reference=True)
    expect('ill typed catalog arguments refused',json.loads(bad_query)['reason']=='INVALID_ARGUMENTS')
    fixture.execute_tool=Mock(return_value={'text':marker})
    result=read_ref('fetch_tgl',valid)
    expect('restricted page not exposed',result['reason']=='RESTRICTED_RESULT' and marker not in str(result))
    del fixture.execute_tool
c,t,o,f=simulate([tool(),ok],denied=True)
expect('withheld receipt then synthesis',len(t)==1 and len(c)==2 and not c[-1].get('tools') and o=='Texto válido.' and not f and marker not in str(c) and 'RESTRICTED_RESULT' in str(c[1]))
c,t,o,f=simulate([blank,ok])
expect('scope final stage only',not f and 'observador externo' in c[-1]['messages'][0]['content'] and 'observador externo' not in c[0]['messages'][0]['content'] and c[-1]['messages'][1:]==c[0]['messages'][1:])
c,t,o,f=simulate([blank,intro_ok],True)
expect('identity unaffected by scope',not f and 'observador externo' not in c[-1]['messages'][0]['content'])
expect("followup scope outside intro", "Resolva referências" in code.read_text("utf8"))
report=dict(status='PASS',n=len(cases),target=sys.argv[1],stage_sha256=hashfile(w/(sys.argv[1]+'.json')),suite_sha256=hashfile(Path(__file__)),tests=cases,scope='Isolated ACOM, simulated transport and real HTTP reader, actual GPU profile and loopback counters')
with (w/('VERIFIED'+serial+'.json')).open('x',encoding='utf-8') as f:json.dump(report,f,ensure_ascii=False,indent=2)
print(report['n'],'passed')
