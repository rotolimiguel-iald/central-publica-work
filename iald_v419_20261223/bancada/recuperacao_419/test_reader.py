"""Reader tests only. No historical runner, network, provider or installation."""
from pathlib import Path
import sys, subprocess, json, datetime, hashlib, ast, difflib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collect import *
import sincronizar_bancada as reader
def main():
    meta=j(D/'DERIVACAO.json')
    for rec in [meta['source'],meta['candidate'],meta['diff'],*meta['sources'],*meta['prior_pins']]:checked(rec)
    assert reader._LOCK419==sha(D/'LOCK.json')
    args=['--ensaio-tardio-v419','--sandbox','--modo','ensaio']
    cli=[sys.executable,'-I','-B','-X','utf8',str(D/'sincronizar_bancada.py')]
    runs=[]
    def case(name,ok):
        if not ok:raise AssertionError(name)
        runs.append(name)
    def launch(argv,expected):
        p=subprocess.run(cli+argv,cwd=D,capture_output=True,timeout=90)
        obj=json.loads(p.stdout)
        assert p.returncode==expected and obj['authority'] is False
        return obj
    for label,values in [('default',[]),('production',args+['--producao']),('apply',args[:-1]+['aplicar']),
                         ('missing sandbox',[args[0],*args[2:]]),('other version',['--ensaio-tardio-v417',*args[1:]]),
                         ('external path',args+['--nos','other']),('event',args+['--evento','1973']),
                         ('supplied preseal',args+['--recibo-pre-selo','unused']),('apply alias',args+['--modo=aplicar'])]:
        case(label,launch(values,2)['status']=='REFUSED')
    for name in ['rodar_bateria','aplicar_na_bancada','reverter_aplicacao','servico_responde','montar_staging','gravar_novo','carregar_canonical','copiar_testes','preparar_isolamento']:
        try:getattr(reader,name)()
        except reader.Recusa as exc:case(name,str(exc)=='READ_ONLY_PROFILE')
        else:raise AssertionError(name)
    before=sha(D/'LOCK.json')
    valid=launch(args,0)
    case('positive CLI',valid['status']=='EVIDENCE_CONSISTENT_REVIEW_ONLY' and not valid['production'] and not valid['official_rehearsal'] and valid['preseal_v419'] is None)
    raw=reader.files419()
    doc=reader.documents419(raw)
    case('positive document check',reader.validate419(doc,raw) is True)
    # Test semantic checks independently of the outer file lock. Bytes never change on disk.
    cache={id(data):hashlib.sha256(data).hexdigest() for data in raw.values()}
    original=reader.sha256
    def cached(value):
        if id(value) in cache:return cache[id(value)]
        return original(value)
    reader.sha256=cached
    def mutate(label,key,path,value,reason):
        target=doc[key]
        for part in path[:-1]:target=target[part]
        name=path[-1]
        was=target[name]
        try:
            target[name]=value
            try:reader.validate419(doc,raw)
            except reader.Recusa as exc:case(label,str(exc)==reason)
            else:raise AssertionError(label)
        finally:target[name]=was
    group='T12_T13_T14_ATRATOR'
    def post(label,index,field,value,reason):
        mutate(label,'post.json',['result','testes',index,field],value,reason)
    mutate('B22 wrong generation','BASE_B22_BYTES.json',['deployment_id'],'other','B22')
    mutate('source dropped','candidate.json',['sources'],[],'B22_PRESERVATION')
    mutate('foreign key removed','base_copy.json',['contracts'],{},'B22_PRESERVATION')
    mutate('chain shortened','CADEIA_V415_V419.json',['elos'],doc['CADEIA_V415_V418.json']['elos'],'CHAIN_ORDER')
    mutate('historical prefix','pre418_chain.json',['elos'],[],'CHAIN_PREFIX')
    mutate('backup binding','v418_install.json',['backups','um.py','sha256'],'','OLD_BYTES')
    mutate('wrong source program','v419_selo',['sha256','um.py'],'','SEALED_BYTES')
    for v in range(416,420):
        mutate('publication waiver '+str(v),'v%d_waiver.json'%v,['ordem_sha256'],'','WAIVER')
        mutate('historical gap '+str(v),'v%d_install.json'%v,['pino_recibo_pre_selo','ok'],v!=418,'PRE_HISTORY')
    mutate('missing reason','v419_install.json',['pino_recibo_pre_selo','desvio_declarado','motivo'],'','MISSING_DECLARATION')
    mutate('borrow v418 receipt','PINOS_BN_v419.json',['recibo_pre_selo'],doc['HISTORICO.json']['regular_pre_v418'],'NO_PRE419')
    mutate('change eligibility','pre418.json',['salto','proxima_a_selar'],'v419','PRE418_ONLY')
    mutate('old receipt invalid','pre418.json',['bateria_resultado','testes',10,'resultado'],'FALHA','PRE418_ONLY')
    mutate('official scope','post.json',['production'],True,'COPY_ONLY')
    post('retro mislabeled as historical',10,'resultado','PASSA','POST_GROUPS')
    post('T17 omitted',13,'resultado','NAO_EXECUTADO','POST_GROUPS')
    mutate('kernel sorry','t17.json',['sorry'],1,'T17')
    mutate('kernel root drift','t17.json',['formal_files_antes','TGLExt.lean'],'','T17')
    mutate('T17 criteria','criteria.json',['esperados','j1_fora_do_trio'],1,'T17')
    mutate('missing module','t17.json',['pedras'],[],'DELTA')
    mutate('altered audit','t17.json',['audit_log','sha256'],'','LOG')
    mutate('third-party count','DELTA.json',['provenance','n_arquivos'],688,'THIRD_PARTY')
    mutate('third-party exception','DELTA.json',['exception_used'],True,'THIRD_PARTY')
    mutate('wrong replay base','retro.json',['base'],'v419','RETRO_ONLY')
    mutate('retro promoted','retro.json',['recibo_historico_pre_selo'],True,'RETRO_ONLY')
    for name in doc['comparison.json']['runs']:
        mutate(name+' mismatch','comparison.json',['runs',name,'n_mismatch'],1,'RETRO_RESULTS')
    mutate('erase A6 failure','13_copy',['A6','verdict'],'PASSA','A6_PRESERVED')
    reader.sha256=original
    # Simulate a changed byte stream at the file boundary, leaving all files unchanged.
    original_read=Path.read_bytes
    for target,reason in [('LOCK.json','INDEX_HASH'),('v419_selo','INPUT_HASH'),('BASE_B22_BYTES.json','INPUT_HASH')]:
        def corrupted(path):
            data=original_read(path)
            return data+b' ' if path.name==target else data
        try:
            Path.read_bytes=corrupted
            try:reader.files419()
            except reader.Recusa as error:case('raw drift '+target,str(error).startswith(reason))
            else:raise AssertionError(target)
        finally:Path.read_bytes=original_read
    case('unchanged inputs',sha(D/'LOCK.json')==before and reader.validate419(doc,raw))
    out=dict(status='PASS_READER_ONLY',candidate=meta['candidate'],derivation=pin(D/'DERIVACAO.json'),reader_cli=valid,runner=pin(Path(__file__)),checks=runs,count=len(runs),timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat(),official_rehearsals=0,production=False,authorization=False,independent_review=False)
    save(D/'TESTES.json',out)
    print(out['status'],len(runs),pin(D/'TESTES.json'))
if __name__=='__main__':main()

