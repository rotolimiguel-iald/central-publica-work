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

from flask import Flask,request,session,g,Response,jsonify
import iald_chat_jobs as jobs,tempfile
from unittest.mock import patch
include(code,['_api_post_with_wallet','_medir_saida_sse','_identificar_resposta'])
app_router.AUTO='auto';r2_chat=NS(KEY='r2');app_providers=NS(MODELS=())
iald_motores.CLAUDE='claude';iald_motores.OPENAI='openai'
MEMORIA_OP_AVAILABLE=False
_local_operator_request=lambda:False
load_users=lambda:{}
_alerta_saldo_operador=lambda *a:None
APP_EVALUATION=NS(observe=lambda source,*a,**kw:source)
HolographicMemory=NS(CPT=2.91)
_contabilizar_uso=Mock()
USER='luiz'
kernel_text=(app/'app/kernel_prompt_loja.js').read_text('utf8').split('export const SYSTEM_PROMPT_LOJA = ',1)[1].strip()
kernel=re.sub(r'/no_think\s*$','',json.loads(kernel_text.rstrip(';')))
fl=Flask(__name__)
fl.secret_key=os.urandom(32)
tools=[]
original_execute=execute_public_tool
def local_only(name,args,**kwargs):
    if name=='consultar_acervo':return original_execute(name,args,**kwargs)
    return 'Teste isolado. Apenas ferramentas do acervo científico da edição ativa.'
execute_public_tool=local_only
real_science_tool=_science_tool
def _science_tool(snapshot,fallback,name,args,**kwargs):
    result=real_science_tool(snapshot,fallback,name,args,**kwargs)
    tools.append((name,json.loads(result).get('status') if name in ('search_tgl','fetch_tgl') else len(result),hashlib.sha256(json.dumps(args,sort_keys=True).encode()).hexdigest()[:12]))
    return result
profile=ScienceSnapshot.capture(app/'iald_nucleo_fixo.json')
_capture_science=lambda:profile
requests_sent=[]
originalpost=_p10_post
def _p10_post(url,**kwargs):
    body=kwargs['json']
    assert url=='http://127.0.0.1:18855/v1/chat/completions' and body['model']==_P10_ALIAS
    meta=dict(prompt_present=profile.native_prefix in body['messages'][0]['content'],tools=len(body.get('tools') or []),thinking=body['chat_template_kwargs']['enable_thinking'])
    meta['skipped_duplicate']=any('DUPLICATE_NOT_EXECUTED' in str(x.get('content','')) for x in body['messages'] if x['role']=='tool')
    requests_sent.append(meta)
    if len(requests_sent)==1:
        meta.update(fixture='simulated empty stop',finish='stop',output_tokens=0)
        r=req_lib.Response()
        r.status_code=200
        r._content_consumed=True
        r.headers['Content-Type']='text/event-stream'
        r._content=b'data: {"choices":[{"index":0,"finish_reason":"stop","delta":{}}]}\n\ndata: [DONE]\n\n'
        return r
    assert len(requests_sent)==2 and not meta['thinking'] and not meta['tools']
    assert 'Não declare que uma significância' in body['messages'][0]['content']
    meta['scope_instruction']=True
    r=originalpost(url,**kwargs)
    stream=r.iter_lines
    def observer(*args,**kw):
        for line in stream(*args,**kw):
            if line.startswith(b'data: ') and line.strip()!=b'data: [DONE]':
                chunk=json.loads(line[6:])
                for item in chunk.get('choices',[]):
                    meta['thought_chars']=meta.get('thought_chars',0)+len(item['delta'].get('reasoning_content') or '')
                    if item.get('finish_reason'):
                        meta['finish']=item['finish_reason']
                        meta['output_tokens']=chunk.get('timings',{}).get('predicted_n')
            yield line
    r.iter_lines=observer
    return r
def turn(msgs,seq):
    start=time.monotonic()
    data=dict(messages=msgs,stream=True,iald_mode='think',iald_surface='app',model='qwen3',temperature=.7,max_tokens=8192)
    binding=app_memory.begin(home,'synthetic','conv'+mode,msgs,'job_'+uuid.uuid4().hex)
    events=[]
    with fl.test_request_context('/v1/chat/completions',method='POST',json=data), app_memory.bound(binding):
        session['username']=USER
        session['app_surface']=True
        resp=_api_post_with_wallet('chat/completions')
        if not isinstance(resp,Response):raise RuntimeError(str(resp[1]))
        assert resp.status_code==200
        try:
            for sse in jobs.sse_events(resp.response):
                events.append(json.loads(sse) if sse!='[DONE]' else dict(done=True))
        finally:resp.close()
    out=''.join(ch.get('delta',{}).get('content') or '' for evt in events for ch in evt.get('choices',[]))
    result=dict(sha=hashlib.sha256(code.read_bytes()).hexdigest(),model=events[0].get('iald_modelo'),time=round(time.monotonic()-start,3),
        phases=[e['iald_status']['fase'] for e in events if 'iald_status' in e],issues=[jobs.stream_issue(e) for e in events if jobs.stream_issue(e)],
        done=events[-1].get('done',False),tools=tools[:],chars=len(out),answer=out[:1350],requests=requests_sent[:],source='simulated first stop and real P10 final writing phase; isolated principal and storage; real Qwen4 and retail system prompt')
    print({k:v for k,v in result.items() if k!='answer'},flush=True)
    with (w/(mode+str(seq)+'.json')).open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
    return out
with tempfile.TemporaryDirectory(prefix='nq') as d:
    home=Path(d);app_memory._SHARED_ROOT=home/'state'
    msgs=[dict(role='system',content=kernel),dict(role='user',content='IALD, apresente-se.')]
    if 'calc' in mode:msgs[-1]['content']='Quanto é 43 mais 28? Responda só com o número.'
    if 'pair' in mode:
        answer=turn(msgs,1)
        assert answer and 'IALD' in answer
        requests_sent.clear();tools.clear()
    else:
        answer=json.loads((w/'pairshort3_1.json').read_bytes())['answer']
    question='Qual é a importância da obra para a TGL?' if 'short' not in mode else 'Qual é a importância da obra?'
    msgs.extend([dict(role='assistant',content=answer),dict(role='user',content=question)])
    turn(msgs,2)
