"""Read both pre-418 simulated receipts at the post-seal boundary. No clock or receipt impersonation."""
from rehearse import *
import sincronizar_bancada as verifier
import argparse

def check(after_late):
    prog=pin(Path(verifier.__file__))
    tag=prog["sha256"][:16]
    name='APOS_TARDIA_PRE418_' if after_late else 'PRE418_R38_'
    src=HERE/(name+tag+'.json')
    doc=read(src)
    receipt=Path(doc['recibo']['path'])
    assert doc['recibo']==pin(receipt)
    raw=read(receipt)
    assert raw['script_sha256']==prog['sha256'] and raw['sandbox'] and not raw['producao']
    assert raw['versao_alvo']=='v417' and raw['fase']=='pre_selo'
    b=PREV/'B22'
    chain=None
    if after_late:
        ref=read(HERE/('TARDIA_'+tag+'.json'))['recibo']
        assert ref==pin(ref['path'])
        late=read(ref['path'])
        assert not late['recibo_pre_selo'] and late['recuperacao_tardia']['uso_producao'] is False
        b=Path(late['staging']['candidate'])
        assert b.resolve().is_relative_to(Path(ref['path']).resolve().parent)
    else:
        chain=verifier.carregar_cadeia_de_selos(doc['cadeia']['path'],doc['cadeia']['sha256'])
    mod,_=verifier.carregar_canonical(b)
    old=verifier.estado_anterior(b,mod)
    res=verifier.conferir_recibo_pre_selo(str(receipt),old,b,False,doc['recibo']['sha256'],
              str(SOURCES[-1]/'um_absoluto_selo.json'),str(SOURCES[-1]/'tgl_kernel_proof_manifest.json'),chain)
    assert res['versao']=='v417' and (not res.get('salto') if after_late else res['salto']['proxima_a_selar']=='v418')
    assert prog==pin(Path(verifier.__file__))
    save(HERE/('LEITURA_'+name+tag+'.json'),dict(ensaio=True,oficial=False,leitor=prog,referencia=pin(src),
             script=pin(__file__),anterior=old['version'],leitura=res))
    print(name,old['version'],res['veredito'])
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--after-late',action='store_true')
    check(ap.parse_args().after_late)
