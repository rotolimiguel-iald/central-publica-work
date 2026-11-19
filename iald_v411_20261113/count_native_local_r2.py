"""Local template/tokenization only; never a generation request."""
import json,sys
from pathlib import Path
import mission as m
R=Path(r'C:\IALD\projetos_pyhton\IALD');sys.path.insert(0,str(R))
from iald_science_snapshot import ScienceSnapshot
from iald_native_memory import check_text_window
from iald_kernel import tool_definitions
C=Path(json.loads((m.W/'PACKAGE_READY_R2.json').read_bytes())['candidate'])
s=ScienceSnapshot.capture(C/'package/release.json')
q='Qual a versão científica carregada?'
retrieval=s.pre_retrieve([{'role':'user','content':q}])
payload={'model':'local','messages':[{'role':'system','content':s.native_prefix+retrieval['prompt']},{'role':'user','content':q}],'tools':tool_definitions(),'max_tokens':4096}
try:
    out=check_text_window(payload,32768)
    out=dict(out,status='PASS',identity=s.check(),scope='Exact R2, local tokenizer, synthetic first turn only; no generation',generation_calls=0)
except Exception as e:
    out={'status':'NOT_ADMITTED','error':type(e).__name__,'message':str(e),'generation_calls':0}
m.write_new(m.W/'NATIVE_ADMISSION_R2.json',out)
print(json.dumps(out,ensure_ascii=False))
