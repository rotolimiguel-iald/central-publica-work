"""R2: rerun the four existing installer mocks; preserve all R1 evidence."""
import ast, contextlib, datetime, hashlib, io, json, types
from pathlib import Path

OUT=Path(__file__).resolve().parent
W=OUT.parent
I=W/'install.py'
S=W/'staged/iniciar_persistente.py'
sha=lambda b:hashlib.sha256(b).hexdigest()
installer=I.read_bytes()
candidate=S.read_bytes()
r1_bytes=(OUT/'REVIEW_R1.json').read_bytes()
r1=json.loads(r1_bytes)
tests_r1=(OUT/'TESTS_R1.json').read_bytes()
assert sha(candidate)==r1['candidate_sha256'], 'Runtime changed; delta review cannot inherit R1 tests'
assert sha(tests_r1)==r1['tests']['sha256'], 'R1 test evidence changed'
tree=ast.parse((OUT/'test_review_r1.py').read_bytes())
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('require','install_case')]
# Only harness dependency wiring changes: install.py now uses hashlib directly.
for node in ast.walk(nodes[1]):
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ns' for t in node.targets):
        node.value.keywords.append(ast.keyword(arg='hashlib',value=ast.Name(id='hashlib',ctx=ast.Load())))
exec(compile(ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[])),str(OUT/'test_review_r1.py'),'exec'),globals())
tests=[]
for mode in ('normal','review_fail','target_drift','candidate_drift'):
    try:
        detail=install_case(mode)
        tests.append({'name':'installer_'+mode,'status':'PASS','detail':detail})
    except Exception as e:
        tests.append({'name':'installer_'+mode,'status':'FAIL','error':type(e).__name__,'detail':str(e)})
entry=next(n for n in ast.parse(installer).body if isinstance(n,ast.If))
entry_uses_r2=any(isinstance(n,ast.Constant) and n.value=='review/REVIEW_R2.json' for n in ast.walk(entry))
tests.append({'name':'entrypoint_uses_REVIEW_R2','status':'PASS' if entry_uses_r2 else 'FAIL'})
def write(name,obj):
    data=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
    with (OUT/name).open('xb') as f:f.write(data)
    assert (OUT/name).read_bytes()==data
    return sha(data)
test_report={'scope':'Installer delta only; AST execution and virtual filesystem from R1; no production imports, API, processes or scheduler','tests':tests,'passed':sum(x['status']=='PASS' for x in tests),'failed':sum(x['status']=='FAIL' for x in tests),'installer_sha256':sha(installer),'candidate_sha256':sha(candidate),'harness_change':'Added hashlib binding to mock installer namespace; existing assertions and race scenarios unchanged.'}
test_hash=write('TESTS_R2.json',test_report)
resolved=[]
for old,test_name in zip(r1['findings'][:2],('installer_target_drift','installer_candidate_drift')):
    check=next(t for t in tests if t['name']==test_name)
    resolved.append({'original_severity':'MEDIUM','original_title':old['title'],'status':'RESOLVED' if check['status']=='PASS' else 'UNRESOLVED','evidence':test_name,'original_report':str(OUT/'REVIEW_R1.json'),'resolution':'Hash do buffer old comparado ao baseline antes de backup; hash do buffer new vinculado ao staged, ensaios, aprovação e leitura instalada.'})
report={'status':'PASS' if test_report['failed']==0 else 'FAIL','candidate_sha256':sha(candidate),'installer_sha256':sha(installer),'reviewer':'independent-codex-reviewer','scope':'ORDEM001; revisão R2 somente delta do instalador, herdando escopo aprovado do runtime R1 inalterado','findings':resolved+[r1['findings'][2]],'tests':dict(passed=test_report['passed'],failed=test_report['failed'],artifact=str(OUT/'TESTS_R2.json'),sha256=test_hash,inherited_runtime_review=str(OUT/'REVIEW_R1.json')),'previous_review':{'path':str(OUT/'REVIEW_R1.json'),'sha256':sha(r1_bytes),'status':'FAIL','tests_sha256':sha(tests_r1),'preserved':True},'limits':r1['limits']+['R2 não instala nem verifica efeitos de implantação; recibo final será revisto após entrega do autor.','PASS limitado aos bytes pinados e aos dois achados corrigidos; não constitui garantia de ausência de toda corrida entre processos.'],'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
assert I.read_bytes()==installer and S.read_bytes()==candidate, 'Reviewed sources changed during review'
assert (OUT/'REVIEW_R1.json').read_bytes()==r1_bytes and (OUT/'TESTS_R1.json').read_bytes()==tests_r1
write('REVIEW_R2.json',report)
print(json.dumps({'status':report['status'],'candidate_sha256':report['candidate_sha256'],'installer_sha256':report['installer_sha256'],'tests':tests},ensure_ascii=False,indent=2))
