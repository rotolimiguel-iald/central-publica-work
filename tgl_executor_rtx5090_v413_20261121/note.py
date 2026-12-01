import sys
from activity import W, m

def note(key, text, phase, next_action, paths):
    old = m.call(dict(operation='project', reference=str(m.REF)), mission=False)
    record = dict(id=key, kind='fact', statute='REAL', text=text,
                  sources=[dict(kind='measurement', ref=str(W/p), sha256=m.sha(W/p)) for p in paths])
    result = m.call(dict(operation='transition', reference=str(m.REF),
                        actor=dict(id=m.ACTOR, kind='agent'),
                        expected_revision=old['receipt']['revision'], event_id=key,
                        changes=dict(records=[record], flow=dict(phase=phase, next_action=next_action))), mission=False)
    print(result['revision'], result['event_id'])

if __name__ == '__main__':
    note(*sys.argv[1:5], sys.argv[5:])
