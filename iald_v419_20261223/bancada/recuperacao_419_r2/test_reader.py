"""Reuse R1's reader checks with process instrumentation for every import and CLI."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import offline_guard as guard
from derive import *
import datetime, subprocess, types, unittest.mock
def probe():
    result=[]
    def case(label,ok):
        if not ok:raise AssertionError(label)
        result.append(label)
    old=(R/READER).read_text('utf8')
    new=(D/READER).read_text('utf8')
    case('R1 exact negative preserved',[(n.lineno,n.func.attr) for n in ast.walk(ast.parse(old))
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name)
        and n.func.value.id=='socket'] in ([(270,'gethostname'),(272,'getfqdn')],[(272,'getfqdn'),(270,'gethostname')]))
    case('only two anchored edits',new==replace(replace(old,'import socket\n',''),LEGACY,STATIC))
    case('socket import and calls gone',not any((isinstance(n,ast.Name) and n.id in ('socket','_socket')) or
        (isinstance(n,ast.alias) and n.name in ('socket','_socket')) or
        (isinstance(n,ast.Attribute) and n.attr in ('gethostname','getfqdn')) for n in ast.walk(ast.parse(new))))
    case('frozen host literals',type(reader.HOSTS_LOCAIS)==frozenset and reader.HOSTS_LOCAIS=={'localhost','127.0.0.1','::1','.'})
    # No syscall on any UNC test path. Inspect the value before Windows resolution.
    dev='\\\\?\\UNC\\'
    rest='C$\\closed\\sample.bin'
    deny=[('machine','\\\\WORKSTATION\\'+rest),('fqdn','\\\\fixture.invalid\\'+rest),
          ('external ip','\\\\192.0.2.1\\'+rest),('lookalike','\\\\localhost.invalid\\'+rest),
          ('remote device',dev+'example.invalid\\'+rest),('slash UNC','//remote.invalid/C$/closed/sample.bin'),
          ('non-admin share','\\\\localhost\\share\\file'),('device','\\\\.\\GLOBALROOT\\Device\\x'),
          ('volume','\\\\?\\Volume{00000000-0000-0000-0000-000000000000}\\file')]
    for label,path in deny:
        with unittest.mock.patch.object(Path,'resolve',side_effect=AssertionError('unexpected resolve')) as trap:
            try:reader.caminho_canonico(path)
            except reader.Recusa as error:
                case('deny before resolve '+label,not trap.called and str(error).startswith('CAMINHO_'))
            else:raise AssertionError(label)
    for host in ('LOCALHOST','127.0.0.1','::1','.'):
        with unittest.mock.patch.object(Path,'resolve',autospec=True,side_effect=lambda p:p):
            case('normalize to local drive '+host,reader.caminho_canonico(dev+host+'\\'+rest)==Path('C:/closed/sample.bin'))
    case('local canonical path',reader.caminho_canonico(str(D/'LOCK.json'))==D/'LOCK.json')
    args=['--ensaio-tardio-v419','--sandbox','--modo','ensaio']
    for label,path in [('UNC','\\\\fixture.invalid\\'+rest),('relative','..\\other'),('absolute','C:\\other')]:
        import contextlib,io
        with unittest.mock.patch.object(reader,'files419',side_effect=AssertionError('read started')) as trap:
            with contextlib.redirect_stdout(io.StringIO()) as stream:rc=reader.main(args+['--entrada',path])
            case('reject input '+label,not trap.called and rc==2 and json.loads(stream.getvalue())['reason']=='OFF_BY_DEFAULT_OR_UNSUPPORTED_ARGUMENTS')
    return result
def adapt():
    # Retain every R1 case. Replace only the helpers, child launcher and receipt sink.
    original=(R/'test_reader.py').read_text('utf8')
    body=replace(original,'from collect import *','from derive import *')
    body=replace(body,"str(D/'sincronizar_bancada.py')","str(D/'offline_guard.py')")
    body=replace(body,'        obj=json.loads(p.stdout)',"""        if not p.stdout or not p.stderr:raise AssertionError(p.stderr.decode()[:800])
        monitoring.append(json.loads(p.stderr))
        obj=json.loads(p.stdout)""")
    body=replace(body,"    save(D/'TESTES.json',out)\n    print(out['status'],len(runs),pin(D/'TESTES.json'))","    return out")
    return body
if __name__=='__main__':
    root()
    meta=j(D/'DERIVACAO.json')
    for rec in [meta['source'],meta['candidate'],meta['diff'],meta['delta'],*meta['sources'],*meta['prior_pins']]:checked(rec)
    assert checked(meta['candidate'])==D/READER
    controls=guard.control()
    guard.strict=True
    try:
        reader=types.ModuleType('sincronizar_bancada')
        reader.__file__=str(D/READER)
        sys.modules[reader.__name__]=reader
        exec(compile((D/READER).read_bytes(),reader.__file__,'exec'),reader.__dict__)
    finally:guard.strict=False
    assert not guard.events and not guard.opens
    guard.phase='paths'
    extra=probe()
    guard.phase='regression'
    reports=[]
    env=dict(__name__='inherited_checks',__file__=str(D/'test_reader.py'),monitoring=reports)
    body=adapt()
    exec(compile(body,'<R1 checks instrumented for R2>','exec'),env)
    record=env['main']()
    prior=j(R/'TESTES.json')
    assert record['count']==59 and record['checks']==prior['checks']
    assert record['reader_cli']==prior['reader_cli']
    assert len(reports)==10 and [x['status'] for x in reports]==[2]*9+[0]
    assert all(not x['attempts'] and x['allowed_files_only'] for x in reports)
    assert [x['reads'] for x in reports]==[0]*9+[73]
    assert not guard.events
    assert sha(D/'LOCK.json')==record['reader_cli']['index']
    net=dict(status='PASS_INSTRUMENTED_READER_ONLY',candidate=meta['candidate'],timestamp=record['timestamp'],
             guard=pin(D/'offline_guard.py'),runner=pin(D/'test_reader.py'),import_attempts=[],cli=reports,
             attempts=guard.events,blocked_synthetic_controls=controls,wrapped=guard.wrapped,path_and_static_checks=extra,
             limits='CPython audit events and socket entry points only. No OS packet capture or firewall claim.')
    save(D/'REDE_CAMINHOS.json',net)
    record.update(status='PASS_READER_R2_ONLY',inherited_source=pin(R/'test_reader.py'),
                  instrumented_test_sha256=hashlib.sha256(body.encode()).hexdigest(),network=pin(D/'REDE_CAMINHOS.json'),
                  extra_count=len(extra),r1_negative_retained=True,collection=False)
    save(D/'TESTES.json',record)
    print(record['status'],record['count'],record['extra_count'],len(reports),len(controls),pin(D/'TESTES.json'))
