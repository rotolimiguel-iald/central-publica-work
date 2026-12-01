import json,hashlib
from pathlib import Path
from datetime import datetime,timezone
W=Path(__file__).resolve().parent
def load(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,obj):
    with (W/name).open("x",encoding="utf8") as f:json.dump(obj,f,indent=2,ensure_ascii=False,allow_nan=False)
reviews=["METHOD_FINAL.json","REVIEW_FINAL_RESULT.json","METHOD_FRONTIER_FINAL.json","FAST_RESULT_REVIEW.json","FAST_RESULT_METHOD.json"]
for name in reviews:
    if not (W/name).exists():raise FileNotFoundError(name)
runs={}
points=[]
for folder in ["run01","frontier01","fast01"]:
    d=W/folder;plan=load(d/"FROZEN.json")
    for path,pin in plan["pins"].items():
        if sha(Path(path))!=pin:raise ValueError("frozen source changed "+path)
    raw=[json.loads(x) for x in (d/"TIMINGS.jsonl").read_text().splitlines()]
    assert raw[-1]["kind"]=="finished"
    pairs=[r for r in raw if r["kind"]=="paired"]
    validation=[r for r in raw if r["kind"]=="validation"]
    validated_codes=sum(len(v["j"]) for v in validation)
    timed_codes=sum(len(v["j"]) for r in pairs for v in r["arms"].values())
    runs[folder]=dict(pairs=len(pairs),diagnostics=len(validation),refusals=[r for r in raw if r["kind"]=="refusal"],
        validated_codes=validated_codes,timed_output_codes=timed_codes,
        pins_verified=len(plan["pins"]),files={n:dict(path=str(d/n),sha256=sha(d/n)) for n in ["FROZEN.json","TIMINGS.jsonl","RESULT.json","TELEMETRY.json"]})
    points+=load(d/"TELEMETRY.json")
latest=load(W/"fast01/RESULT.json")
table=[]
for n in [20,22,24]:
    v=latest["configurations"][f"n{n}_batch64"]["request_ms"]
    table.append(dict(variables=n,batch=64,distinct_formulas=4,repetitions_per_formula=16,
        B_ms=v["median_ms"]["B"],C_ms=v["median_ms"]["C"],paired_median_reduction_percent=100*v["gain"],
        reduction_ci95_percent=[100*x for x in v["ci95"]],passed=v["pass_target"],p95=v["p95"]))
after=load(W/"HEALTH_AFTER.json");before=load(W/"HEALTH_BEFORE.json")
for port in ["18777","8082","8081","18081"]:assert after["local_services"][port]["http"]==200
assert after["local_services"]["18777"]["um_py_sha256"]==before["local_services"]["18777"]["um_py_sha256"]
report=dict(status="MEASURED_EXACT_COUNTS_AND_REVIEWED",utc=datetime.now(timezone.utc).isoformat(),
    unit="F9.RTX5090_LOTES_V413",reference=str(W/"SESSION_REFERENCE.json"),scope="Protótipo CUDA isolado; ensaios de engenharia com fórmulas do kernel e instâncias derivadas identificadas.",
    findings=[
        dict(statute="REAL",text="O relógio beta do primeiro leitor correspondia à v413. A enumeração anterior conservava o contrato de precisão, mas não implementava o resumo por fronteira."),
        dict(statute="REAL",text="A ordem separada das implicações de cada par manteve fronteira plena. Agrupar componentes reduziu a largura dos controles de igualdade de 20/22/24 para 2, preservando o histograma."),
        dict(statute="DERIVED",text="O contador inteiro carrega a multiplicidade das células: extrai o coeficiente constante K, soma extensões ao retirar variáveis e aplica uma vez os bits livres. O código devolve 4K sob o contrato de SondaContagem."),
        dict(statute="REAL",text="A preparação Python tornou o caminho C mais lento em n20 na primeira rodada; a segunda versão faz o agrupamento no código compilado e amplia os lotes. As duas rodadas estão preservadas."),
        dict(statute="REAL",text="Na rodada final, lote64 passou no critério de tempo e precisão em n20/22/24. Lote8/n20 e lote32/n20 não passaram no critério estatístico completo.")],
    final_batch64=table,runs=runs,
    telemetry=dict(max_sampled_temperature_c=max(p["temp_c"] for p in points),min_sampled_free_mib=min(p["free_mib"] for p in points),
        buffers_upper_bound_bytes=load(W/"fast01/FROZEN.json")["buffer_admission"]["total_upper_bytes"],samples=len(points),scope="Amostragem compartilhada da GPU, sem atribuição causal de energia."),
    services_after=after["local_services"],
    source_constraints=dict(um_py_executed=False,originals_modified=False,scientific_gate_changed=False,hardware_settings_changed=False,
        source_formula_inventory="16 fórmulas literais do kernel, controles e famílias DERIVED; nenhum corpus SAT de produção identificado nas operações físicas consultadas da Bancada."),
    limits=["Quatro fórmulas distintas por dimensão cronometrada, repetidas para formar lotes; não são 64 instâncias independentes.",
        "As estatísticas são exploratórias por configuração sobre 20 pares; cada tempo primário inclui o preparo e o transporte.",
        "A versão C admite fronteira densa de até20 bits. Quatro casos na ordem original com22/24 bits foram recusados; a permutação por componentes os admitiu com largura2.",
        "O ganho vale para estas implementações e cargas. O teorema do relógio não garante aceleração universal de CUDA.",
        "O protótipo não substituiu o serviço da Bancada ou o runtime do aplicativo; não houve alteração de binário mobile."],
    reviews={n:dict(path=str(W/n),sha256=sha(W/n),verdict=load(W/n).get("veredito")) for n in reviews},
    reproduction=["C:\\Python314\\python.exe -B -X utf8 fast_stats.py fast01",
        "Para uma nova aquisição deliberada: fast_run.py freeze NOVO_DIRETORIO; fast_run.py run NOVO_DIRETORIO. A rodada antiga não é sobrescrita."],
    artifacts={n:dict(path=str(W/n),sha256=sha(W/n)) for n in ["frontier_fast.cu","frontier_fast.h","frontier_fast.dll","FRONTIER_FAST_ABI.json","FRONTIER_FAST_BUILD.json","fast_run.py","FAST_METHOD_REVIEW.json","FAST_REVIEW.json","corpus/HANDOFF_SOURCE.json","corpus/CPU_REFERENCE.json","corpus/FRONTIER_CONTROLS_REFERENCE.json"]})
