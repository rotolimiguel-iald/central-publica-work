"""Isolated simulation of the next pre-seal. No official receipt."""
from rehearse import *
if __name__=='__main__':
    tool=HERE/'sincronizar_bancada.py'
    chain=HERE/'CADEIA_V415_V417.json'
    version=pin(tool)
    receipt=run(tool,PREV/'B22','pre_selo','pre418_r38',
                ['--cadeia-de-selos',str(chain),'--cadeia-de-selos-sha256',pin(chain)['sha256']])
    if version!=pin(tool): raise RuntimeError('Verifier changed while running')
    raw=read(receipt)
    assert raw['salto']['proxima_a_selar']=='v418' and raw['producao'] is False and raw['sandbox']
    assert not raw.get('recuperacao_tardia') and raw['bateria_resultado']['veredito']=='BATERIA_PASSA'
    save(HERE/('PRE418_R38_'+version['sha256'][:16]+'.json'),dict(copia=True,cadeia=pin(chain),recibo=pin(receipt),
                                      programa=version,bateria=pin(SUITE)))