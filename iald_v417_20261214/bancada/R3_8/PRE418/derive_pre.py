"""Reuse the Central's jump reader and receipt writer with current pins, without installing any release."""
import difflib, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pre import *
SRC=WORK/'cadeia_de_selo/v413/bancada'
adapter='''from pre import *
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
     PINO_CADEIA_ARQ=str(HERE/'PRE418_SIMULACAO.json') if False else str(Q/'PINO_CADEIA.json'),
     VEREDITO_PRE_SELO=read(Q.parent/'FORMATOS_CENTRAL.json')['formatos']['v413']['esperado'],
     PINO_RECIBO_PRE_SELO_ARQ=str(STAGE/'PINO_RECIBO_PRE_SELO_v418.json'),
     PROVA_PRODUCAO_ARQ=str(STAGE/'PROVA_PRODUCAO_INTACTA_v418_pre_selo.json'))
U=SimpleNamespace(sha256_arquivo=lambda p:pin(p)['sha256'],ler_json=read,pinar=pin,gravar_json_novo=put_new)
HERE=str(Q)
'''
adapter=adapter.replace("str(HERE/'PRE418_SIMULACAO.json') if False else ","")
def generate():
    z=read(Q/'PLANO.json')
    assert z['fontes']==list(map(lambda x:pin(x['path']),z['fontes']))
    save(Q/'PINO_CADEIA.json',dict(cadeia=pin(CHAIN),origem=pin(Q/'PLANO.json'),elos=['v415','v416','v417']))
    fresh(Q/'pre_adapter.py',adapter.encode())
    artifacts=[pin(__file__),pin(Q/'pre_adapter.py'),pin(Q/'PLANO.json'),pin(Q/'PINO_CADEIA.json')]
    for file in ['conferir_recibo_pre_selo_salto_v413.py','gerar_pino_recibo_pre_selo_v413.py']:
        old=SRC/file
        text=old.read_text(encoding='utf8')
        checker=file.startswith('conferir')
        lines=text.splitlines()
        src='"""Pre-v418. Derived checks from the v413 jump for v415 through v416 to v417. No deployment."""\n'+text[text.index('\nimport sys\n')+1:]
        def subst(needle,repl):
            nonlocal src
            assert src.count(needle)==1,needle
            src=src.replace(needle,repl)
        subst('import delta_bn_v413 as DBN  # noqa: E402\nimport util_bn_v413 as U  # noqa: E402','from pre_adapter import DBN,U,Q,SNAP,receipt,plan,verify_real,OUT,pin')
        subst('pbn = lj(DBN.PINOS_BN_V411_ARQ)','pbn = {"esboco_R3_7":plan["fontes"][0]}')
        subst('pbat = lj(os.path.join(DBN.BATERIA_V412_DIR, "PINOS_BATERIA_v412.json"))','pbat = {"bateria":plan["fontes"][1]}')
        if checker:
            subst(lines[60],'rc_lancador = receipt["rc"]')
            assert src.count('[DBN.VERSAO_DO_PRE_SELO]')==2
            src=src.replace('[DBN.VERSAO_DO_PRE_SELO]','["v416", DBN.VERSAO_DO_PRE_SELO]')
            subst('with open(p, "wb") as fh:', 'with open(p, "xb") as fh:')
            src=src.replace('v413\\\\base_v412','copia preservada da v412')
        else:
            subst(lines[53],'RC = receipt["rc"]')
            subst(lines[42],'LANC = str(Q/"pre.py")')
            subst(lines[155],lines[155].replace('os.path.join(HERE, "snap_producao_v413.py")','str(SNAP)'))
            subst('\n'.join(lines[160:167]),'''    "servico_da_bancada": {"contratos":verify_real()["contrato"], "nota":"GET local /api/contratos. Sem intervenção."},
    "copias_das_listas": copiados,
    "esta_tarefa_escreveu_so_em": [OUTB,DBN.PINO_RECIBO_PRE_SELO_ARQ,DBN.PROVA_PRODUCAO_ARQ,str(Q)],''')
            subst(lines[213],'''        "T17 da v418 requer o selo e o kernel reais da v418. Sem aceite antecipado.",''')
            subst(lines[214],'''        "Manter os dois registros de instalação e seus backups até o fechamento da Bancada. Não repetir a passagem tardia.",''')
            subst('d_prova = U.gravar_json_novo', '''assert utilizavel and tudo_igual and recibo_entre_as_fotos and not motivos, motivos
assert pin(conf["script"]["path"])["sha256"]==conf["script"]["sha256"]
assert all(x=="PASSA" for x in sub.values()) and len(sub)==3
assert all(rotulo["sha256"]==sha(rotulo["path"]) for rotulo in snaps["final"][0]["chaves"])
assert not os.path.exists(DBN.PINO_RECIBO_PRE_SELO_ARQ)
d_prova = U.gravar_json_novo''')
            src=src.replace('v413/base_v412','copia preservada da v412')
        for a,b in [('v411 -> v412','v415 -> v416 -> v417'),('v411','v415'),('v412','v417'),('v413','v418'),('V411','V415'),('V412','V417'),('R3.6','R3.7'),('R3_6','R3_7'), ('r36_','r37_')]:src=src.replace(a,b)
        f=Q/file.replace('v413','v418')
        compile(src,str(f),'exec')
        fresh(f,src.encode('utf8'))
        dif=''.join(difflib.unified_diff(text.splitlines(True),src.splitlines(True),old.name,f.name))
        diff=f.with_suffix('.diff')
        fresh(diff,dif.encode('utf8'))
        artifacts.extend(map(pin,[old,f,diff]))
    save(Q/'DERIVACAO_PRE.json',dict(arquivos=artifacts,regra='Cadeia de três versões e ensaio regular sem escrita na Bancada.'))
    print('Prepared',len(artifacts))
if __name__=='__main__':generate()
