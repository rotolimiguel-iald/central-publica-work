from pathlib import Path
import json, hashlib, difflib, sys
w=Path(__file__).resolve().parent
a=Path('C:/IALD/projetos_pyhton/IALD')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def new(f,data):
 if isinstance(data,str):data=data.encode('utf8')
 if f.exists():
  assert f.read_bytes()==data,f
  return
 tmp=f.with_suffix(f.suffix+'.part')
 with tmp.open('xb') as stream:stream.write(data)
 assert tmp.read_bytes()==data
 tmp.rename(f)
 assert f.read_bytes()==data
def change(t,x,y,num=1):
 assert t.count(x)==num,(t.count(x),x)
 return t.replace(x,y)
def build(dest):
 dest.mkdir(exist_ok=True)
 changes=[];diff=[]
 manifest=json.loads((w/'jev/manifest.json').read_bytes())
 for key in [*manifest,'iald_app_providers.py','iald_execution_guide.py','iald_task_policy.py']:
  live=a/key
  src=w/'jev/stage'/key if key in manifest else live
  before=sha(live) if live.exists() else None
  if key in manifest:
   assert before==manifest[key].get('original') and sha(src)==manifest[key]['stage']
  raw=src.read_bytes()
  text=raw.decode('utf8').replace('\r\n','\n')
  if key=='iald_task_policy.py':
   text=change(text,"TOOL_MANAGERS = frozenset(('mimo','openai','deepseek'", """# Current OpenAI Chat Completions connector runs in thinking mode.
# Luna rejects tools on this path. Keep text eligible, never weaken reasoning.
DEEPSEEK_REVISION = 'DeepSeek-V4.1-Flash-1214'
TOOL_MANAGERS = frozenset(('mimo','deepseek'""")
   text=change(text,"'source_tools':key!='kimi' and not worker","'source_tools':key not in ('kimi','openai') and not worker")
   text=change(text,"        if key=='kimi':item['retrieval']", """        if key=='deepseek':
            item.update(documented_revision=DEEPSEEK_REVISION, revision_basis='provider_alias_documentation',
                        provider_limits={'context_tokens':1048576,'max_output_tokens':393216},
                        thinking_modes=['max'],input_modalities=['text'],app_tool_limit_per_turn=4,
                        execution='bounded sequential tools, no parallel side effects')
        if key=='openai':
            item.update(retrieval='host_pre_retrieval_only', thinking_modes=['enabled'],
                        not_integrated=['tools_with_thinking_via_chat_completions'])
        if key=='kimi':item['retrieval']""")
   text=change(text,"        if key=='kimi':\n            result[key]+=", "        if key in ('kimi','openai'):\n            result[key]+=")
   text=change(text,"'openai':'general manager and existing research tools'", "'openai':'text reasoning and synthesis from provided sources'")
  elif key=='iald_execution_guide.py':
   text=change(text,'Derivations, algorithm alternatives and independent analysis; validate equations, units and generated code.', 'V4.1 Flash 1214 via deepseek-flash. Multi-step verification, structured retrieval and tool plans. Group at most 4 independent calls. The host enforces scopes and serial execution. Verify results.')
   text=change(text,"['general manager','research synthesis','requirements and review']", "['text reasoning','source synthesis','requirements and review']")
   text=change(text,'User-facing synthesis, source-based research and shared artifact workflows. Model ID comes from the server.', 'Answer from supplied material. Thinking via Chat Completions, no live tools or artifact creation.')
  elif key=='iald_app_providers.py':
   text=change(text,'import iald_routing_metrics as routing_metrics','import iald_routing_metrics as routing_metrics\nfrom iald_task_policy import DEEPSEEK_REVISION')
   text=change(text,"label='DeepSeek V4.1 Flash (1017)', model_version='DeepSeek-V4.1-Flash-1017'", """label='DeepSeek V4.1 Flash (1214)', model_version=DEEPSEEK_REVISION""")
   text=change(text,"price_verified_on='2026-10-21'","price_verified_on='2026-12-19'")
   text=change(text,'2026-10-17: API e tarifas inalteradas; ganhos de eficiência declarados pelo fornecedor','https://api-docs.deepseek.com/news/news261214/')
   text=change(text,"price_source=spec['price_source'], pricing_checked_at='2026-09-30',", """price_source=spec['price_source'], pricing_checked_at=spec.get('price_verified_on','2026-09-30'),
            documented_revision=spec.get('model_version'),""")
  elif key=='iald_auto_router.py':
   text=change(text,"and r.get('provider')==source and r.get('model')==model", """and r.get('provider')==source and r.get('model')==model
                and (source!='deepseek' or r.get('documented_revision')==task_policy.DEEPSEEK_REVISION)""")
   text=change(text,'Kimi has no interactive app tools;', 'Kimi and OpenAI have no interactive tools on the current transports;')
   text=change(text,"'openai': 'General conversation, concise explanations and everyday writing.'","'openai': 'Conversation using supplied material only; no live tools in thinking mode.'")
   text=change(text,'    if operator_context is not None:\n        if worker',"""    if pilot_pin:
        candidates=[key for key in candidates if key!='openai']
    if operator_context is not None:
        if worker""")
   text=change(text,"            if datetime.fromisoformat(row['utc']) < baseline:continue", """            if datetime.fromisoformat(row['utc']) < baseline:continue
            # During staging the previous process can legitimately finish older routes.
            if row.get('requested_model') is None and row.get('model')=='jev-1.13.0':continue""")
  elif key=='iald_web_server.py':
   text=change(text,'    opcoes.append({"id": "openai", "rotulo": iald_motores.rotulo_do_modelo(modelo_ext),','    opcoes.append({"id": "openai", "modelo": modelo_ext, "rotulo": iald_motores.rotulo_do_modelo(modelo_ext),')
   text=change(text,'        pilot_user=user if iald_pilot.allowed',"""        if _precisa_ferramentas(routing_prompt) or recovery.scope is not None:
            candidates=[key for key in candidates if key!='openai']
        pilot_user=user if iald_pilot.allowed""")
   text=change(text,"if task_scope is None and chosen not in ('kimi','nativa'):","if task_scope is None and chosen not in ('kimi','nativa','openai'):")
   text=change(text,'        if gratuito and not haiku and usar_agente and saldo_inicial is not None:',"""        if not claude and re.fullmatch(r'gpt-(?:5\\.6|6)-luna(?:-\\d{4}-\\d{2}-\\d{2})?', modelo):
            # Tool schemas plus reasoning cause a hard 400. Preserve the full
            # scientific prefix and host retrieval. Never silently disable thinking.
            if task_scope is not None:
                return _sse_aviso("Esta tarefa requer ferramentas. Use a IALD Automática.", "recurso_indisponivel")
            usar_agente = False
            instrucao += "\\nResponda com base no material fornecido. Sem ferramentas ao vivo neste turno. Se a tarefa exigir nova consulta, execução ou criação de arquivos, indique a IALD Automática. Não alegue ações que não executou."
        if gratuito and not haiku and usar_agente and saldo_inicial is not None:""")
  if key.endswith('.py'):compile(text,key,'exec')
  data=text.replace('\n','\r\n').encode() if raw.count(b'\r\n')>0 and raw.count(b'\r\n')==raw.count(b'\n') else text.encode()
  if key.endswith('.json'):assert data==(w/'JEV_PROBE.json').read_bytes()
  dst=dest/key
  new(dst,data)
  changes.append(dict(key=key,before=before,after=sha(dst),source=str(dst)))
  if before:diff.extend(difflib.unified_diff(live.read_text('utf8').splitlines(True),text.splitlines(True),fromfile='original/'+key,tofile='stage/'+key))
 new(dest.parent/(dest.name+'.diff'),''.join(diff))
 new(dest.parent/(dest.name+'.json'),json.dumps(changes,indent=2))
 print(len(changes),'files',len(diff),'diff lines')
if __name__=='__main__':build(w/sys.argv[1])
