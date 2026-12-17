from pre import *
import os, json
from types import SimpleNamespace
from window_check import verify_real
receipt=read(Q/'EXECUCAO.json')
assert receipt['rc']==0 and receipt['recibo']==pin(receipt['recibo']['path'])
assert receipt['stdout']==pin(OUT/'etapa1_stdout.txt')
plan=read(Q/'PLANO.json')
assert all(x==pin(x['path']) for x in plan['fontes'])
assert plan['leitura']['manifesto']==pin(LIVE/'canonical_contracts.json') and read(CHAIN)==links()
def put_new(path, obj):
    p=Path(path)
    assert p.parent in (OUT,STAGE) and not p.exists()
    if p.parent==STAGE:
        assert p.name in ('PINO_RECIBO_PRE_SELO_v418.json','PROVA_PRODUCAO_INTACTA_v418_pre_selo.json')
        assert obj.get('utilizavel_como_recibo_pre_selo_do_B_n',obj.get('producao_intacta')) is True
        obj['emissor']='codex-app-bancada-v417-01a094df'
        obj['aceite_4a_4b']=pin(Q/'ACEITE.json')
        obj['escopo_gerencia']='Conferência técnica prévia da rota regular. Revisão da c1 pendente. Sem ordem de aplicar.'
    save(p,obj)
    return str(p)
DBN=SimpleNamespace(OUTB_PRE_SELO=str(OUT),SANDBOX_CURTO=str(Q),PRODUCAO=str(LIVE),BANCADA_ANTERIOR='v415',
     BASE_UM_PY_ANTERIOR=str(SOURCES[-1]),BASE_BANCADA_ANTERIOR=str(SOURCES[0]),VERSAO_DO_PRE_SELO='v417',
     BANCADA_PINA_HOJE_FIXADA_V415={'deployment_id':plan['leitura']['id']},UM_VERSION_BN='v418',
     PINO_CADEIA_ARQ=str(Q/'PINO_CADEIA.json'),
     VEREDITO_PRE_SELO=read(Q.parent/'FORMATOS_CENTRAL.json')['formatos']['v413']['esperado'],
     PINO_RECIBO_PRE_SELO_ARQ=str(STAGE/'PINO_RECIBO_PRE_SELO_v418.json'),
     PROVA_PRODUCAO_ARQ=str(STAGE/'PROVA_PRODUCAO_INTACTA_v418_pre_selo.json'))
U=SimpleNamespace(sha256_arquivo=lambda p:pin(p)['sha256'],ler_json=read,pinar=pin,gravar_json_novo=put_new)
HERE=str(Q)
