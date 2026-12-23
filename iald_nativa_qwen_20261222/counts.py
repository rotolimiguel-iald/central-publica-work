import sys,time,json
from pathlib import Path
root=Path(__file__).parent
sys.path[:0]=['C:/IALD/projetos_pyhton/IALD','C:/IALD/MEMORIA_IALD/lib']
import iald_native_memory as nm
measurements=[]
def count(n):
    payload={'messages':[dict(role='user',content=' luz'*n)],'chat_template_kwargs':{'enable_thinking':True},'max_tokens':8192}
    return nm.check_text_window(payload,1048576,base_url='http://127.0.0.1:18855')
unit=count(2000)['input_tokens']-count(1000)['input_tokens']
assert unit>0
for target in [140000,1000000,1041000]:
    started=time.monotonic()
    try:
        record=count(target*1000//unit)
    except nm.NativeContextError:
        assert target>1040000
        record={'result':'refused_overflow'}
    else:
        assert target<1040000 and record['input_tokens']>=target and record['effective_window']==1048576
    record['seconds']=round(time.monotonic()-started,3)
    print(record.get('input_tokens'),record.get('result'),record['seconds'],flush=True)
    measurements.append(record)
assert len(measurements)==3
with (root/'COUNT.json').open('x',encoding='utf-8') as fh:json.dump(dict(tests=measurements,scope='template and tokenizer, no generation'),fh)