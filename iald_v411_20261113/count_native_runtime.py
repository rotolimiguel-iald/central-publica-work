"""Correct the fixture to the deployed native retrieval budget; no generation."""
from pathlib import Path
import json,sys,hashlib
import mission as m
R=Path(r'C:\IALD\projetos_pyhton\IALD');sys.path.insert(0,str(R))
from iald_science_snapshot import ScienceSnapshot
from iald_native_memory import check_text_window
from iald_kernel import tool_definitions
catalog=json.loads((R/'iald_nucleo_fixo.json').read_bytes())
s=ScienceSnapshot.capture(catalog['science_snapshot']['path'])
q='Qual a versão científica carregada?'
retrieval=s.pre_retrieve([{'role':'user','content':q}],max_bytes=20000)
payload={'model':'local','messages':[{'role':'system','content':s.native_prefix+retrieval['prompt']},{'role':'user','content':q}],'tools':tool_definitions(),'max_tokens':4096}
out={'identity':s.check(),'generation_calls':0,'retrieval_budget_bytes':20000,'retrieval_bytes':len(retrieval['prompt'].encode()),'payload_sha256':hashlib.sha256(json.dumps(payload,ensure_ascii=False).encode()).hexdigest(),'scope':'Same synthetic question, native prefix and tools; deployed native branch uses max_bytes=20000. No real history or generation.','erratum':'R2 test incorrectly used default 120000-byte retrieval budget for frontier engines. Its refusal is preserved and does not establish a native production refusal.','source':m.evidence(R/'iald_web_server.py')}
try:out.update(check_text_window(payload,32768),status='PASS')
except Exception as e:out.update(status='NOT_ADMITTED',error=type(e).__name__,message=str(e))
m.write_new(m.W/'NATIVE_RUNTIME_ADMISSION_R3.json',out)
print(json.dumps(out,ensure_ascii=False))
