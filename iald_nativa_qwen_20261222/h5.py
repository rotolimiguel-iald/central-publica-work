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
question='IALD, apresente-se.'
messages=[dict(role='user',content='Consulte o acervo da IALD.' if mode=='mock' else question)]
import tempfile
store_home=tempfile.TemporaryDirectory(prefix="qn")
home=Path(store_home.name)
app_memory._SHARED_ROOT=home/'state'
binding=app_memory.begin(home,'synthetic','syntheticconv',messages,'job_'+uuid.uuid4().hex)
tool_names=[]
def local_only(name,args,**kwargs):
    tool_names.append(name)
    print('tool',name,flush=True)
    if name not in SCIENCE_TOOLS and (mode!='mock' or name!='consultar_acervo'):return "Use search_tgl e fetch_tgl."
    return _science_tool(snapshot,execute_public_tool,name,args,**kwargs)
with app_memory.bound(binding):
    if mode=='mock':
        snapshot=NS(check=lambda:True)
        def guard(payload):pass
        guard.p10_trial=True
        deltas=iter([dict(tool_calls=[dict(index=0,id='call_probe',type='function',function=dict(name='consultar_acervo',arguments=json.dumps(dict(query='apresentacao iald'))))]),dict(content='teste')])
        def _p10_post(*args,**kw):
            r=req_lib.Response();r.status_code=200;r.headers['Content-Type']='text/event-stream';r._content_consumed=True
            d=next(deltas)
            r._content=('data: '+json.dumps(dict(choices=[dict(index=0,finish_reason='tool_calls' if 'tool_calls' in d else 'stop',delta=d)]))+'\n\ndata: [DONE]\n\n').encode()
            return r
        tools=_ferramentas_para('app')
    else:
        snapshot=ScienceSnapshot.capture(app/'iald_nucleo_fixo.json')
        payload,tools,guard=_prepare_native_payload(dict(messages=messages,max_tokens=8192,temperature=.3),'app',science_snapshot=snapshot,trial_user='luiz')
        messages=payload['messages']
        print(guard(payload)['input_tokens'],len(tools),flush=True)
    real=_p10_post
    def _p10_post(url,**kw):
        req=kw['json']
        print('model',req['model'],req['chat_template_kwargs'],len(req.get('tools',[])),'sys_chars',len(req['messages'][0]['content']))
        resp=real(url,**kw)
        source=resp.iter_lines
        def observed(*ar,**kwargs):
            reasoning=visible=0
            for line in source(*ar,**kwargs):
                if line.startswith(b'data: ') and line.strip()!=b'data: [DONE]':
                    data=json.loads(line[6:])
                    for choice in data.get('choices',[]):
                        delta=choice['delta']
                        reasoning+=len(delta.get('reasoning_content') or '')
                        visible+=len(delta.get('content') or '')
                        if choice['finish_reason']:print('wire',reasoning,visible,choice['finish_reason'],data.get('timings',{}).get('predicted_n'),flush=True)
                yield line
        resp.iter_lines=observed
        return resp
    out=''
    start=time.monotonic()
    try:
        for event in agent_loop(messages,user='luiz',max_tokens=8192,temperature=.3,ferramentas=tools,verificar_payload=guard,executar=local_only):
            if event.startswith(':'):continue
            if '[DONE]' in event:print('DONE',flush=True);continue
            row=json.loads(event[5:])
            if 'iald_status' in row:print(row['iald_status']['fase'],flush=True)
            for ch in row.get('choices',[]):out+=ch.get('delta',{}).get('content') or ''
        print('chars',len(out),'preview',out[:300] if mode!='mock' else out=='teste',time.monotonic()-start)
    except Exception as ex:
        traceback.print_tb(ex.__traceback__,limit=18)
        print(type(ex).__name__,str(ex)[:95] if isinstance(ex,(NameError,TypeError,AttributeError,KeyError)) else '')
        raise SystemExit(1)
