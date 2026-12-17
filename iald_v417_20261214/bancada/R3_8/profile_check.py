"""Compare historical verdict formats to the two simulated results without invoking installers."""
import ast, re
from rehearse import *

def expected(path, gen, old, sealed):
    tree=ast.parse(path.read_bytes())
    expr,=[n for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1 and
         isinstance(n.targets[0],ast.Name) and n.targets[0].id=='VEREDITO_PRE_SELO']
    v=expr.value
    if isinstance(v,ast.Constant):
        text=ast.literal_eval(v)
    else:
        assert isinstance(v,ast.BinOp) and isinstance(v.op,ast.Mod) and isinstance(v.right,ast.Tuple)
        assert [n.id for n in v.right.elts]==['N_DO_SALTO','BANCADA_ANTERIOR','VERSAO_DO_PRE_SELO']
        text=ast.literal_eval(v.left)%(gen+1,old,sealed)
    return dict(origem=pin(path),linha=expr.lineno,esperado=text)

def report():
    tag=pin(HERE/'sincronizar_bancada.py')['sha256'][:16]
    record=read(HERE/'COMPARACAO_ROTAS.json')
    m=re.fullmatch(r'B([0-9]+)-(v[0-9]+)-[0-9]+-R[0-9]+',record['origem'])
    assert m
    chain=read(HERE/'CADEIA_V415_V417.json')
    version=chain['elos'][-1]['versao']
    methods={}
    for v in ('v413','v415'):
        methods[v]=expected(WORK/'cadeia_de_selo'/v/'bancada'/('delta_bn_'+v+'.py'),int(m[1]),m[2],version)
    results={}
    for name in ('PRE418_R38_','APOS_TARDIA_PRE418_'):
        entry=record['passagens'][name]
        receipt=entry['copia_recibo_ensaio']
        assert pin(receipt['path'])==receipt
        r=read(receipt['path'])
        assert r['sandbox'] and not r['producao'] and r['fase']=='pre_selo' and r['nos']['UM_VERSION']==version
        assert r['veredito']==entry['resultado']
        matches={v:method['esperado']==r['veredito'] for v,method in methods.items()}
        assert matches=={'v413':name=='PRE418_R38_', 'v415':name=='APOS_TARDIA_PRE418_'}
        results[name]=dict(recibo=receipt,veredito=r['veredito'],leitura_esperada=matches)
    scope='Comparação dos textos exatos de veredito lidos por AST. Sem executar instalador, emitir pino, decidir a rota ou certificar a v418.'
    return dict(escopo=scope,fonte=pin(__file__),comparacao=pin(HERE/'COMPARACAO_ROTAS.json'),formatos=methods,resultados=results)
if __name__=='__main__':
    data=report()
    save(HERE/'FORMATOS_CENTRAL.json',data)
    print({k:v['leitura_esperada'] for k,v in data['resultados'].items()})