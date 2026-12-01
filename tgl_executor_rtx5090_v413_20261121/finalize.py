"""Aggregate existing, verified GPU3 receipts without running providers or GPU work."""
from datetime import datetime, timezone
from pathlib import Path
import json

from activity import W, m


def main():
    plan_path = W / 'release/PLAN.json'
    plan = m.read(plan_path)
    plan_sha = m.sha(plan_path)
    assert plan_sha == '89b3dfc2c972a3b3a28fd095aedb87553a4b61a56d96643781670fa589d5f199'
    assert m.read(W / 'install/PROCESS_RESULT.json')['returncode'] == 0
    installed = m.read(W / 'INSTALLED_VERIFICATION_R5.json')
    smoke = m.read(W / 'LIVE_SMOKE_R5.json')
    hardware = m.read(W / 'HARDWARE_FINAL.json')
    assert hardware['power_limit_w'] == hardware['default_limit_w'] == hardware['enforced_limit_w'] == 575
    for receipt in (installed, smoke):
        assert receipt['status'] == 'PASS' and receipt['plan_sha256'] == plan_sha
        assert all(c['ok'] is True for c in receipt['checks'].values())
    for row in plan['files']:
        assert m.sha(row['destination']) == row['after'] == m.sha(row['source'])
    transactions = []
    for path in Path(r'C:\IALD\Bancada_Um\estado').glob('sat_instalacao_*_verified.json'):
        record = m.read(path)
        if record.get('plan_sha256') == plan_sha:
            transactions.append((path, record))
    assert len(transactions) == 1
    path, record = transactions[0]
    assert record['outcome'] == 'verified'
    assert record['new_contract']['deployment_id'] == plan['deployment_id'] == 'B21-v413-GPU3'
    m.write_new(W / 'install/TRANSACTION.json', dict(source=m.evidence(path), transaction=record))
    result = m.read(W / 'energy_control/RESULT.json')
    review = m.read(W / 'review/ENERGY_RESULT_REVIEW_R5.json')
    assert review['result_sha256'] == m.sha(W / 'energy_control/RESULT.json')
    assert review['status'] == 'PASS' and review['approve_generic_candidate'] is True
    assert sorted(review['qualified_cells']) == sorted(result['cells']) == plan['qualified_cells']
    summary = m.read(W / 'energy_control/CANDIDATE_SUMMARY.json')
    for name, sha in summary['fontes_sha256'].items():
        assert m.sha(W / 'energy_control' / name) == sha
    measurements = {}
    for name, cell in result['cells'].items():
        assert cell['eligible_for_runtime_review'] is True
        measurements[name] = dict(
            formulas_per_batch=1024, triples=cell['exact_completed_triples'],
            H8_reduction_pct=100*(1-cell['amortized_session_ms']['ratio_median']),
            H8_ratio_ci95=cell['amortized_session_ms']['ratio_ci95'],
            warm_reduction_pct=100*(1-cell['warm_ms']['ratio_median']),
            first_count_increase_pct=100*(cell['cold_ms']['ratio_median']-1),
            warm_board_energy_reduction_pct=100*(1-cell['shared_desktop_energy']['board_j_per_task']['ratio_median']),
            warm_board_energy_ratio_ci95=cell['shared_desktop_energy']['board_j_per_task']['ratio_ci95'],
            candidate_warm_board_j_per_batch=cell['shared_desktop_energy']['board_j_per_task']['medians_by_replica']['B'])
    names = ['release/PLAN.json', 'review/PLAN_REVIEW_R5.json',
             'review/ENERGY_RESULT_REVIEW_R4.json', 'review/ENERGY_RESULT_REVIEW_R5.json',
             'review/RELEASE_INTEGRATION_DELTA_R5_R2.json', 'review/MATH_DEPLOY_R2_REVIEW.json',
             'math/BINDING.json', 'math/LEITURA.md', 'candidate/CANDIDATE_R1.json',
             'energy/RESULT.json', 'energy_control/FROZEN.json', 'energy_control/TIMINGS.jsonl',
             'energy_control/RESULT.json', 'energy_control/CANDIDATE_SUMMARY.json',
             'install/INTENT.json', 'install/PROCESS_RESULT.json', 'install/TRANSACTION.json',
             'INSTALLED_VERIFICATION_R5.json', 'LIVE_SMOKE_R5.json', 'HARDWARE_FINAL.json', 'BASELINE.json']
    delivery = dict(
        status='INSTALLED_VERIFIED_EXACT_API_PASSED', unit='F9.TGL_EXECUTOR_RTX5090_V413',
        utc=datetime.now(timezone.utc).isoformat(), deployment=plan['deployment_id'], version='v413',
        installed_files=len(plan['files']), measurements=measurements,
        exact_live_positions=sum(smoke['checks'][k]['rows'] for k in ('original','reversed')),
        mathematical_scope='Finite CNF zero-cost projector counting; K=Tr(P0), j=4K. Explicit v413/CUDA correspondence; no new Lean compilation or scientific proof.',
        optimization='Bounded preparation cache in the trusted Bancada instance. Every count is recomputed by the native GPU executor; no result cache.',
        persistence='Existing Windows logon task preserved; executor loads with Bancada. Preparation cache is rebuilt after process restart.',
        power_limit_w=575, hardware_changes=False,
        availability=dict(bancada='B21-v413-GPU3 verified by HTTP and two exact live batches',
                          app='Existing bridge and catalog byte-preserved; no new authenticated chat test',
                          web_ios_android='Server-side Bancada change; no client change or new mobile build',
                          services_8082_8081_18081='Health verified; no restart requested by this deployment'),
        limits=[
            'Gain applies to the measured formula families and repeated use; no universal speed or energy guarantee.',
            'H8 includes one cold count and seven warm counts, excluding native initialization and HTTP.',
            'First preparation was 17-20% slower; warm reuse provided the gain.',
            'Energy is whole-board NVML energy in warm windows on a shared desktop, not whole-computer or process-exclusive energy.',
            'R4 remains not approved under its original concurrency criterion; R5 is a separate controlled experiment frozen before its data.',
            'No firmware, clocks, voltage, power limit, um.py, Lean sources or scientific gate changed.',
            'Existing bounded support of n<=31 and batch<=1024 preserved.',
            'Independent final mission acceptance and managerial memory promotion have their own receipts.'
        ],
        evidence={name:m.sha(W/name) for name in names})
    m.write_new(W / 'DELIVERY.json', delivery)
    print(json.dumps(dict(path=str(W/'DELIVERY.json'),sha256=m.sha(W/'DELIVERY.json'),status=delivery['status']),ensure_ascii=False))


if __name__ == '__main__':
    main()
