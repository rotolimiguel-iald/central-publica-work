"""Boundary and extension tests in memory, using copies of the chain."""
from rehearse import *
import sincronizar_bancada as subject
from types import SimpleNamespace
import copy
def run_tests():
    path=Path(subject.__file__)
    assert path==HERE/'sincronizar_bancada.py'
    tool=pin(path)
    b=PREV/'B22'
    can,_=subject.carregar_canonical(b)
    old=subject.estado_anterior(b,can)
    info=subject.ler_nos(SOURCES[-1],'v417')
    c=HERE/'CADEIA_V415_V417.json'
    chain=subject.carregar_cadeia_de_selos(str(c),pin(c)['sha256'])
    extra={'extensions':{'privateFixture':[0,False,{'preservar':1}]},'futureContract':{'empty':None,'f':False}}
    old['_man'].update(copy.deepcopy(extra))
    before=copy.deepcopy(old['_man'])
    new,md,label,g=subject.regenerar(b,old,info,'v417',None,tool['sha256'],pin(SUITE)['sha256'],
                                       'ensaio',False,'20261214_000000',None,False)
    assert g==23 and all(new[k]==v for k,v in extra.items()) and before==old['_man']
    args=dict(sandbox=True,modo='ensaio',fase='pos_selo',versao='v417',sem_bateria=False,
              forcar_regeracao=False,reparo_de_pino=False,recibo_pre_selo=None,recibo_pre_selo_sha256=None,
              evento=None,eventos=None,evento_hash=None,selo_anterior=None,kernel_manifesto_anterior=None,
              bateria_sha256=pin(SUITE)['sha256'],kernel_recibo=str(HERE/'t17/CANDIDATO_LOCAL.json'),
              criterios=str(HERE/'t17/CRITERIOS_v417.json'))
    for k in ('kernel_recibo','criterios'):args[k+'_sha256']=pin(args[k])['sha256']
    pos=subject.conferir_recuperacao_417(SimpleNamespace(**args),old,chain,info)
    assert not pos['uso_producao'] and pos['autorizacao_operador'] is None
    controls=[]
    def deny(reason,mod=None,prior=old,links=chain):
        try:subject.conferir_recuperacao_417(SimpleNamespace(**(args|(mod or {}))),prior,links,info)
        except subject.Recusa as err:
            assert str(err).startswith('RECUPERACAO_417_'+reason),str(err)
            controls.append(dict(change=list(mod or {}) or [reason],code=str(err)))
            return
        raise RuntimeError('Unexpected approval '+reason)
    for mod in [dict(modo='aplicar'),dict(sandbox=False)]:deny('SEM_DELIBERACAO',mod)
    for mod in [dict(fase='pre_selo'),dict(versao='v418'),dict(sem_bateria=True),dict(forcar_regeracao=True),
                dict(reparo_de_pino=True),dict(recibo_pre_selo='false'),dict(evento=1),dict(selo_anterior='invalid')]:
        deny('COMBINACAO_INVALIDA',mod)
    for k in ('kernel_recibo_sha256','bateria_sha256','criterios_sha256'):deny('PINOS_INCOMPLETOS',{k:None})
    deny('ORIGEM_INVALIDA',prior=old|{'version':'v416'})
    deny('CADEIA_INVALIDA',links=chain|{'sha256':'0'*64})
    deny('CADEIA_INVALIDA',links=chain|{'versoes':['v415','v417']})
    assert tool==pin(path)
    save(HERE/('GUARDAS_'+tool['sha256'][:16]+'.json'),dict(uso_producao=False,programa=tool,teste=pin(__file__),
            preservacao_campos_de_topo=list(extra),original_inalterado=True,recusas=controls,controle_positivo=pos))
    print('PASS',len(controls),list(extra))
if __name__=='__main__':run_tests()
