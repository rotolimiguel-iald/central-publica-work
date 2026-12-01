"""Exercise candidate recovery and local capacity without any provider generation."""
import hashlib
from build import WORK, package, digest, dump, immutable, read, evidence
import iald_kernel
import iald_app_providers as shared
from iald_native_memory import check_text_window, _local_json
from iald_science_snapshot import ScienceSnapshot

snap = ScienceSnapshot.capture(package/'release.json')
identity = snap.check()
assert snap.routing_memory()[1]['release']==identity['release']=='v413'
assert snap.catalog.source_sha==identity['source_sha256']
documents=[]
for doc_id, doc in snap._documents.items():
    h=hashlib.sha256()
    offset=0
    while True:
        page=snap.fetch(doc_id,offset,50000)
        h.update(page['text'].encode())
        offset=page['next_offset']
        if offset is None:
            break
    assert h.hexdigest()==doc['sha256']
    documents.append({'id':doc_id,'sha256':h.hexdigest(),'bytes':doc['bytes']})
record = next(u for u in snap._units if u.get('label')=='h0dn_bg1_v411')
raw = read(package/'documents/resultado_publicado_integral.json')
assert __import__('json').loads(record['text'])['core']['h0dn_bg1_v411']==raw['core']['h0dn_bg1_v411']
delta=read(WORK.parents[1]/'custodia_v413_preparo_20nov/medicao_v413_contra_v412.json')
novelties={}
for label in delta['blocos_novos_desde_v412']['nomes']:
    topic,=[u for u in snap._units if u.get('label')==label]
    assert __import__('json').loads(topic['text'])['core'][label]==raw['core'][label]
    novelties[label]={'unit_id':topic['id'],'sha256':topic['sha256'],'chars':len(topic['text']),'json_pointer':topic['json_pointer']}
    assert snap.fetch(topic['id'])['sha256']==topic['sha256']
immutable(WORK/'NOVIDADES.json',dump({'identity':identity,'records':novelties,'scope':'Registros completos, com hipóteses, estatutos e limites da fonte selada.','comparison':evidence(WORK.parents[1]/'custodia_v413_preparo_20nov/medicao_v413_contra_v412.json')}))
queries = []
for q in ('H0DN BG1 h0dn_bg1_v411 Cefeidas livres','ponte_cook_levin_v413 operador_v413 identidade_preservada_v413','Qual o estatuto de H3?','Haja Luz'):
    got=snap.pre_retrieve([{'role':'user','content':q}])
    assert all(row['whole_unit'] for row in got['receipt']['units'])
    assert len(got['prompt'].encode())<=120000
    queries.append({'query':q,'source_ids':got['receipt']['source_ids'],'bytes':len(got['prompt'].encode()),'excluded':got['receipt']['budget_excluded_unit_ids']})
immutable(WORK/'RECOVERY.json',dump({'identity':identity,'documents':documents,'units':len(snap._units),'formal_files':len(snap.catalog.records),'queries':queries,'scope':'Round-trip paginado por SHA-256 e seleção local das unidades. A relevância científica requer revisão.'}))

messages=[{'role':'user','content':'Qual a versão científica carregada?'}]
tools=iald_kernel.tool_definitions()
native=snap.pre_retrieve(messages,max_bytes=20000)
payload={'model':'local','messages':[{'role':'system','content':snap.native_prefix+native['prompt']},*messages],'tools':tools,'max_tokens':4096}
metrics=check_text_window(payload,32768)
props = _local_json('http://127.0.0.1:8081','/props')
metrics['served_model'] = props.get('model_alias') or props.get('model_path') or props.get('default_generation_settings',{}).get('model')
metrics['fixture_window_basis'] = 'Comparação com o ensaio da v412 no piso de 32768; serving_window lida do servidor. A identidade servida só se atribui pelo campo observado.'
immutable(WORK/'NATIVE_ADMISSION.json',dump({'identity':identity,**metrics,'request_sha256':digest(dump(payload)),'retrieval_limit_bytes':20000,'retrieved_bytes':len(native['prompt'].encode()),'scope':'Turno sintético, ferramentas do kernel e tokenizador local. Uso real sujeito a admissão.'}))
full=snap.pre_retrieve(messages,max_bytes=120000)
results={}
for name,spec in shared.MODELS.items():
    wire=shared.wire_messages(messages,snap.prefix+full['prompt'],provider=name)
    body={'model':spec['model'],'messages':wire}
    if name!='kimi':
        body['tools']=tools
    reserve=shared.output_budget(body,spec['output'])
    body['max_tokens']=reserve
    results[name]={'model':spec['model'],'input_utf8_bound':shared.check_window(body,reserve),'output_reserved':reserve,'window':shared.WINDOW,'request_sha256':digest(dump(body))}
immutable(WORK/'SHARED_ADMISSION.json',dump({'identity':identity,'providers':results,'scope':'Pergunta sintética com seleção local, limites próprios e ferramentas kernel nos executores interativos. Histórico, ACOM e anexos reais dependem da admissão por chamada.'}))
print(metrics,results)
