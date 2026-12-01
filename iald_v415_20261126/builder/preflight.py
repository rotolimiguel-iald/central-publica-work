"""Exercise candidate recovery and local capacity without any provider generation."""
import hashlib
from build import WORK, package, digest, dump, immutable, read, evidence
import iald_kernel
import iald_app_providers as shared
from iald_native_memory import check_text_window, _local_json
from iald_science_snapshot import ScienceSnapshot

snap = ScienceSnapshot.capture(package/'release.json')
identity = snap.check()
assert snap.routing_memory()[1]['release']==identity['release']=='v415'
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
from build import vault, custody
delta_path = custody/'medicao_v415_contra_v413.json'
scope_path = custody/'textos_blocos_novos.json'
delta, scopes = read(delta_path), read(scope_path)
old = read(vault.parent/'um_unificado_v413/um_absoluto.json')['core']
sealed = read(vault/'um_absoluto.json')['core']
assert raw['core']==sealed
names = set(delta['blocos_novos_desde_v413']['nomes'])
aux = {'external_inputs_before_v414','guarda_frases_v414','guarda_frases_v415'}
assert len(names)==7 and set(scopes)==names and set(sealed)-set(old)==names|aux and not set(old)-set(sealed)
novelties={}
for label in sorted(names|aux):
    topic,=[u for u in snap._units if u.get('label')==label]
    assert __import__('json').loads(topic['text'])['core'][label]==sealed[label]
    page=snap.fetch(topic['id'])
    assert page['sha256']==topic['sha256']
    for field, row in scopes.get(label,{}).items():
        assert row['valor']==sealed[label][field],(label,field)
    novelties[label]={'unit_id':topic['id'],'sha256':topic['sha256'],'chars':len(topic['text']),'json_pointer':topic['json_pointer'],'kind':'record' if label in names else 'auxiliary'}
sem_path = vault/'SEMANTICA_CUSTODIA.rev1.json'
sem = read(sem_path)
for key, rule in sem['blocos'].items():
    assert all(v in sealed[key]['verdict'] for v in rule['verdict_deve_conter'])
    assert not any(v in sealed[key]['verdict'] for v in rule['verdict_nao_deve_conter'])
immutable(WORK/'NOVIDADES.json',dump({'identity':identity,'records':novelties,'scopes_verbatim':scopes,'final_proof_v415':sealed['final_proof_v415'],'source':evidence(vault/'um_absoluto.json'),'previous':evidence(vault.parent/'um_unificado_v413/um_absoluto.json'),'comparison':evidence(delta_path),'scope_source':evidence(scope_path),'original_measurement_pass':delta['pass'],'subsequent_semantics':evidence(sem_path),'reviewed_changes':sem['mudados_permitidos'],'scope':'Sete registros e três auxiliares do núcleo, verificados integralmente por unidade. A revisão semântica posterior do cofre fica ao lado da medição original.'}))
queries = []
for q in ('H0DN BG1 h0dn_bg1_v411 Cefeidas livres','final_proof_v415', 'pedras_v415', 'arquivo_unico_v414','Qual o estatuto de H3?','Haja Luz'):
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
metrics['fixture_window_basis'] = 'Comparação com o ensaio da v413 no piso de 32768; serving_window lida do servidor. A identidade servida só se atribui pelo campo observado.'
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

