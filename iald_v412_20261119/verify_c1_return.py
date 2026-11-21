"""Read the management decision and the live bench status without starting services."""
import datetime
import hashlib
import json
import urllib.error
import urllib.request
from pathlib import Path

import mission as m


def main():
    assert m.check('verify')['ready']
    board = Path(r'C:\IALD\PROGRAMA_IALD\eventos.jsonl')
    rows = [json.loads(line) for line in board.read_bytes().splitlines() if line.strip()]
    event = next(row for row in rows if row['seq'] == 1689)
    assert event['quem'] == 'claude-c1'
    assert event['tipo'] == 'AVISO_DECISAO_DO_OPERADOR_B21'
    assert event['dados']['em_resposta_ao_evento'] == 1687
    decision_path = Path(event['dados']['fala'])
    assert m.sha(decision_path).startswith(event['dados']['fala_sha16'])
    assert 'RESPOSTA DO OPERADOR: Salto na v413' in decision_path.read_text(encoding='utf-8')
    manifest_path = Path(r'C:\IALD\Bancada_Um\canonical_contracts.json')
    manifest = m.read(manifest_path)
    url = 'http://127.0.0.1:18777/api/contratos'
    live = {'url': url}
    try:
        with urllib.request.urlopen(url, timeout=8) as response:
            raw = response.read(2_000_001)
            if len(raw) > 2_000_000:
                raise ValueError('Unexpected response size')
            payload = json.loads(raw)
            live.update(http_status=response.status, response_sha256=hashlib.sha256(raw).hexdigest(), payload=payload)
    except urllib.error.URLError as error:
        live.update(error_class=type(error.reason).__name__, error=str(error.reason), available=False)
    report = {
        'checked_at': datetime.datetime.now().astimezone().isoformat(),
        'management_event': event,
        'operator_decision': m.evidence(decision_path),
        'bench_manifest': m.evidence(manifest_path),
        'deployment_id': manifest['deployment_id'],
        'canonical_version': manifest['canonical']['version'],
        'live': live,
        'app_queue_delivery': m.evidence(m.W/'APP_QUEUE_DELIVERY.json'),
        'decision_scope': 'Management recorded operator deferral of the bench transition to v413. App and queue v412 were already delivered.',
        'bench_v412_applied': False,
        'next_action': 'Revalidate and perform the authorized bench jump during the v413 cycle under F0.6. Current service is reported as observed.',
    }
    dest = m.W/'bench'/'C1_RETURN_VERIFIED.json'
    m.write_new(dest, report)
    print(json.dumps({'path': str(dest), 'version': report['canonical_version'], 'event': event['seq'], 'live': live}, ensure_ascii=False))


if __name__ == '__main__':
    main()
