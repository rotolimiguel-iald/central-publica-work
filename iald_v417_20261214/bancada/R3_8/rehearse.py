from pathlib import Path
import hashlib, json, subprocess, sys, tempfile, datetime
HERE = Path(__file__).resolve().parent
BENCH = HERE.parent
WORK = BENCH.parents[1]
PREV = WORK / 'iald_v416_20261201/bancada/R2/insumos'
BASE = WORK / 'bancada_vinculo_12out/R3_7/sincronizar_bancada.py'
INPUTS = BENCH / 'insumos'
SUITE = INPUTS / 'BATERIA_VINCULO_v417.json'
DECISIONS = WORK / 'custodia_G1/decisoes'
HISTORY = PREV.parents[1] / 'DIAGNOSTICO_TARDIO_T12_T14_BASE_V415/EVIDENCIA.json'
SOURCES = [PREV / 'v415', PREV / 'v416', INPUTS / 'v417']

def read(p):
    return json.loads(Path(p).read_bytes())

def pin(p):
    p = Path(p)
    raw = p.read_bytes()
    return dict(path=str(p), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def save(p, data):
    raw = json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8')
    if p.exists():
        if p.read_bytes() != raw:
            raise ValueError('Existing receipt differs: ' + str(p))
        return
    tmp = p.with_suffix(p.suffix + '.tmp')
    with tmp.open('xb') as file:
        file.write(raw)
    if tmp.read_bytes() != raw:
        raise IOError(tmp)
    tmp.rename(p)

def links():
    records = read(BENCH / 'CADEIA.json')
    links = []
    for i, folder in enumerate(SOURCES):
        entry = dict(versao=folder.name, um_py=pin(folder/'um.py'), selo=pin(folder/'um_absoluto_selo.json'),
                     kernel_manifesto=pin(folder/'tgl_kernel_proof_manifest.json'))
        if i < 2:
            rec = records[i]
            doc = pin(rec['install']['path'])
            if rec['install'] != doc:
                raise RuntimeError('Install pin mismatch')
            r = read(doc['path'])
            if r['base'] != folder.name or r['versao'] != SOURCES[i+1].name or r['pino_recibo_pre_selo']['ok'] is not False:
                raise RuntimeError('Invalid prior link')
            backups = r['backups']
            original = pin(backups['um.py']['backup'])
            seal = pin(backups['um_absoluto_selo.json']['backup'])
            for item, key in [(original, 'um_py'), (seal, 'selo')]:
                if item['sha256'] != entry[key]['sha256']:
                    raise RuntimeError('Backup differs ' + key)
            entry['substituido_na_instalacao_por'] = dict(versao=r['versao'], registro=doc, backup_um_py=original, backup_selo=seal)
        links.append(entry)
    return dict(contrato='CADEIA_DE_SELOS_R3_4', elos=links)

def run(tool, bench, phase, label, extra):
    target = Path(tempfile.mkdtemp(prefix='vb417_', dir='C:/t')) / label
    command = [sys.executable,'-I','-B','-X','utf8', str(tool), '--sandbox','--modo','ensaio',
               '--bancada',str(bench),'--nos',str(SOURCES[-1]),'--versao','v417',
               '--saida',str(target),'--fase',phase,'--bateria',str(SUITE),'--bateria-sha256',pin(SUITE)['sha256'], *extra]
    result = subprocess.run(command, capture_output=True, cwd=HERE)
    output = result.stdout.decode('utf8', 'replace').strip()
    print(result.returncode,output[-600:],result.stderr.decode('utf8','replace')[-400:],flush=True)
    if not output:
        raise RuntimeError('No receipt')
    status = json.loads(output.splitlines()[-1])
    if status.get('recibo'):
        receipt = Path(status['recibo'])
        if pin(receipt)['sha256'] != status['recibo_sha256'] or not receipt.is_relative_to(target):
            raise RuntimeError('Invalid receipt')
        tests = read(receipt).get('bateria_resultado') or {}
        print([(x['id'], x['resultado']) for x in tests.get('testes',[])],flush=True)
    save(target.parent / 'RUN.json',dict(command=command, tool=pin(tool), status=status,rc=result.returncode))
    if result.returncode:
        raise RuntimeError('Rehearsal failed: ' + str(target.parent))
    return receipt

if __name__=='__main__':
    if pin(BASE)['sha256'] != read(PREV/'PINOS_PREPARACAO_v416.json')['tools']['esboco_R3_7']['sha256']:
        raise ValueError('R3.7 changed')
    chain=HERE/'CADEIA_V415_V417.json'
    save(chain,links())
    receipt=run(BASE,PREV/'B22','pre_selo','pre418',
                ['--cadeia-de-selos',str(chain),'--cadeia-de-selos-sha256',pin(chain)['sha256']])
    save(HERE/'PRE418_SIMULACAO.json', dict(copia=True, cadeia=pin(chain),recibo=pin(receipt),
                                           programa=pin(BASE),bateria=pin(SUITE)))
