"""Consolidate verified local evidence; does not approve or change the runtime."""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

W = Path(__file__).resolve().parent


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(rel):
    return json.loads((W / rel).read_bytes())


def new(rel, obj):
    p = W / rel
    raw = (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf8')
    with p.open('xb') as f:
        f.write(raw)
    assert p.read_bytes() == raw


plan = read('release/PLAN.json')
installed = read('INSTALLED_VERIFICATION_R1.json')
live = read('LIVE_PROBE_R1.json')
assert installed['status'] == live['status'] == 'PASS'
assert all(sha(Path(r['destination'])) == r['after'] for r in plan['files'])
assert read('release/BANCADA_DEPLOYMENT.json')['outcome'] == 'verified'
assert read('release/APP_RESTART.json')['status'] == 'PASS'
assert read('release/STAGING_ACL_RESOLVED.json')['sources_match'] is True
result = read('host_test/RESULT.json')
configs = result['configs']
metrics = {k: v for k, v in configs.items() if v['n'] == 31 and v['batch'] == 1024}
counts = Counter((v['contrast'], v['status']) for v in configs.values())
completed = [r for r in live['routes'] if r.get('read_status') == 'COMPLETED']
assert len(completed) == 6
assert sum(len(r['expected_K']) for r in completed) == 2369
assert len([s for s in live['http'] if s.startswith('POST ')]) == 7
assert all(r['reload']['extra_posts'] == 0 for r in live['routes'])
evidence = [
    'ORIGINAL.txt', 'SESSION_REFERENCE.json', 'BASELINE.json',
    'RESULT.json', 'FROZEN.json', 'TIMINGS.jsonl', 'HOST_PROFILE.json',
    'host_test/RESULT.json', 'host_test/FROZEN.json', 'host_test/TIMINGS.jsonl',
    'review/RESULT_REVIEW_R1.json', 'review/STATISTICAL_REPLAY_R2.json',
    'review/GPU2_RESULT_INDEPENDENT_R1.json', 'review/GPU2_FINAL_PLAN_REVIEW_R1.json',
    'review/GPU2_POSTINSTALL_PROBES_FINAL_REVIEW.json',
    'production/gpu2/POLICY_GENERATION.json', 'release/PLAN.json',
    'release/BANCADA_PLAN.json', 'release/APP_PLAN.json',
    'release/BANCADA_DEPLOYMENT.json', 'release/APP_INSTALLED.json',
    'release/APP_RESTART.json', 'release/PREFLIGHT_STOP_SOURCE_CHANGED.json',
    'release/ELEVATED_SOURCE_DIAGNOSTIC_R2.json', 'release/STAGING_ACL_BEFORE.json',
    'release/STAGING_ACL_RESOLVED.json', 'INSTALLED_VERIFICATION_R1.json', 'LIVE_PROBE_R1.json',
]
delivery = dict(
    status='INSTALLED_VERIFIED_EXACT_LOCAL_INTEGRATION_PASSED',
    created_utc=datetime.now(timezone.utc).isoformat(),
    unit='F9.BANCADA_GPU_EXPAND_V413', deployment='B21-v413-GPU2',
    canonical_version='v413', installed_files=len(plan['files']),
    installed_checks=len(installed['checks']),
    experiments=dict(
        variables=[24,25,26,28,30,31], batch_sizes=[64,128,256,512,1024],
        gpu2_cells=len(configs), gpu2_pairs=1280,
        counts_by_contrast_and_status={f'{a}/{b}':n for (a,b),n in counts.items()},
        exact_reference=read('review/STATISTICAL_REPLAY_R2.json')['positions'],
        formula_ids_recounted=read('review/STATISTICAL_REPLAY_R2.json')['formula_ids_recounted'],
        metrics_n31_batch1024=metrics,
        timing_scope='Warm local reader call, including CPU preparation and CUDA; excludes HTTP, chat and model latency.',
        first_run='Preserved: aggregation had no qualified gain. The second run measures a distinct optimized host implementation.',
    ),
    implementation=dict(
        changes=['Request-local exact formula and clause reuse', 'Packed integer columns with zero-copy native views',
                 'n<=31 uint32 masks, uint64 counts', 'Calibrated automatic batching with bounded host/device memory'],
        selector='12 gain rules for batches512/1024, exactly22 distinct ordered-mask formulas per group within measured structural envelopes; 6 capacity64 envelopes for remaining admitted profiles and tails.',
        uniqueness='1024 distinct n31 formulas keep16 sub-batches64; no aggregation gain promoted for this stratum.',
        exact='K and j=4K checked against independent CPU DPLL per output position; no approximate result or floating point count.',
        persistence='Installed configuration is loaded by the existing Bancada startup task; registration and helper verified unchanged.',
    ),
    integration=dict(
        scope=live['scope'], exact_positions=2369, completed_batches=6, expected_admission_refusals=1,
        post_count=7, repeated_posts=0, common_role='FORBIDDEN',
        routes=[dict(label=r['label'],status=r['read_status'],groups=r.get('group_sizes'),extra_posts=r['reload']['extra_posts']) for r in live['routes']],
        jev='Installed operator-only tool wiring and adapter verified. No external JEV/LLM call and no real authenticated chat interaction in this test.',
    ),
    deployment_notes=dict(
        science='Original um.py, Lean, seal, gate and canonical scientific sections preserved; no scientific program executed.',
        services='Bancada and web child restarted in controlled idle windows; existing web supervisor and inference services preserved.',
        staging_stop='Initial attempt stopped before mutations: TemporaryDirectory ACL denied rotol access. Granted only ReadAndExecute to rotol on8 staged nodes. All reviewed bytes remained unchanged.',
        hardware='No BIOS, voltage, clock or global GPU-driver changes. Permanent setting is the workload selector in the Bancada.',
    ),
    availability=dict(web='Shared backend and JEV tool adapter active',ios='Uses shared backend; no client change/new build',
                      android='Uses shared backend; no client change/new build',testflight='Not reinspected for this backend-only change',
                      google_play='No publication in this task',physical_device='Not inspected',reboot='Startup registration verified; no machine reboot'),
    limits=['Measured SAT formula families only; not arbitrary CNF or a universal speedup.',
            'Above24 variables, n27/n29 are not enabled by these measurements; maximum representation31 and request1024.',
            'Out-of-envelope inputs visibly refuse rather than return approximate counts.',
            'These are computational measurements, not a new scientific proof or gate change.'],
    evidence={rel:dict(path=str(W/rel),sha256=sha(W/rel)) for rel in evidence},
)
new('DELIVERY.json',delivery)
route=dict(tipo='RESULTADO',rota_id='infra.gpu.rtx5090.expansao_v413',dominio='INFRA_IALD',
           titulo='GPU2 exata: n31 e lote1024 integrados',estatuto='REAL',status='EXAMINADA',olhou_dados=True,
           resultado='GPU2:64 células,1280pares;31ganhos de implementação,12de agregação;2369contagens na integração real coincidiram. Dez arquivos implantados,89verificaçõesPASS.',
           metodo='Plano congelado, DPLL independente,20pares por célula, ganho e CI95>=10%,19/20positivos,p95<=1.05baseline.',
           veredito=delivery['status'],
           defeito='Ganho depende da estrutura e repetição; 1024fórmulas distintas não qualificaram agregação. Sem promessa para CNF arbitrária ou hardware global.',
           nao_refazer='Recibos congelados e negativos preservados; não repetir IDs terminados nem buscar significância repetindo a mesma coleta.',
           proximo_passo='Uso operacional do seletor instalado; outras estruturas/dimensões exigem nova calibração.',
           onde=str(W),artefatos=[str(W/'DELIVERY.json'),str(W/'LIVE_PROBE_R1.json'),str(W/'host_test/RESULT.json')],
           refs=['infra.gpu.rtx5090.seletor_bancada_v413'])
new('ROTA_FINAL.json',route)
print('DELIVERY',sha(W/'DELIVERY.json'))
