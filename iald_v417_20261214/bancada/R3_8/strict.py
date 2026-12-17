"""Compare the independent stricter mutation requirement with the legacy predicate."""
from rehearse import *
from bundle import need

def compare():
    root=HERE/'legacy'
    source=WORK/'cadeia_de_selo/v415/bancada/ensaio_hermetico/ensaio_hermetico_bn_v415.py'
    paths=[source,root/'suites/ensaio_hermetico_bn_v415.py',root/'results/extra_guard/ensaio_hermetico_bn_v415.py.src']
    rows=[]
    for path in paths:
        row,=[line.strip() for line in path.read_text(encoding='utf-8').splitlines() if 'faz o caso %s deixar' in line]
        rows.append(row)
    need(rows[0]==rows[1] and rows[0]==rows[2].replace('passa is not None and not (passa is False','not (passa is False'),'mutation criteria')
    results={}
    for name,script in [('R37',BASE),('R38',HERE/'sincronizar_bancada.py')]:
        snapshots=[]
        for p in (root/'results').glob(name+'_*/*HERMETICO*.json'):
            if read(p.parent/'inputs.json')['target']!=pin(script)['sha256']:continue
            actual=read(p)
            if actual['falha']!=1: continue
            miss,=[t for t in actual['testes'] if not t['ok']]
            if 'mutacao R3.7 02 ' not in miss['teste']:continue
            control,=[t for t in actual['testes'] if t['teste'].startswith('segundo_removido ->')]
            need(control['ok'] and 'RESIDUO_NAO_E_O_REMOVIDO' in control['teste'],'wrong normal refusal')
            need(miss['obs']=="EXCECAO KeyError: '_outro_residuo.lean'" and actual['n']==145 and actual['passa']==144,'unexpected strict outcome')
            snapshots.append(dict(artifact=pin(p),target=pin(script),intact=control,modified=miss))
        need(len(snapshots)==1,name)
        results[name]=snapshots[0]
    return dict(candidatas=results,criterios=[dict(arquivo=pin(p),expressao=r) for p,r in zip(paths,rows)],
          observacao='As duas versões intactas rejeitam a entrada pela guarda correta. Em cópias adulteradas de propósito para remover a guarda 02, ambas lançam KeyError. A bateria histórica exige perder a recusa específica. A condição adicional de não lançar exceção no programa adulterado falhou em ambas, 144/145 no hermético. O resultado original permanece separado.',
          script=pin(__file__))
if __name__=='__main__':
    evidence=compare()
    save(HERE/'CONTROLE_ADICIONAL.json',evidence)
    print(evidence['observacao'])