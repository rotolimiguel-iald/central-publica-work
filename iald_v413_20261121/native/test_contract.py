"""Synthetic semantic records, stream framing, client history and pinned science."""
import json
from pathlib import Path
import tempfile
from unittest.mock import Mock
from test_staging import HERE,r2,ScienceSnapshot,memory
from iald_memory import guard


def frame(delta=None, reason=None, **extra):
    return b'data: '+json.dumps(dict(model=r2.MODEL_ID, choices=[
        dict(index=0,delta=delta or {},finish_reason=reason)],**extra)).encode()


def replay(lines):
    source=Mock()
    source.iter_lines.return_value=iter(lines)
    output=list(r2.checked_stream(source))
    source.close.assert_called_once()
    return b''.join(output)


def run():
    done=b'data: [DONE]'
    valid=frame({'content':'56'},iald_modelo={'id':'unexpected'})
    stop=frame(reason='stop')
    stream=replay([valid, stop, done])
    assert b'56' in stream and done in stream and b'unexpected' not in stream
    for bad in ([stop,done], [frame({'content':'   '}),stop,done], [valid,done], [valid,stop],
                [frame({'tool_calls':[{}]})], [b'data: {"model":"other","choices":[]}'],
                [valid,stop,valid,done], [frame({'role':'tool','content':'abc'}),stop,done]):
        wire=replay(bad)
        assert b'iald_aviso' in wire and b'[DONE]' not in wire
    raw=Mock()
    raw.iter_lines.return_value=iter([valid,stop,done])
    gen=r2.checked_stream(raw)
    next(gen)
    gen.close()
    raw.close.assert_called_once()
    stage=json.loads((HERE/'PLAN.json').read_bytes())
    science=ScienceSnapshot.capture(stage['candidate_manifest'])
    text, refs=r2.science_context(science,[dict(role='user',content='Compare H0DN e BG1.')],'')
    assert all(unit in text for unit in (r2.ANCHOR,r2.PANEL,r2.QUALIFIERS))
    with tempfile.TemporaryDirectory(dir=HERE,ignore_cleanup_errors=True) as work:
        memory._SHARED_ROOT=Path(work)/'activity'
        question='Compare as opções.'
        history=[dict(role='user',content=question)]
        bind=memory.begin(work,'synthetic','proof',history)
        initial=bind.snapshot()
        rows=[]
        for kind,statute,text in [('decision','INPUT','Mantenha o limite original.'),
                                  ('pending','OPEN','Aguardar a medida pendente.'),
                                  ('erratum','INPUT','Corrigir a data em um dia.'),
                                  ('contradiction','OPEN','Duas contagens divergem.')]:
            row=dict(id='synthetic_'+kind,kind=kind,statute=statute,text=text,sources=[dict(kind='operator',ref='fixture:input')])
            if kind=='erratum':
                row['supersedes']='synthetic_decision'
            rows.append(row)
        bind.store.transition(bind.context_id,bind.scope,initial['revision'],'test.semantic.records',
            dict(id='synthetic.operator',kind='operator'),{'records':rows})
        view, receipt=r2.compact_activity(bind,history)
        for row in rows:
            assert row['text'] in view and row['id'] in view
        assert 'supersedes' in view and 'criterion' in view and question in view
        assert bind.snapshot()['state_sha256']==receipt['state_sha256']
    return {'status':'PASS','stream_negative_cases':8,'stream_closes_on_cancel':True,
            'untrusted_top_level_suppressed':True,'semantic_record_types':[r['kind'] for r in rows],
            'mission_criterion_preserved':True,'correction_link_preserved':True,
            'pinned_h0dn_units':[r['id'] for r in refs['references']]}

if __name__=='__main__':
    result=run()
    (HERE/'CONTRACT_TEST.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(result['status'])
