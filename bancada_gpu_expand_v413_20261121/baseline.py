from pathlib import Path
import hashlib,json,datetime
W=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def pin(p): return dict(path=str(p),sha256=sha(p),bytes=p.stat().st_size)
def write(name,data):
 with (W/name).open('x',encoding='utf-8') as f: json.dump(data,f,ensure_ascii=False,indent=2)
if __name__=='__main__':
 bench=Path(r'C:\IALD\Bancada_Um');app=Path(r'C:\IALD\projetos_pyhton\IALD')
 manifest=json.loads((bench/'canonical_contracts.json').read_bytes())
 entries=[dict(kind='canonical',**pin(Path(x['path']))) for x in manifest['canonical'].values() if isinstance(x,dict) and 'path' in x]
 for x in manifest['code']:
  p=Path(x['path']);p=p if p.is_absolute() else bench/p
  entries.append(dict(kind='bench_code',**pin(p)))
 entries.extend(dict(kind='app',**pin(app/n)) for n in ['iald_bench_catalog.py','iald_operator_bench.py','iald_r2_pins.json','iald_nucleo_fixo.json','iald_web_server.py'])
 write('BASELINE.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=pin(bench/'canonical_contracts.json'),files=entries))
 print('baseline',len(entries),'entries')
