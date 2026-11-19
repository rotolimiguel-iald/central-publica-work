"""Remontagem final após o recibo das falas corrigidas."""
from concurrent.futures import ThreadPoolExecutor
import time,encode
def mux(arg):encode.encode(*arg,'mux')
if __name__=='__main__':
    receipt=encode.W/'som/FORMULA_R2.json'
    for i in range(400):
        if receipt.exists(): break
        time.sleep(3)
    if not receipt.is_file():raise TimeoutError(receipt)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(mux,[(f,l) for f in (1,2) for l in ('pt-BR','en')]))
    (encode.W/'MUX_FORMULA_R2.ok').write_text('Áudio final incorporado nos 12 filmes.\n',encoding='utf-8')