save("DELIVERY.json",report)
route=dict(tipo="RESULTADO",rota_id="infra.gpu.rtx5090.leitor_beta_v413",dominio="INFRA_GPU",
    titulo="v413 em lotes e compressão por fronteira na RTX 5090",
    pergunta="Recuperar ganho em n>=20 mantendo contagem exata e conferir aderência ao kernel",
    dados=["Fórmulas literais e instâncias derivadas das fontes v413; handoff Kimi informado pelo operador"],
    metodo="A/B e B/C pareados, agenda e código pinados; oráculos independentes, frontend compilado, medidas de preparo e transporte.",
    resultado=json.dumps(table,ensure_ascii=False),veredito="LOTE64_PASS_N20_N22_N24_CONTAGEM_EXATA",
    estatuto="REAL",status="EXAMINADA",olhou_dados=True,
    defeito="Lote8/n20 e lote32/n20 sem ganho estatístico suficiente. Fronteira larga pode recusar. Famílias derivadas não são corpus de produção.",
    nao_refazer="Três rodadas e negativos preservados; consultar recibos antes de repetir.",
    proximo_passo="Avaliar novas famílias conectadas e uso do seletor por geometria antes de promover à Bancada.",
    onde=str(W/"frontier_fast.cu"),artefatos=[str(W/"DELIVERY.json")]+[str(W/n) for n in reviews],refs=[],nota="Nenhum original científico, gate ou serviço substituído.")
save("ROUTE.json",route)
mem="[REAL — engenharia medida, 21/11/2026] RTX5090/v413: relógio beta conferido; resumo de fronteira ausente no primeiro leitor foi implementado com contagem inteira, agrupamento de componentes e preparo C++. Em lote64: "+ "; ".join(f"n{r['variables']}: redução {r['paired_median_reduction_percent']:.2f}% (IC95 {r['reduction_ci95_percent'][0]:.2f}–{r['reduction_ci95_percent'][1]:.2f}%)" for r in table)+".\n"
mem+="Contagens conferidas sem divergência; 4 fórmulas distintas por dimensão, repetidas16 vezes, 20 pares por configuração. Três rodadas preservadas, inclusive perdas da primeira compressão com preparo Python e configurações finais que não passaram. Não implica ganho universal. Protótipo isolado, kernel/gate/originais intactos e serviçosHTTP200 ao fim. Referência, fontes, custódia e revisões: "+str(W/"DELIVERY.json")+"."
with (W/"MEMORY_DEPOSIT.txt").open("x",encoding="utf8") as f:f.write(mem)
print(json.dumps(dict(status=report["status"],table=table,telemetry=report["telemetry"]),ensure_ascii=False))

