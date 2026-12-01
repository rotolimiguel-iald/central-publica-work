"""Inspect synthetic projection fields without inference or production account data."""
from pathlib import Path
import json,tempfile
from test_staging import HERE, memory
with tempfile.TemporaryDirectory(dir=HERE,ignore_cleanup_errors=True) as temp:
    memory._SHARED_ROOT=Path(temp)/'activity'
    messages=[dict(role='user',content='Quanto é 7 vezes 8?')]
    binding=memory.begin(temp,'synthetic','simple',messages)
    proj=binding.projection()
    print('projection activity',str(proj['activity'])[:3600])
    for line in proj['text'].splitlines():
        if not line.startswith('{'):continue
        data=json.loads(line)
        print('top', list(data))
        for k,v in data.items():
            if isinstance(v,list):
                print(k,len(v),str(v)[:1050] if v else '')
            elif isinstance(v,dict):
                print(k,list(v),str(v)[:450])
    print('q',[(r['kind'],str(r['text'])[:160]) for r in binding.snapshot()['q']['records']])
