"""Rebuild the review reader from pinned source. Never import the program."""
from pathlib import Path
import sys, difflib, ast
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collect import *
def derive():
    base=WORK/'bancada_vinculo_12out/R3_7/sincronizar_bancada.py'
    origin=next(old.glob("DERIVACAO_*.json"))
    ref=j(origin)
    for row in ref['fontes']:checked(row)
    checked(ref['candidata'])
    assert checked(j(D/'fixture/PLANO_C1.json')['reader'])==base
    assert ref['candidata']['sha256']==j(D/'fixture/PLANO_C1.json')['reader_candidate']['sha256']
    sys.path.insert(0,str(old/'t17'))
    import build_t17
    src=base.read_text('utf8')
    text=build_t17.transform(src)
    def replace(old,new):
        nonlocal text
        assert text.count(old)==1,old
        text=text.replace(old,new)
    replace('REVISAO = "R3.7 (26/11/2026)"','REVISAO = "R3.8 candidata v419 - leitura isolada"')
    replace('    return novo, md, rotulo, n','    for key, value in man.items():\n        if key not in novo:\n            novo[key] = value\n    return novo, md, rotulo, n')
    assert text.count('def main(argv=None):')==1
    text=text[:text.index('def main(argv=None):')]
    # Original CLI and all write, run and service endpoints are unavailable in this profile.
    remove={'rodar_bateria','servico_responde','reverter_aplicacao','aplicar_na_bancada','gravar_novo','montar_staging','copiar_testes','preparar_isolamento','carregar_canonical'}
    nodes=[node for node in ast.parse(text).body if isinstance(node,ast.FunctionDef) and node.name in remove]
    assert {n.name for n in nodes}==remove
    lines=text.splitlines(True)
    for n in reversed(nodes):
        lines[n.lineno-1:n.end_lineno]=['def '+n.name+'(*args, **kwargs):\n    raise Recusa("READ_ONLY_PROFILE")\n']
    part=D/'reader419.inc'
    text=''.join(lines)+part.read_text('utf8').replace('@LOCK@',sha(D/'LOCK.json'))
    output=D/'sincronizar_bancada.py'
    diff=D/'R37_R38_v419.diff'
    compile(text,str(output),'exec')
    put(output,text.encode())
    put(diff,''.join(difflib.unified_diff(src.splitlines(True),text.splitlines(True),'R3_7/sincronizar_bancada.py','R3_8_419/sincronizar_bancada.py')).encode())
    save(D/'DERIVACAO.json',dict(status='REVIEW_ONLY',source=pin(base),old_derivation=pin(origin),sources=[pin(p) for p in (D/'collect.py',Path(__file__),part,D/'LOCK.json',old/'t17/build_t17.py')],prior_pins=ref['fontes'],candidate=pin(output),diff=pin(diff),production=False))
    print(pin(output))
if __name__=='__main__':derive()
