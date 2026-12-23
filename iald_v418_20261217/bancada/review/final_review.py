import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from independent import W,B,C,R,D,Q,read,match,pin,put,require,events,sha,pre,raw,kp,cp,tool,inst
def deliver():
    m=read(R/'MEDICOES.json')
    p=read(R/'POS_SELO.json')
    b=read(R/'BATERIA_CONFERIDA.json')
    ev=events()
    verdict=read(B/'POST.log')
    receipt=Path(verdict['recibo'])
    require(sha(receipt)==verdict['recibo_sha256']==read(B/'END.json')['outputs'][0]['sha256'],'receipt')
    require(read(receipt)['fim_utc']==p['fim_utc'],'time')
    for record in p['arquivos']+m['cadeia']['fontes']+m['kernel']['fontes']+b['fontes']:match(record)
    for group in p['grupos']:match(group['evidencia'])
    current=[n for n,e in ev.items() if e['tipo']=='SINCRONIZACAO_BANCADA' and e['dados'].get('versao')=='v418']
    cycle=list(C.glob('bancada_B3*/RECIBO*418*.json'))
    med=p['inventarios_iguais']
    lines=[]
    def row(files,scope):
        lines.append(dict(arquivos=[pin(f) for f in files],leitura=scope))
    row([W/'ORIGINAL.txt',W/'BENCH_ACEITE.json',D/'custodia_G1/decisoes/BN_DISPENSADO_v418.json'],
        'Ordem da atualização, consentimento do ensaio único e dispensa para publicação têm escopos próprios.')
    row([inst,C/'PINO_RECIBO_PRE_SELO_v418.json',raw,Path(pre['cadeia_de_selos']['path'])],
        'Pino conferido pelo instalador. O salto usa o bruto de v417 e a cadeia sem estendê-la ou fabricar pré-selo. Três instalações consecutivas e nove backups conferidos.')
    row([B/'T17.log',B/'T17_SHORT.log',kp,cp,B/'DELTA.json'],
        'Primeira cópia falhou antes de T17. Na árvore curta passaram os testemunhos da casa e os critérios. Terceiros herdados sem exceção e sem bandeira. A nota e a definição da impressão têm rótulos herdados da v415. A base efetiva é v417.')
    row([B/'run_post.py',B/'PREFLIGHT_BATERIA.json',B/'run_post_verified.py',B/'BATERIA_VINCULO_v418.json',B/'PINO_UM_PY_v418.json',B/'PINOS_BN_v418.json'],
        'Primeira comparação parou antes do lançamento. Apenas o pino de versão do grupo exclusivo do pré-selo mudou. Todos os 13 grupos aplicáveis ao pós-selo mantêm identidade.')
    row([B/'INPUTS.json',B/'START.json',B/'END.json',B/'POST.log',receipt],
        'Um recibo do ensaio, retorno zero, 13 PASSA, zero falhas e um grupo anterior. T17 passou cruzado com o pré-selo. A precedência da portaria usa fim_utc, pois o stamp do contrato foi gerado na hora local embora o texto diga UTC.')
    row([B/('chaves_'+label+'.json') for label in ('antes','depois','final')],
        'Listas sem erros, conferidas pelo conteúdo descompactado nas três etapas. Igualdade de caminho, tipo, tamanho e mtime. Os cinco arquivos-chave foram conferidos por SHA256. Não é uma leitura de conteúdo de todos os arquivos inventariados.')
    row([Path(p['candidato']['pino_candidato']['path']),receipt.parent/'CONTRATO_CANONICO_B23.md',R/'CONDICOES.md'],
        'Cópia B23 em modo ensaio, sem evento e sem aplicação. As chaves de B22 foram preservadas, extensions já ausente. Não copiar o candidato diretamente.')
    for name in ['PREPARACAO.json','ENTREGA.json','PLANO_C1.json']:
        f=B/name
        if not f.is_file():continue
        j=read(f)
        if name=='ENTREGA.json':
            require(j['activated'] is False and match(j['post_seal'])==receipt,'handoff')
            for ref in j['evidence']:match(ref)
        if name=='PREPARACAO.json':
            for ref in j['source_pins']+list(j['inputs'].values()):match(ref)
        if name=='PLANO_C1.json':
            require(j['event_after_utc']==p['fim_utc'] and j['rehearsal_result']==verdict['veredito'],'plan')
        row([f],'Conferência dos vínculos do preparador, sem aceite de produção.')
    out=dict(unidade='F9.APP_V418_20261217',autor='revisão independente da Bancada',revisor=read(W/'BENCH_ACEITE.json')['revisor'],
       estatuto='[REAL] Revisão documental, reprodução independente do delta e conferência dos logs da execução única.',
       resultado='ENSAIO_POS_SELO_CONFERIDO',status_producao='NAO_APROVADA',aprovacao_c1=False,autorizacao_de_aplicar=False,
       base='B22/v415',alvo='B23/v418',fim_utc=p['fim_utc'],recibo=pin(receipt),veredito=verdict['veredito'],
       inventarios={k:med[k][0] for k in ('bancada','nos')},quadro_ate=max(ev),eventos_sincronizacao_v418=current,
       recibos_ciclo=[str(f) for f in cycle],observacao_get_previa=p['observacao_anterior'],
       por_arquivo=lines,condicoes_abertas=[
          'Despacho de c1 sobre o salto regular R3.7 sem exceção de terceiros, identificação do rito de autorização e evento nominal posterior ao ensaio.',
          'Auxiliares do ciclo B23 com suporte ao veredito de salto, drenagem por identidade e plano de reversão inclusive se o religamento ou a RAM divergirem após a troca.',
          'Parada, aplicação e religamento com recibos próprios e leitura positiva da identidade servida. Preservação do piloto no processo do app requer evidência separada.'],
       evidencias=[pin(R/n) for n in ('PLANO.md','MEDICOES.json','BATERIA_CONFERIDA.json','POS_SELO.json','CONDICOES.md','independent.py','compare_battery.py','check_post.py','final_review.py')])
    put('REVISAO.json',out)
    print(out['quadro_ate'],current,len(lines),pin(R/'REVISAO.json'))
if __name__=='__main__':deliver()
