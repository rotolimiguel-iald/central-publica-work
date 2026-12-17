"""Summarize candidate evidence. Never write a BN receipt to the registry."""
from rehearse import *
from collections import Counter
def need(value, name):
    if not value: raise ValueError(name)
def check(rec):
    actual=pin(rec['path'])
    need(all(rec[k]==actual[k] for k in ('path','sha256')),'Changed input '+str(rec['path']))
    return Path(rec['path'])
def retain(original):
    path=HERE/('COPIA_ENSAIO_'+pin(original)['sha256'][:16]+'.json')
    if not path.exists():
        temp=path.with_suffix('.tmp')
        with temp.open('xb') as f:f.write(original.read_bytes())
        need(pin(temp)['sha256']==pin(original)['sha256'],'Archive differs')
        temp.rename(path)
    need(pin(path)['sha256']==pin(original)['sha256'],'Archive changed')
    return pin(path)
def compare():
    tool=pin(HERE/'sincronizar_bancada.py')
    tag=tool['sha256'][:16]
    deriv=HERE/('DERIVACAO_'+tag+'.json')
    proof=read(deriv)
    files=[deriv,check(proof['diff']),check(proof['candidata']),*[check(p) for p in proof['fontes']]]
    event=read(HERE/'EVENTO_1791.json')
    files.append(check(event['dados']['documento']))
    obs=sorted(HERE.glob('JANELA_*json'))[-1]
    files.extend([HERE/'CENTRAL_G1.json',HERE/'central_replay.py',HERE/'window_check.py',obs,
        HERE/'LEITOR_PRE418_SIMULACAO.json',HERE/'reader.py',HERE/'guard_tests.py',
        HERE/'standard.py',HERE/'compare.py',HERE/'read_rehearsal.py',Path(__file__)])
    live=read(obs)
    check(live['manifesto'])
    files.extend([check(x) for x in read(HERE/'CENTRAL_G1.json')['sources']])
    cases={}
    for name in ['PRE418_R38_','TARDIA_','APOS_TARDIA_PRE418_']:
        idx=HERE/(name+tag+'.json')
        files.append(idx)
        rec=check(read(idx)['recibo'])
        summary=read(rec)
        need(summary['script_sha256']==tool['sha256'] and summary['sandbox'] and
             summary['modo']=='ensaio' and not summary['producao'] and not summary['aplicacao'] and
             not summary['recusa'] and summary['bateria_resultado']['veredito']=='BATERIA_PASSA',name)
        tests=summary['bateria_resultado']['testes']
        need(Counter(t['resultado'] for t in tests)=={'PASSA':13,'NAO_EXECUTADO':1},name)
        skipped,=[t for t in tests if t['resultado']=='NAO_EXECUTADO']
        cases[name]=dict(fase=summary['fase'],resultado=summary['veredito'],aprovados=13,fora_da_fase=skipped['id'],
                         copia_recibo_ensaio=retain(rec))
        if name=='TARDIA_':
            need(skipped['id']=='T12_T13_T14_ATRATOR' and not summary['recibo_pre_selo'] and
                 summary['recuperacao_tardia']['pre_selos_ausentes']==['v416','v417'] and
                 summary['recuperacao_tardia']['autorizacao_operador'] is None,name)
            kernel=next(t['kernel_recibo'] for t in tests if t['id']=='T17_LEAN_KERNEL')
            measurements=kernel['terceiros']
        else:
            rd=HERE/('LEITURA_'+name+tag+'.json')
            files.append(rd)
            result=read(rd)
            need(result['leitor']==tool and result['leitura']['sha256']==pin(rec)['sha256'] and
                 result['leitura']['versao']=='v417' and skipped['id']=='T17_LEAN_KERNEL',name)
            cases[name]['leitor_pos_selo']='PASSA'
    guard=HERE/('GUARDAS_'+tag+'.json')
    controls=read(guard)
    need(controls['programa']==tool and len(controls['recusas'])==16,'negative controls')
    files.append(guard)
    for file in ['INTEGRACAO.json','CONTROLES.json','ENTRADA_PUBLICA.json','ENSAIO.json','CANDIDATO_LOCAL.json',
                 'CRITERIOS_v417.json','generate.py','controls.py','public_controls.py']:
        files.append(HERE/'t17'/file)
    t17=read(HERE/'t17/INTEGRACAO.json')
    need(t17['integracao']['sha256']==tool['sha256'] and t17['medidas']==measurements,'T17 identity')
    return dict(escopo='Comparação de duas rotas em cópias. Sem autorização, pré-selo oficial, atualização ou aceite.',
        versao='v417',origem=live['id'],producao=live['contrato'],instalacao=False,
        candidata=tool,passagens=cases,cenarios_central_sinteticos=read(HERE/'CENTRAL_G1.json')['fixtures'],
        controles_de_recuperacao=len(controls['recusas']),campos_preservados=controls['preservacao_campos_de_topo'],
        t17=measurements,controles_t17=t17['controles'],testemunhos_casa=t17['testemunhos_casa'],
        indicacao='4a favorável. 4b recomendada a rota regular antes de substituir a v417. Decisão do titular pendente.',
        historico_r37='Em apuração separada. Consultar a entrega à c1.',fontes=[pin(p) for p in dict.fromkeys(files)])
if __name__=='__main__':
    evidence=compare()
    save(HERE/'COMPARACAO_ROTAS.json',evidence)
    print(evidence['origem'],list(evidence['passagens']),len(evidence['fontes']))
