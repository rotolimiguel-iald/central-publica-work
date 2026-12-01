"""Measure real chat templates and count endpoints only. No completion calls."""
import copy
import importlib.util
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from build import A, D, dump, need, pin, read
from client import mobile
sys.path[:0] = [str(D/'files'), str(A)]
import iald_app_memory as memory
import iald_chat_jobs as jobs
import iald_motores as motors
import iald_r2_chat as r2
from iald_science_snapshot import ScienceSnapshot


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def refusal(call, exc):
    try:
        call()
    except exc:
        return
    raise AssertionError('Expected refusal')


def science_guards(snap, old, previous):
    history = [{'role':'user','content':'7 × 8?'}]
    science = lambda s: r2.science_context(s, history, '')
    refusal(lambda:science(previous), r2.Refusal)
    refusal(lambda:old.science_context(snap, history, ''), old.Refusal)
    for key in ('manifest_sha256','release','commit','source_sha256'):
        bad = Mock(wraps=snap)
        bad.check.return_value = dict(snap.check(), **{key:'unreviewed'})
        refusal(lambda:science(bad), r2.Refusal)
        bad.fetch.assert_not_called()
    bad = Mock(wraps=snap)
    unit = snap.fetch(r2.ANCHOR,max_chars=50000)
    bad.fetch.return_value = dict(unit, text='outra unidade', sha256=r2.digest('outra unidade'))
    refusal(lambda:science(bad), r2.Refusal)
    for text in ('H0DN','BG1','Hubble','Cefeidas livres'):
        for compact in (True,False):
            prompt, receipt = r2.science_context(snap, [{'role':'user','content':text}], '',
                                                reference_only=compact)
            for name in (r2.PANEL, r2.QUALIFIERS):
                need(snap.fetch(name,max_chars=50000)['text'] in prompt, 'Missing complete H0DN source')
    props = r2.native._local_json(r2.ROOT, '/props')
    for key in r2.PINS['runtime']:
        with patch.object(r2.native,'_local_json',return_value=dict(props, **{key:None})):
            refusal(r2.verify_runtime,r2.Refusal)
    for body in ({'tools':[]}, {'messages':[{'role':'user','content':[{'type':'image'}]}]}):
        refusal(lambda:r2.plain_messages(body),r2.Refusal)
    new_record = motors.registro_de_consentimento('app',r2.KEY)
    current_field = motors.CAMPO_CONSENTIMENTO[r2.KEY]
    need(motors.consentiu({current_field:new_record},r2.KEY), 'Current consent refused')
    for version in (1,3,True,None,'2'):
        need(not motors.consentiu({current_field:dict(new_record,versao=version)},r2.KEY), 'Invalid consent admitted')
    # Load genuine unchanged runtime code against a synthetic, separately reviewed future profile.
    with TemporaryDirectory(dir=D) as temp:
        place = Path(temp)
        chat_file = place/'iald_r2_chat.py'
        chat_file.write_bytes((D/'files'/chat_file.name).read_bytes())
        motor_file = place/'iald_motores.py'
        motor_file.write_bytes((D/'files'/motor_file.name).read_bytes().replace(b"R2_RELEASE = 'v415'", b"R2_RELEASE = 'v416'").replace(b'R2_CONSENT_VERSION = 2',b'R2_CONSENT_VERSION = 3'))
        future_motors = load_module('future_motors',motor_file)
        future_id = dict(r2.SCIENCE, release='v416', manifest_sha256=r2.digest('fixture manifest'),
                         commit='0'*40)
        future = Mock(wraps=snap)
        future.check.return_value = future_id
        future.fetch.side_effect = lambda *args,**kw:dict(snap.fetch(*args,**kw), identity=future_id)
        refusal(lambda:science(future),r2.Refusal)
        (place/'iald_r2_pins.json').write_bytes(dump(dict(r2.PINS, science_identity=future_id)))
        with patch.dict(sys.modules,iald_motores=future_motors):
            module = load_module('future_r2',chat_file)
        prompt, receipt = module.science_context(future, history, '')
        need('Ciência v416' in prompt and receipt['identity']==future_id and
             'v416' in future_motors.R2_NOTICE and 'v416' in module.DETAIL and
             not future_motors.consentiu({current_field:new_record},module.KEY), 'Future profile diverged')


