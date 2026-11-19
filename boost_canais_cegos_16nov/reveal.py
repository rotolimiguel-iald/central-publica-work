"""Open the synthetic key after verifying the committed decisions; no model refit."""
import json
import hashlib
import numpy as np
from scipy.stats import norm
from scipy.stats import binomtest
from model import BLOCKS, SHOTS, REPEATS, HERE

def verify(name):
    for path,pin in json.loads((HERE/name).read_text(encoding="utf8")).items():
        assert hashlib.sha256((HERE/path).read_bytes()).hexdigest()==pin
def run():
    verify("TRAVA_ANTES_ABERTURA.json");verify("COMPROMISSO.json")
    truth = np.array(json.loads((HERE/"CHAVE_INJECAO.json").read_text(encoding="utf8"))["labels"])
    result = {}
    with np.load(HERE/"DESAFIO.npz",allow_pickle=False) as data:
        counts = data["counts"][data["ids"].argsort()].reshape(len(truth),2*BLOCKS)/SHOTS
    with np.load(HERE/"DECISOES_CEGAS.npz",allow_pickle=False) as ans,np.load(HERE/"COVARIANCIA.npz") as cal:
        order=ans["ids"].argsort()
        for family,target in [("D","D"),("R","R"),("QM","D")]:
            select=truth==family
            assert select.sum()==REPEATS
            decisions=ans['verdict'][order][select]
            score_p=ans['p_reject_D' if family=='R' else 'p_reject_R'][order][select]
            z=norm.isf(np.clip(score_p,1.e-300,1.-1.e-15))
            n_ok=int(np.sum(decisions==target))
            ci=binomtest(n_ok,REPEATS).proportion_ci(method="exact")
            sample=np.cov(counts[select],rowvar=False)
            cov=cal[target]
            a=np.tile([1.,-1.],BLOCKS)/BLOCKS
            result[family]=dict(n=REPEATS,classified_correct=n_ok,
                   decisions={k:int(np.sum(decisions==k)) for k in ["D","R","OPEN","BOTH"]},
                   fraction=n_ok/REPEATS,intervalo95=[ci.low,ci.high],
                   z_equivalente_mediano=float(np.median(z)),z_q10_q90=np.quantile(z,[.1,.9]).tolist(),
                   contraste_medio=float((counts[select]@a).mean()),sd_medido=float(np.sqrt(a@sample@a)),
                   sd_modelo=float(np.sqrt(a@cov@a)),erro_relativo_frobenius=float(np.linalg.norm(sample-cov)/np.linalg.norm(cov)))
    with (HERE/"RESULTADO.json").open("x",encoding="utf8") as f:
        json.dump(dict(injecoes=result,diferenca_tgl_vs_qm_mesmo_canal=0,
                       z_observado_na_natureza=None,matriz_completa_experimental=None),f,indent=2,ensure_ascii=False)

if __name__=="__main__":
    run()
