"""Check pins, topologically combine the eight Lean modules and audit each theorem."""
from pathlib import Path
import hashlib, json, re
base=Path(__file__).resolve().parent
pins=json.loads((base/'sources.json').read_text(encoding='utf8'))['sources']
order=['OFechoComoProjecao','OFechoTruncado','OFechoCompleto','OFechoInteiro','OPrazoDoFecho','ODoisLadosEmPrazo','OFechoDaJanela','OTerceiroLadoNaoFecha']
imports=[]
sources=[]
queries=[]
for index,name in enumerate(order):
    fn=name+'.lean'
    data=(base/fn).read_bytes()
    assert hashlib.sha256(data).hexdigest()==pins[fn]['sha256']
    s=data.decode('utf8')
    assert 'namespace TGLExt.'+name in s
    for item in re.findall(r'^import (\S+)',s,re.M):
        leaf=item.split('.')[-1]
        if leaf in order:
            assert leaf in order[:index]
        elif item not in imports:
            imports.append(item)
    sources.append(re.sub(r'^import \S+\n','',s,flags=re.M))
    for t in re.findall(r'^theorem (\w+)',s,re.M):
        queries.append('#print axioms TGLExt.'+name+'.'+t)
result='\n'.join(['import '+q for q in imports]+sources+queries)+'\n'
assert not re.search(r'^\s*(?:axiom|sorry|admit|unsafe|run_cmd|#eval|#run|initialize|elab|macro|syntax)\b',re.sub(r'/-.*?-/','',result,flags=re.S),re.M)
out=base/'ReadDeadline.lean'
if out.exists():
    assert out.read_bytes()==result.encode()
else:
    temp=out.with_suffix('.lean.tmp')
    with temp.open('xb') as f:
        f.write(result.encode())
    assert temp.read_bytes()==result.encode()
    temp.rename(out)
print(len(queries))