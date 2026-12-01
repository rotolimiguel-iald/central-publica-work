"""Measure synthetic source of first-turn overflow without a generation request."""
import json
from pathlib import Path
import tempfile
from test_staging import APP,HERE,memory,r2,ScienceSnapshot
with tempfile.TemporaryDirectory(dir=HERE, ignore_cleanup_errors=True) as temp:
    memory._SHARED_ROOT=Path(temp)/'activity'
    messages=[dict(role='user',content='Quanto é 7 vezes 8?')]
    binding=memory.begin(temp,'synthetic','positive',messages)
    with memory.bound(binding):
        proj=binding.projection()
        msg=memory.project_messages([dict(role='system', content=''),*messages])
        snap=ScienceSnapshot.capture(json.loads((HERE/'PLAN.json').read_bytes())['candidate_manifest'])
        prompt,ref=r2.science_context(snap,messages,msg[0]['content'])
        def tokens(text):
            return len(r2.native._local_json(r2.ROOT,'/tokenize',dict(content=text))['tokens'])
        fields=json.loads(proj['text']) if proj['text'].lstrip().startswith('{') else {}
        print(list(proj),list(fields),[(k,len(json.dumps(v))) for k,v in fields.items()])
        print('size', len(proj['text']),tokens(msg[0]['content']),tokens(prompt),[r['id'] for r in ref['references']])
        print(proj['text'][:1050],proj['text'][-1350:])
        print('snapshot',[(k,type(v).__name__) for k,v in binding.snapshot().items()] if hasattr(binding,'snapshot') else '')
