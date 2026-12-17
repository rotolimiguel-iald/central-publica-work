"""Join read-only receipts. No server, no import of application code."""
from pathlib import Path
import sys,json,hashlib,statistics
L=Path(__file__).resolve().parent
G=L.parent
P=G.parent/"iald_carteira_jev_20261215"/"latency_c"
A=Path(r"C:\IALD\projetos_pyhton\IALD")
def H(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def J(path):return json.loads(path.read_bytes())
def put(path,b):
    assert path.parent==L and path.resolve()==path and not path.exists()
    tmp=path.with_suffix(path.suffix+'.tmp')
    with tmp.open('xb') as f:f.write(b)
    assert tmp.read_bytes()==b
    tmp.rename(path)
def mib(n):return round(n/1048576,3)
def med(seq):return round(statistics.median(seq),4)
guards=J(L/'GUARDS.json')
public=J(L/'NONPILOT.json')
assert guards["status"]=='PASS' and public["default_call_separate"]
assert guards["version"]==H(L/'retained/B/VERSIONS.json')
assert guards["test"]==H(L/'guards_r2.py') and public["test_sha256"]==H(L/'ordinary.py')
ref=J(P/'C3.json')
fp=ref['fingerprints']
assert len(fp)==13 and fp==public['fingerprints']
assert ref['pointer']==H(A/'iald_nucleo_fixo.json')
arms={}
for arm in "AB":
    directory=L/'retained'/arm
    run=J(directory/'VERSIONS.json')
    start=J(directory/'START.json')
    done=J(directory/'DONE.json')
    calls=[J(directory/f'CALL{i}.json') for i in range(1,5)]
    assert run['reference']==H(P/'C3.json') and run['pointer']==ref['pointer']
    assert start['version']==H(directory/'VERSIONS.json') and done['source']==start['script']==H(L/'retained.py')
    assert run['identity']['release']=='v417'
    for f,r in run['modules'].items():
        assert H(directory/f)==H(Path(r['path']))==r['sha256']
        assert H(A/f)==r['installed']
        if (P/'stage'/f).exists():assert H(P/'stage'/f)==r['installed']
    assert all(x['fingerprints']==fp and not x['different_from_C3'] and x['arm']==arm for x in calls)
    assert all(x['shared_with_startup']==(arm=='B') and (x['index_id']==start['index_id'])==(arm=='B') for x in calls)
    steady={k:med(x['ms'][k] for x in calls[1:]) for k in calls[0]['ms']}
    rss_rows=[{name:mib(k['rss_bytes']) for name,k in x['memory'].items()} for x in calls]
    arms[arm]=dict(python=run['python'],versions=run['modules'],startup_ms=start['ms'],first_ms=calls[0]['ms'],
        next_median_ms=steady,next_range_ms=[min(x['ms']['to_first_result'] for x in calls[1:]),max(x['ms']['to_first_result'] for x in calls[1:])],
        startup_rss_mib=mib(start['memory']['retained']['rss_bytes']),first_rss_mib=rss_rows[0],
        next_median_rss_mib={key:med(x[key] for x in rss_rows[1:]) for key in rss_rows[0]},
        peak_rss_mib=mib(max(calls[-1]['memory']['released']['peak_rss_bytes'],start['memory']['retained']['peak_rss_bytes'])),
        boot_to_first_compute_ms=round(start['ms']+calls[0]['ms']['to_first_result'],4),
        raw_prefix=f'retained/{arm}',calls=4)
    print(arm,arms[arm]['startup_ms'],arms[arm]['first_ms'],steady,arms[arm]['startup_rss_mib'],arms[arm]['peak_rss_mib'],arms[arm]['first_rss_mib'],arms[arm]['next_median_rss_mib'])
threads=J(L/'retained/B/THREADS.json')
assert threads['matches_C3']
a,b=arms.values()
changed=[n for n,v in a['versions'].items() if v['sha256']!=b['versions'][n]['sha256']]
reduction={q:round(100*(1-b[q]['to_first_result']/a[q]['to_first_result']),2) for q in ('first_ms','next_median_ms')}
print(changed,reduction)
evidence={str(p.relative_to(L)).replace('\\','/'):H(p) for p in sorted(L.rglob('*')) if p.is_file() and p.suffix in ('.json','.py') and p.name not in ('RESULTADO.json','RESUMO.md')}
result=dict(unit="F9.APP_JEV_RAM_20261215",task="fix",revision=2,status="PASS_LOCAL_PUBLIC_V417",order=["B","A"],
            controls=arms,changed_modules=changed,output_hashes=fp,comparisons=104,threads=threads,guards=guards,
            ordinary=public['default_call_separate'],reduction_percent=reduction,evidence=evidence,
            limits=["Somente a captura pública e a busca local", "Um startup e quatro pedidos por variante", "Medições brutas do processo Windows", "Sem providências de implantação"])
put(L/'RESULTADO.json',(json.dumps(result,indent=2,ensure_ascii=False)+'\n').encode())
text="""# JEV e índice Lean público em RAM • v417

[REAL] **Controle A** corresponde ao código instalado e aos dois módulos da versão anterior em latency_c/stage. **Candidata B** usa a pré-carga pública. As cópias, hashes e versões ficam em retained/A e retained/B. A chamada de startup e os quatro pedidos ocorreram no mesmo processo de cada variante. Processos separados, ordem B e A, Python -I -B -X utf8, sem rede, serviços, contas ou provedores. O ensaio chama diretamente ScienceSnapshot.capture e a busca do catálogo. O objeto inicial permanece retido como no servidor.

| Tempo em ms | A | B |
|---|---:|---:|
"""
def row(name,x,y):return f"| {name} | {x:.2f} | {y:.2f} |\n".replace('.',',')
text+=row("Startup",a['startup_ms'],b['startup_ms'])
for label,key in [('Pedido 1','first_ms'),('Mediana dos pedidos 2 a 4','next_median_ms')]:
    for measurement,desc in [('capture','captura'),('first_search','primeira busca Lean'),('to_first_result','até o primeiro resultado'),('warm_search','repetição da busca')]:
        text+=row(label+' · '+desc,a[key][measurement],b[key][measurement])
text+=f"""
Nos pedidos 2 a 4 o total até o resultado variou de {a["next_range_ms"][0]/1000:.2f} a {a["next_range_ms"][1]/1000:.2f} s no controle e de {b["next_range_ms"][0]/1000:.2f} a {b["next_range_ms"][1]/1000:.2f} s na candidata.

A primeira busca usa the_angle_is_the_projection. As medianas são calculadas separadamente. A medição até o resultado inclui uma amostragem de RSS logo após a captura. A primeira captura do piloto reutiliza também o vocabulário carregado no startup da candidata. A diferença de tempo não isola o efeito do índice Lean.

| Memória residente em MiB | A | B |
|---|---:|---:|
"""
text+=row('Após startup',a['startup_rss_mib'],b['startup_rss_mib'])
for label,key in [('Pedido 1','first_rss_mib'),('Mediana dos pedidos 2 a 4','next_median_rss_mib')]:
    for measurement,desc in [('captured','após captura'),('first_result','após a busca'),('released','após soltar o pedido e coletar lixo')]:
        text+=row(label+' · '+desc,a[key][measurement],b[key][measurement])
text+=row('Pico do processo até o fim do pedido 4',a['peak_rss_mib'],b['peak_rss_mib'])
text+=f"""
A memória residente é WorkingSetSize do processo Python em Windows. PeakWorkingSetSize registra o pico acumulado. Os recibos contêm bytes e PrivateUsage em cada ponto. A pasta A na raiz é um ensaio preliminar com liberação do objeto inicial. Foi excluído da comparação por não reproduzir a retenção do servidor.

## Verificações

- 13 saídas em cada um dos oito pedidos coincidiram pelo SHA-256 do JSON canônico da referência anterior C3. A ordem das listas foi preservada. Nenhuma tolerância numérica. O ensaio adicional conferiu a API comum e o piloto no mesmo processo.
- Em B, os quatro catálogos do piloto receberam exatamente o objeto de índice da inicialização por identidade Python. Na chamada comum fora do piloto o índice era próprio e imediato. Não houve retenção dos objetos de pedido depois de liberados.
- Oito buscas simultâneas no índice v417 real coincidiram com a referência. Também foram testados oito pedidos concorrentes em uma montagem sintética com catálogos distintos e um índice. O teste de imutabilidade cobre atributos, blocos, contagens, listas de ocorrências e isolamento dos resultados.
- {len(guards['negatives'])} recusas previstas, inclusive alteração de ponteiro durante publicação, conteúdo adulterado com mesmo tamanho e fonte ausente. Mudanças válidas de ponteiro, ordem ou digest das fontes produziram índice local sob demanda. Uma falha ao emitir o recibo inicial por colisão do nome pin foi corrigida em guards_r2.py e o ensaio inteiro foi repetido.
- Pino da candidata iald_science_snapshot.py medido em disco — {b['versions']['iald_science_snapshot.py']['sha256']}.

[OPEN] Uma execução de startup por versão, três amostras posteriores e ordem fixa. Variação de carga do computador e caches do sistema pode afetar a comparação. Os números não medem conversa, roteamento remoto, tempo até o primeiro token ou a instalação. Sem alterações na produção ou na memória da missão.

[Resumo em JSON](RESULTADO.json) · [Testes de guarda](GUARDS.json) · [API comum](NONPILOT.json) · [Concorrência real](retained/B/THREADS.json).
"""
put(L/'RESUMO.md',text.encode())
print('receipt',H(L/'RESULTADO.json'))

