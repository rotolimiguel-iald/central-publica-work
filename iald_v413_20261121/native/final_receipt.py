"""Bind staging and measured results for the parent; no production writes."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = Path(r'C:\IALD\projetos_pyhton\IALD')

def read(path):
    return json.loads(path.read_bytes())

def pin(path):
    return dict(path=str(path),bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())

plan = read(HERE/'PLAN.json')
live = read(HERE/'LIVE_TWO_TURNS.json')
contract = read(HERE/'CONTRACT_TEST.json')
current = read(APP/'iald_nucleo_fixo.json')
assert live['status']=='PASS_STAGING' and contract['status']=='PASS'
identity = current['selected_science_identity']
assert identity == live['candidate_identity']
assert current['science_snapshot']['sha256']==identity['manifest_sha256']
assert Path(live['turn_capture_pointer']).resolve()==(APP/'iald_nucleo_fixo.json').resolve()
assert live['job']['text_usage']['utf8_bytes'] and live['job']['terminal_seen']
assert live['job']['evidence']['activity']['revision'] > live['json']['evidence']['activity']['revision']
assert len(plan['files'])==6
for name,record in plan['files'].items():
    assert pin(HERE/'staged'/name)['sha256']==record['staged_sha256']
assert plan['patch_sha256']==pin(HERE/'native.patch')['sha256']
sources = [HERE/n for n in ('ORIGINAL.txt','SESSION_REFERENCE.json','PLAN.json','native.patch','INTEGRACAO.md',
    'build_patch.py','test_staging.py','test_contract.py','TEST_FIRST_TURN.json','TEST_JOB_PAGE.json',
    'LIVE_TWO_TURNS.json','CONTRACT_TEST.json','LIVE_TEST.json')]
sources += [HERE.parent/'selector/selector.patch',Path(plan['runtime_smoke']),Path(current['science_snapshot']['path'])]
result = dict(status='STAGING_VERIFIED_TWO_TURNS', files=plan['files'], initial_trial='owner_manual',
    deployment_performed_by_this_task=False, restart_performed_by_this_task=False,
    installed_client_changes=0, active_science=identity, loopback_model=live['json']['evidence']['model'],
    input_tokens=[live['json']['usage']['prompt_tokens'], live['job']['evidence']['input_tokens']],
    json_answer=live['json']['text'], stream=live['job']['text_usage'],
    active_account='SYNTHETIC_IN_STAGING', moderation_transport='not_exercised_remotely',
    merged_server_sha256=live['merged_server_sha256'], sources=[pin(p) for p in sources],
    limitations=['R2 recebeu perguntas sintéticas e contexto público real.',
                 'O contexto científico compacto e a seleção lexical têm cobertura parcial.',
                 'A retokenização mede o texto final entregue no stream. O endpoint SSE não informa usage.',
                 'Sem inspeção física ou uso de conta de produção nesta tarefa.'])
(HERE/'DELIVERY.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(result['status'],result['input_tokens'],result['stream'])
