"""Verify the preserved tests before readying evidence for c1. No production operations."""
import ast
from rehearse import *
from bundle import need, check
def changes(path):
    mod=ast.parse(path.read_bytes())
    return {n.name:ast.dump(n,include_attributes=False) for n in mod.body if isinstance(n,ast.FunctionDef)}

def regression(tool):
    paths=list((HERE/'legacy/results').glob('*/summary.json'))
    passed=[]
    for path in paths:
        s=read(path)
        if s['inputs']['target']==tool['sha256'] and s['passed_snapshot'] and s['target_unchanged'] and not s['io_denials']:
            passed.append(path)
    if not passed: raise ValueError('Waiting for verified historical suite '+tool['sha256'][:16])
    p=sorted(passed)[-1]
    runs=read(p)
    counts={}
    receipts=[pin(p)]
    for r in runs['suites']:
        target=p.parent/r['report']
        old=read(target)
        need(r['ok'] and r['exit_code']==0 and not r['differences'] and r['sha256']==pin(target)['sha256'],'bad suite')
        need(old['n']==old['passa']==len(old['testes'])==r['count']==r['expected'] and old['falha']==0 and all(t['ok'] is True for t in old['testes']),'negative suite result')
        receipts.append(pin(target))
        counts[r['suite']]=r['count']
    need(counts==dict(pinos_p00=15,executor=28,hermetico=145),'incomplete regression')
    return dict(target=tool,tests=counts,count=sum(counts.values()),evidence=receipts)

def collect():
    root=HERE/'COMPARACAO_ROTAS.json'
    table=read(root)
    for source in table['fontes']: check(source)
    for case in table['passagens'].values():check(case['copia_recibo_ensaio'])
    prog=table['candidata']
    check(prog)
    previous=changes(BASE)
    current=changes(HERE/'sincronizar_bancada.py')
    diff=dict(inalteradas=sum(1 for k,v in previous.items() if current.get(k)==v),
              alteradas=[k for k in previous if k in current and previous[k]!=current[k]],
              acrescentadas=[k for k in current if k not in previous],removidas=sorted(previous.keys()-current.keys()))
    need(set(diff['alteradas'])=={'regenerar','verificar_kernel_recibo','rodar_bateria','main'} and not diff['removidas'],'unexpected scope')
    origin=read(HERE/'EVENTO_1791.json')['dados']
    questions=Path(origin['perguntas_ao_operador']['path'])
    exact=[x for x in questions.parent.glob(questions.name+'*') if pin(x)['sha256']==origin['perguntas_ao_operador']['sha256']]
    need(exact and questions.read_bytes().startswith(exact[0].read_bytes()),'Recheck questions 4a and 4b')
    ledger=[json.loads(s) for s in Path('C:/IALD/PROGRAMA_IALD/eventos.jsonl').read_bytes().splitlines()]
    related=[(e['seq'],e['tipo']) for e in ledger if e['seq']>1791 and e['dados'].get('unidade')==read(HERE/'EVENTO_1791.json')['dados']['unidade']]
    print('Related events',related[-6:])
    need(not any(x[1]=='SINCRONIZACAO_BANCADA' for x in related),'Read management decision')
    check(next(x for x in table['fontes'] if Path(x['path']).name=='derive.py'))
    form=read(HERE/'FORMATOS_CENTRAL.json')
    check(form['comparacao'])
    for row in form['formatos'].values():check(row['origem'])
    tests={v:regression(t) for v,t in [('R3.7',pin(BASE)),('R3.8',prog)]}
    extra=[pin(HERE/f) for f in ['AVISO_C1_JANELA.json','COMPARACAO_ROTAS.json','FORMATOS_CENTRAL.json','profile_check.py',
              'R37_R38.diff','legacy/cases.json','legacy/README.md','legacy/run_legacy.py','legacy/fixture_guard.py','review.py']]
    return dict(estado='CANDIDATA_PARA_REVISAO_C1',aplicada=False,oficial=False,autorizacao_operador=None,
            pergunta_4_original=pin(exact[0]),perguntas_ativas=pin(questions),regressoes=tests,diferencas_funcoes=diff,
            rotas=table['passagens'],t17=table['t17'],controles_t17=table['controles_t17'],controlo_recuperacao=table['controles_de_recuperacao'],
            arquivos=extra,limites=['Verificação das capturas do kernel, sem recompilação Lean.', 'O executor antigo usa sincronizador simulado.',
            'A simulação do quadro usa dados de teste. A v418 ainda depende de selo, ensaio oficial e atos próprios.',
            'A candidata de ensaio barra --producao e não contém a decisão do titular. Não usar seus recibos como oficiais.'])
if __name__=='__main__':
    report=collect()
    save(HERE/'REVISAO_PARA_C1.json',report)
    print(report['estado'],report['diferencas_funcoes']['inalteradas'],[r['count'] for r in report['regressoes'].values()])
