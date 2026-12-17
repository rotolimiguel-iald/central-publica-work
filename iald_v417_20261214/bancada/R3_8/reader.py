from rehearse import *
import importlib.util
spec=importlib.util.spec_from_file_location('source',BASE)
tool=importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)
b=PREV/'B22'
can,_=tool.carregar_canonical(b)
a=tool.estado_anterior(b,can)
meta=read(HERE/'PRE418_SIMULACAO.json')
chain=tool.carregar_cadeia_de_selos(meta['cadeia']['path'],meta['cadeia']['sha256'])
t=chain['elos'][-1]
args=[meta['recibo']['path'],a,b,False,meta['recibo']['sha256'],t['selo']['path'],t['kernel_manifesto']['path'],chain]
r=tool.conferir_recibo_pre_selo(*args)
assert r['versao']=='v417' and r['salto']['proxima_a_selar']=='v418'
results={}
for test,n,v in [('ausencia_cadeia',7,None),('pino_recibo_errado',4,'0'*64),('selo_outro_elo',5,chain['elos'][0]['selo']['path'])]:
    wrong=args.copy()
    wrong[n]=v
    try:
        tool.conferir_recibo_pre_selo(*wrong)
    except tool.Recusa as e:
        results[test]=str(e)[:240]
    else:
        raise RuntimeError('Sem recusa: '+test)
save(HERE/'LEITOR_PRE418_SIMULACAO.json',dict(ensaio=True,oficial=False,origem=meta,leitura=r,recusas=results))
print(r['versao'],r['salto']['proxima_a_selar'],results)
