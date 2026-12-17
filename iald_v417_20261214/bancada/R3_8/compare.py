"""Delayed v417 option in sandbox only. Follow it with the next ordinary pre-seal test."""
from rehearse import *
if __name__=='__main__':
    tool=HERE/'sincronizar_bancada.py'
    chain=HERE/'CADEIA_V415_V417.json'
    kr=HERE/'t17/CANDIDATO_LOCAL.json'
    cr=HERE/'t17/CRITERIOS_v417.json'
    version=pin(tool)
    inputs=list(map(pin,[tool,chain,kr,cr,SUITE]))
    tag=version['sha256'][:16]
    summary=HERE/('TARDIA_'+tag+'.json')
    if summary.exists(): receipt=Path(read(summary)['recibo']['path'])
    else:
        receipt=run(tool,PREV/'B22','pos_selo','late417',['--ensaio-tardio-v417',
                    '--cadeia-de-selos',str(chain),'--cadeia-de-selos-sha256',pin(chain)['sha256'],
                    '--kernel-recibo',str(kr),'--kernel-recibo-sha256',pin(kr)['sha256'],
                    '--criterios',str(cr),'--criterios-sha256',pin(cr)['sha256']])
    raw=read(receipt)
    assert raw['producao'] is False and raw['sandbox'] and not raw['recibo_pre_selo']
    assert raw['recuperacao_tardia']['pre_selos_ausentes']==['v416','v417']
    assert raw['recuperacao_tardia']['autorizacao_operador'] is None
    assert raw['bateria_resultado']['veredito']=='BATERIA_PASSA'
    assert inputs==list(map(pin,[tool,chain,kr,cr,SUITE]))
    save(summary,dict(copia=True,fontes=inputs,recibo=pin(receipt)))
    staged=Path(raw['staging']['candidate'])
    assert staged.resolve().is_relative_to(receipt.parent.resolve())
    pre=run(tool,staged,'pre_selo','pre418_after_late',[])
    rec=read(pre)
    assert rec['sandbox'] and rec['veredito'].startswith("JA_SINCRONIZADA__ENSAIO") and not rec.get('salto')
    assert version==pin(tool)
    save(HERE/('APOS_TARDIA_PRE418_'+tag+'.json'),dict(copia=True,referencia=pin(summary),recibo=pin(pre)))