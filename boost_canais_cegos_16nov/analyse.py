"""Freeze before challenge creation. This program has no dependency on labels or seed."""
import hashlib
import json
import numpy as np
from scipy.stats import norm
from model import BLOCKS, SHOTS, HERE, probabilities, covariance, difference_law

def calibrate(shots):
    axis = np.arange(-BLOCKS*shots, BLOCKS*shots+1)
    hypotheses = {}
    for h, name in enumerate(("D","R")):
        probs = probabilities(h)
        cov, center = covariance(probs, shots)
        assert np.linalg.eigvalsh(cov)[0] > 0
        a = np.tile([1.,-1.], BLOCKS)/BLOCKS
        mu = center[0]-center[1]
        sigma = float(np.sqrt(a@cov@a))
        mass = difference_law(probs, shots)
        mix = mass.mean(axis=0)
        raw = axis/(BLOCKS*shots)
        assert abs(mix@raw-mu) < 1e-12 and abs(mix@(raw-mu)**2 - sigma**2) < 1e-12
        # Studentized contrast in the predeclared direction. Ordering is monotone in raw counts.
        # Max over admissible shared run-level nuisances; equal-probability drift marginalized within blocks.
        tail = (np.cumsum(mass[:,::-1],axis=1)[:,::-1] if h==0 else np.cumsum(mass,axis=1))
        p = np.minimum(1., 2*tail.max(axis=0))
        reject = p <= norm.sf(5.)
        hypotheses[name] = dict(cov=cov, mean=mu, sigma=sigma, law=mix, conditions=mass, p=p, reject=reject,
                                worst_size=float((mass@reject).max()))
    d,r=hypotheses["D"],hypotheses["R"]
    identify_d = r["reject"] & ~d["reject"]
    identify_r = d["reject"] & ~r["reject"]
    assert d["worst_size"] <= norm.sf(5.)/2 + 1e-12 and r["worst_size"] <= norm.sf(5.)/2 + 1e-12
    return hypotheses, np.select([identify_d,identify_r,d['reject']&r['reject']],['D','R','BOTH'],default='OPEN')

def run():
    design = json.loads((HERE/"PRE_REGISTRO.json").read_text(encoding="utf8"))
    for filename, pin in design["pinos"].items():
        assert hashlib.sha256((HERE/filename).read_bytes()).hexdigest()==pin
    with np.load(HERE/"DESAFIO.npz",allow_pickle=False) as data:
        counts, ids = data["counts"],data["ids"]
    assert counts.shape==(len(ids),BLOCKS,2) and len(set(ids))==len(ids)
    raw = (counts[:,:,0].astype(int)-counts[:,:,1].astype(int)).sum(axis=1)
    curves = {}
    for n in design["shots_por_braco_cenarios"]:
        hs, verdict = calibrate(n)
        curves[str(n)] = {k:dict(media=v["mean"],sd_com_cov=v["sigma"],sd_so_diagonal=float(np.sqrt(np.trace(v["cov"]))/BLOCKS),
                                tamanho_maximo_condicional=v["worst_size"],poder_exato=float(v['law']@(verdict==k)),
                                poder_pior_estado_global=float((v['conditions']@(verdict==k)).min()))
                          for k,v in hs.items()}
        if n==SHOTS:
            i=raw+BLOCKS*n
            with (HERE/"DECISOES_CEGAS.npz").open("xb") as f:
                np.savez_compressed(f,ids=ids,verdict=verdict[i],count_difference=raw,
                          p_reject_D=hs["D"]["p"][i],p_reject_R=hs["R"]["p"][i],
                          student_D=(raw/(BLOCKS*n)-hs['D']['mean'])/hs['D']['sigma'],
                          student_R=(hs['R']['mean']-raw/(BLOCKS*n))/hs['R']['sigma'])
            with (HERE/"COVARIANCIA.npz").open("xb") as f:
                # Report both binary outcomes too. f(0)=1-f(1) makes this expanded matrix singular by design.
                expand=np.kron(np.eye(2*BLOCKS),np.array([[-1.],[1.]]))
                np.savez(f,D=hs["D"]["cov"],R=hs["R"]["cov"],
                         D_both_outcomes=expand@hs["D"]["cov"]@expand.T,
                         R_both_outcomes=expand@hs["R"]["cov"]@expand.T,axis=np.arange(-BLOCKS*n,BLOCKS*n+1),
                         pmf_D=hs["D"]["law"],pmf_R=hs["R"]["law"],p_D=hs["D"]["p"],p_R=hs["R"]["p"])
    with (HERE/"PODER_EXATO.json").open("x",encoding="utf8") as f:json.dump(curves,f,indent=2)
    files=["PRE_REGISTRO.json","DESAFIO.npz","COMPROMISSO.json","DECISOES_CEGAS.npz","COVARIANCIA.npz","PODER_EXATO.json"]
    with (HERE/"TRAVA_ANTES_ABERTURA.json").open("x",encoding="utf8") as f:
        json.dump({n:hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in files},f,indent=2)

if __name__=="__main__":
    run()
