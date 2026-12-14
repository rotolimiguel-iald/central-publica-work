"""Record independently observed release and reachability for app, bench and queue."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import build_opener, ProxyHandler
import json
import release_v417 as m


def probe(port, path):
    url = f'http://127.0.0.1:{port}{path}'
    opener = build_opener(ProxyHandler({}))
    with opener.open(url, timeout=8) as response:
        return response.status, response.read(120000)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('receipt', choices=['PROGRESSO_VERIFICADO', 'DISPONIBILIDADE'])
    args = parser.parse_args()
    w=m.W
    catalog=m.rd(m.A/'iald_nucleo_fixo.json')
    bench=Path(r'C:\IALD\Bancada_Um\canonical_contracts.json')
    installed=m.rd(bench)
    status, page=probe(8082,'/login')
    assert status==200 and b'<html' in page.lower()
    http, body=probe(18777,'/api/contratos')
    contract=json.loads(body)
    info={k:contract[k] for k in ('ok','code','science_ready','deployment_id','release','um_version') if k in contract}
    candidates=[w/n for n in ('PUBLICACAO_CONFERIDA.json','CUSTODIA_CONFERIDA.json','builder/INTEGRAL_DELIVERY.json','deployment.json','r2/RESTART.json','INSTALLED_VERIFICATION.json','LIVE_BACKEND_R2.json','DEPOSITO_T17_R2.json','bancada/ENTREGA_OFFLINE.json','bancada/T17_R2/RESULTADO_PROPOSTA.json')]
    q=w.parent/'scientific_memory_sync_20261214_v417'
    candidates.extend(q/n for n in ('STAGING_INDEPENDENT_ACCEPT.json','VERIFY_FINAL_PATHS.json','DELIVERY_R1.json'))
    runs=w.parent/'custodia_G1/runs'
    runs_for_release=sorted(runs.glob('v417_*'),key=lambda p:p.name)
    latest=runs_for_release[-1]
    final=latest/'RELATORIO.json'
    files=sorted(latest.glob('[0-9][0-9]_*.json'))
    if files: candidates.append(files[-1])
    if final.exists(): candidates.append(final)
    rec={'measured_utc':datetime.now(timezone.utc).isoformat(),
         'app':{'release':catalog['operational_core']['current_release'],'jev':catalog['jev_control']['release'],
                'catalog':m.ev(m.A/'iald_nucleo_fixo.json'),'http_login':status},
         'bancada':{'deployed_in_manifest':installed['deployment_id'],'http_contract':http,
                  'contract':info,'manifest':m.ev(bench)},
         'custody':{'vault_manifest_present':(w.parents[1]/'vault/originals_copy/um_unificado_v417/CUSTODY_MANIFEST.json').is_file(),
                    'run':latest.name,'final_report':final.is_file()},
         'evidence':[m.ev(p) for p in candidates if p.is_file()],
         'channels':'Alteração de backend compartilhado. Cliente pode consultar o servidor no web, iOS ou Android. Nenhum binário ou aparelho verificado nesta medição.'}
    m.save(w/(args.receipt+'.json'),rec)
    print(rec['app']['release'],rec['app']['jev'],installed['deployment_id'],info,flush=True)


if __name__=='__main__':
    main()
