"""Read the live B22 definition and the sealed v417 in pre-seal rehearsal mode only."""
import sys
from pathlib import Path
Q=Path(__file__).resolve().parent
sys.path.insert(0,str(Q.parent))
from rehearse import *
from window_check import verify_real
import importlib.util
STAGE=WORK/'cadeia_de_selo/v418'
OUT=STAGE/'bateria_pre_selo'
SNAP=WORK/'cadeia_de_selo/v415/bancada/snap_producao_v415.py'
LIVE=Path('C:/IALD/Bancada_Um')
NOS=Path(read(LIVE/'canonical_contracts.json')['canonical']['script']['path']).parent
CHAIN=HERE/'CADEIA_V415_V417.json'
PY=[sys.executable,'-I','-B','-X','utf8']
def fresh(p,data):
    if p.exists():
        if p.read_bytes()!=data: raise FileExistsError(p)
        return
    t=p.with_suffix(p.suffix+'.tmp')
    with t.open('xb') as h:h.write(data)
    assert t.read_bytes()==data and data
    t.rename(p)
def snap(stage,folder):
    p=subprocess.run(PY+[str(SNAP),stage,str(folder)],capture_output=True,cwd=Q)
    if p.returncode:raise ValueError(p.stderr[-400:],p.stdout[-400:])
    r=json.loads(p.stdout)
    assert r['erros']==0
    data=read(folder/f'chaves_{stage}.json')
    assert Path(data['nos']['raiz'])==NOS and Path(data['bancada']['raiz'])==LIVE
    print(stage,[(k,r[k]['n_entradas'],r[k]['sha256_da_lista'][:12]) for k in ('bancada','nos')],flush=True)
    return data
def load_base():
    spec=importlib.util.spec_from_file_location('official_bn',BASE)
    tool=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    assert tool.PRODUCAO==LIVE and tool.NOS_PADRAO==NOS
    return tool
def main():
    assert sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode
    assert STAGE.is_dir() and not STAGE.is_symlink() and STAGE.resolve()==STAGE
    assert not (STAGE/'PINO_RECIBO_PRE_SELO_v418.json').exists()
    assert not OUT.exists()
    auth=read(Q/'ACEITE.json')
    assert auth['tipo']=='palavra_do_operador' and auth['dados']['sha256']==pin(auth['dados']['fala'])['sha256']
    check=read(HERE/'PRE418_SIMULACAO.json')
    assert check['programa']==pin(BASE) and check['bateria']==pin(SUITE) and check['cadeia']==pin(CHAIN) and read(CHAIN)==links()
    state=verify_real()
    assert state['id']=='B22-v415-20261126-R1' and state['contrato']['code']=='CANONICAL_REVALIDATION_REQUIRED'
    tool=load_base()
    assert tool.versao_alvo_da_saida('v417','pre_selo')=='v418'
    out=OUT/'ensaio_1'
    tool.guardar_saida(out,LIVE,NOS,'v417',SUITE,'pre_selo')
    watch=[BASE,SUITE,CHAIN,SNAP,SNAP.with_name('delta_bn_v415.py'),Path(__file__),Q/'ACEITE.json']
    cmd=PY+[str(BASE),'--modo','ensaio','--producao','--fase','pre_selo','--versao','v417','--saida',str(out),
        '--bancada',str(LIVE),'--nos',str(NOS),'--bateria',str(SUITE),'--bateria-sha256',pin(SUITE)['sha256'],
        '--cadeia-de-selos',str(CHAIN),'--cadeia-de-selos-sha256',pin(CHAIN)['sha256']]
    assert 'aplicar' not in cmd and '--sandbox' not in cmd
    plan=dict(fontes=list(map(pin,watch)),comando=cmd,leitura=state,aplicacao=False)
    save(Q/'PLANO.json',plan)
    OUT.mkdir()
    folder=OUT/'prova_producao'
    folder.mkdir()
    a=snap('antes',folder)
    assert plan['fontes']==list(map(pin,watch))
    p=subprocess.run(cmd,stdin=subprocess.DEVNULL,capture_output=True,cwd=Q)
    b=snap('depois',folder)
    fresh(OUT/'etapa1_stdout.txt',p.stdout or b'\n')
    if p.stderr:fresh(Q/'stderr_pre.txt',p.stderr)
    print(p.returncode,p.stdout[-510:].decode('utf8','replace'),p.stderr[-300:].decode('utf8','replace'),flush=True)
    assert p.returncode==0 and plan['fontes']==list(map(pin,watch))
    res=json.loads(p.stdout.decode('utf8').splitlines()[-1])
    rec=Path(res['recibo'])
    assert rec.parent==out and pin(rec)['sha256']==res['recibo_sha256']
    r=read(rec)
    assert r['modo']=='ensaio' and r['fase']=='pre_selo' and r['producao'] and not r['sandbox'] and not r['aplicacao']
    assert r['veredito']==read(HERE/'FORMATOS_CENTRAL.json')['formatos']['v413']['esperado']
    assert r['salto']['proxima_a_selar']=='v418' and r['salto']['versoes_puladas']==['v416','v417']
    assert a['chaves']==b['chaves']
    save(Q/'EXECUCAO.json',dict(entrada=pin(Q/'PLANO.json'),recibo=pin(rec),rc=p.returncode,
         stdout=pin(OUT/'etapa1_stdout.txt'),bateria=r['bateria_resultado']['veredito'],producao_modificada=False))
if __name__=='__main__':main()
