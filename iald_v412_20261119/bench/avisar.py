"""Registra a decisão recebida, como mensageiro, sem alterar o status da F0.6."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
bench = Path(__file__).resolve().parent
board = Path('C:/IALD/PROGRAMA_IALD')
approval = bench.parent/'BENCH_AND_QUEUE_OPERATOR_APPROVAL.json'
raw = approval.read_bytes()
pin = hashlib.sha256(raw).hexdigest()
decision = json.loads(raw)['bench']
actor = 'codex-mensageiro-bancada-v412'
kind = 'AVISO_AUTORIZACAO_RECEBIDA'
payload = {'versao':'v412','destinatario':'gerência claude-c1','recibo':str(approval),'sha256':pin,'decisao_1':decision,'em_complemento_ao_evento':1686,'pedido':'À c1 existente: emitir o evento próprio F0.6/SINCRONIZACAO_BANCADA, coordenar a bateria pós-selo, B20→B21 e verificação após reinício, com revisão distinta e os três recibos. Retorno em '+str(bench)}
def matches():
    rows = [json.loads(line) for line in (board/'eventos.jsonl').read_bytes().splitlines() if line.strip()]
    return [row for row in rows if row['tipo']==kind and row['quem']==actor and row['dados'].get('sha256')==pin]
if not matches():
    subprocess.run([sys.executable,'-B','-X','utf8',str(board/'iald.py'),'anotar','--quem',actor,'--tipo',kind,'--unidade','F0.6','--dados',json.dumps(payload,ensure_ascii=False)],check=True)
row, = matches()
dest = bench/'AVISO_AUTORIZACAO_QUADRO.json'
data = json.dumps(row,ensure_ascii=False,indent=2).encode()
if not dest.exists():
    with dest.open('xb') as f:
        f.write(data)
assert dest.read_bytes()==data
print(row['seq'],row['hash'],pin)