def measure(module, snap, body, binding):
    counted = []
    local = module.native._local_json
    def observe(base_url, endpoint, data=None):
        need(base_url == module.ROOT and endpoint in ('/props','/apply-template','/tokenize'), 'Unexpected endpoint')
        value = local(base_url, endpoint, data)
        if endpoint == '/tokenize':
            counted.append(len(value['tokens']))
        return value
    profile, history = module.plain_messages(body)
    try:
        with patch.object(module.native, '_local_json', side_effect=observe):
            payload, receipt = module.prepare(body,snap,binding)
        need(payload['messages'][1:] == history and profile in payload['messages'][0]['content']
             and receipt['input_tokens']==counted[-1], 'History, profile or count changed')
        status = 'ADMITTED'
    except module.native.NativeContextError:
        receipt = None
        status = 'OVER_WINDOW'
    need(counted and (counted[-1]+512<=4096) == (status=='ADMITTED'), 'Unexpected budget decision')
    return dict(status=status, input_tokens_per_attempt=counted, total_per_attempt=[v+512 for v in counted],
                output_reserve=256, framing_allowance=256, window=4096, receipt=receipt)


def main():
    plan = read(D/'PLAN.json')
    snap = ScienceSnapshot.capture(plan['manifest'])
    need(snap.check()==plan['identity'], 'Candidate identity changed')
    old = load_module('baseline_r2',A/'iald_r2_chat.py')
    pin413 = old.PINS['science_manifest_sha256']
    manifest, = (A/'canonical_releases').glob('v413_'+pin413[:16]+'/release.json')
    need(pin(manifest)==pin413 and old.PINS['runtime']==r2.PINS['runtime'] and
         old.PINS['client_system_sha256']==r2.PINS['client_system_sha256'], 'Baseline mismatch')
    previous = ScienceSnapshot.capture(manifest)
    science_guards(snap,old,previous)
    wire, client = mobile(jobs.owner_key('r2-fixture'),jobs.chat_wire.capabilities(),
                          dict(motor=r2.KEY,**r2.LIMITS))
    body = wire['identity']
    del body['request_id'],body['account']
    cases = {}
    questions = [body['messages'][-1]['content'], 'Compare H0DN e BG1.']
    with TemporaryDirectory(dir=D, ignore_cleanup_errors=True) as temp:
        memory._SHARED_ROOT=Path(temp)/'activity'
        for index, question in enumerate(questions):
            sample = copy.deepcopy(body)
            sample['messages'][-1]['content'] = question
            profile, history = r2.plain_messages(sample)
            need('fixture' in profile and len(profile)<120, 'Current client kernel not recognized')
            binding = memory.begin(temp, 'synthetic-r2', 'admission'+str(index), sample['messages'])
            cases[question] = {s.check()['release']:measure(module,s,sample,binding)
                               for module,s in [(old,previous),(r2,snap)]}
    simple, h0 = (cases[q] for q in questions)
    need(simple['v415']['status']=='ADMITTED', 'Simple request must fit')
    need(h0['v415']['status']=='ADMITTED' or h0['v413']['status']=='OVER_WINDOW', 'New H0DN regression')
    result=dict(status='PASS',plan_sha256=pin(D/'PLAN.json'),model=r2.MODEL_ID,client=client,
                baseline_manifest=str(manifest),baseline_manifest_sha256=pin413,cases=cases,
                guards=['old runtime / new manifest','new runtime / old manifest','wrong same-release manifest',
                        'wrong release/commit/source','wrong complete unit','mandatory H0DN pair in both attempts',
                        'runtime/model/weights', 'text only', 'exact consent', 'future explicit synthetic pins'],
                external_calls=0,generations=0)
    (D/'ADMISSION.json').write_bytes(dump(result))
    print(json.dumps({q:{v:[c['status'],c['input_tokens_per_attempt']] for v,c in versions.items()}
                      for q,versions in cases.items()},ensure_ascii=False))


if __name__ == '__main__':
    main()
