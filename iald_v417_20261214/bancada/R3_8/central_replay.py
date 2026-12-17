"""Replay only the local G1 receipt predicates, with synthetic data outside its real registry."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from rehearse import WORK, HERE, pin, read, save
sys.path.insert(0, str(WORK.parent / 'tools'))
from custodia_g1 import fatos, espelho_pares, quadro, caminhos

def context(c, version):
    return SimpleNamespace(c=c, versao=version, corrente=True, n=int(version[1:]), handoff=None)

def observed():
    c = caminhos.Caminhos()
    result = {}
    for v in ['v413', 'v415', 'v416', 'v417']:
        role, errors = fatos.recibos_bn_resolvidos(c, v)
        amendment = fatos._sha16s_do_adendo(c, v)
        row = dict(roles=sorted(role), errors=errors, dispensed=espelho_pares._bn_dispensado(c, v),
                   c20=quadro._pernas_do_selo(context(c, v)), addendum=len(amendment))
        if role:
            receipt = read(role['aplicacao']['caminho'])
            row.update(previous=receipt['manifesto_anterior']['version'], decision=receipt['veredito'],
                       all_in_addendum=all(rec['sha16'] in amendment for rec in role.values()),
                       pre_seal=bool(receipt.get('recibo_pre_selo')))
        result[v] = row
    return result

def simulate():
    result = {}
    with TemporaryDirectory(dir=HERE,prefix='test_g1_') as td:
        root = Path(td)
        c = caminhos.Caminhos({'CEN':str(root), 'BU':str(root/'fake_bench')})
        v = 'v417'
        ctx = context(c,v)
        decisions = c.G1 / 'decisoes'
        decisions.mkdir(parents=True)
        note = root/'FIXTURE.txt'
        note.write_bytes(b'test fixture only')
        save(decisions/'BN_DISPENSADO_v417.json',dict(versao=v,ordem=note.name,ordem_sha256=pin(note)['sha256']))
        def measure(label, serving=v):
            with patch.object(quadro,'bancada_ao_vivo',return_value=(serving,'TEST_ONLY','stub')):
                b1 = quadro._ja_b1(ctx)
                roles, errors = fatos.recibos_bn_resolvidos(c,v)
                pins = fatos._sha16s_do_adendo(c,v)
                b20 = quadro._pernas_do_selo(ctx)['Bancada Um (recibo de sincronização)']
                result[label]=dict(b1=b1.estado, c20_bench=b20[0], roles=len(roles),
                    pinned=bool(pins) and all(rec['sha16'] in pins for rec in roles.values()))
        measure('dispensa')
        sub = c.CS / v / 'bancada_B3_servico'
        sub.mkdir(parents=True)
        sync = c.BU/'estado/sincronizacao'
        sync.mkdir(parents=True)
        receipt = 'RECIBO_SINCRONIZACAO_v417_FIXTURE.json'
        metadata = dict(fixture=True,producao=True,sandbox=False,modo='aplicar',versao_alvo=v,veredito='TESTE__APLICADA')
        save(sync / receipt, metadata)
        measure('somente_sincronizacao')
        save(sub / receipt, metadata)
        save(sub/'RECIBO_PARADA_v417_FIXTURE.json',dict(fixture='stop'))
        save(sub/'RECIBO_RELIGAMENTO_v417_FIXTURE.json',dict(fixture='start'))
        measure('tres_sem_adendo')
        fields = ['| teste | `' + f.name + '` | `' + pin(f)['sha256'] + '` |' for f in sorted(sub.iterdir())]
        doc = root/'FIXTURE.md'
        doc.write_bytes(('\n'.join(fields)+'\n').encode())
        save(decisions/'ADENDO_HANDOFF_v417_01.json',dict(versao=v,adendo=doc.name,adendo_sha256=pin(doc)['sha256']))
        measure('tres_com_adendo')
        measure('versao_servida_antiga','v415')
        save(sub/'RECIBO_PARADA_v417_DUPLICADO.json',dict(fixture='other_stop'))
        measure('duplicado')
    return result

if __name__=='__main__':
    data = dict(observed=observed(),fixtures=simulate(),scope='Predicados G1 em cópia com entradas e serviço simulados. Histórico conferido à parte.',
                sources=[pin(Path(m.__file__)) for m in (quadro, fatos, espelho_pares)])
    print(data['fixtures'])
    save(HERE/'CENTRAL_G1.json',data)
