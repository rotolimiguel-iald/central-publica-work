"""Reanalyse experimental Table I. All acquisition quantities originate in the PDF."""
import hashlib
import json
import math
import re
import sys
from pathlib import Path
import fitz
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path("C:/IALD")
sys.path.insert(0, str(ROOT/"Bancada_Um"))
from bancada.canonical import require_current
from bancada.neutrino_contract import simulate, encode

def pin(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    source = HERE/"Peterer_1409.6031.pdf"
    with fitz.open(source) as pdf:
        text = pdf[2].get_text(sort=False)
    assert "TABLE I." in text
    freq = np.asarray([float(x) for x in re.findall(r"\d+\.\d+", text.split("Exp. f ( GHz)",1)[1].split("Sim. f",1)[0])])
    labels = ["10","21","32","43","20","31","30"]
    times, u_times = zip(*[(float(m),float(s)) for row in [text.split("Sequ. decay",1)[1].split("Non-sequ.",1)[0],
        text.split("Non-sequ.",1)[1].split("Dephasing T2",1)[0]] for m,s in re.findall(r"(\d+(?:\.\d+)?)\s*±\s*(\d+(?:\.\d+)?)",row)])
    envelopes = text.split("time ( µs) ±20%",1)[1].split("Qubit State",1)[0].split()
    assert len(freq)==len(envelopes)==4 and len(times)==len(labels)==7 and envelopes[-1].startswith("<")
    t2 = np.array([float(x.lstrip("<")) for x in envelopes])
    outgoing = np.zeros((5,len(labels)))
    for k,label in enumerate(labels):
        outgoing[int(label[0]),k]=1
    incidence=(outgoing[:-1]+outgoing[1:])/2
    # Rate units /microsecond for all further calculations unless otherwise indicated.
    floor = incidence @ (1./np.array(times))
    rate = 1./t2
    residual=rate-floor
    witness = require_current("real_multigap_Peterer")
    levels = np.r_[0.,np.cumsum(freq)]/freq[0]
    omega01_us = 2*math.pi*freq[0]*1000.
    uniform = np.ones((5,5))/5
    output = simulate(dict(channel="modular_root_dephasing", modular_eigenvalues=levels.tolist(), s=1.0, rho=encode(uniform)))
    rates_mod = np.diag(np.asarray(output["result"]["gamma"]),k=1)
    diagnostic = rates_mod*omega01_us
    formula = witness["beta_tgl"]*np.diff(np.sqrt(levels))**2*omega01_us/2
    assert np.allclose(diagnostic,formula) and np.all(residual>0)
    results=[]
    for i,(f,t,base,y,extra,add) in enumerate(zip(freq,t2,floor,rate,residual,diagnostic)):
        censored=envelopes[i].startswith("<")
        results.append(dict(gap=f"{i}-{i+1}",freq_GHz=f,T2_us=t,T2_relation="<" if censored else "=",
                 Gamma_total_per_us=y,total_relation=">" if censored else "=",known_relaxation_per_us=base,
                 excess_central_or_bound_per_us=extra,
                 excess_relation=">" if censored else "=",excess_scope="given tabulated losses only; charge noise included",
                 lab_phase_period_ns=1./f,
                 conditional_root_per_us=add,conditional_root_lifetime_ns=1000./add,
                 conditional_ratio_to_total=None if censored else add/y,
                 max_relative_clock_coupling_central=None if censored else y/add))
    # Demonstrate non-identifiability of the zero even with all frequencies available.
    for offset in (1.,10.,1000.):
        assert np.allclose(np.diff(levels),np.diff(levels+offset))
        assert np.all(np.diff(np.sqrt(levels+offset))**2 < np.diff(np.sqrt(levels))**2)
    # In rate coordinates z=(Ramsey rates, seven population transition rates), r=A z.
    # Last Ramsey datum is censored; a joint likelihood handles it, not a Gaussian fourth row.
    lin=np.column_stack([np.eye(4),-incidence])
    data=dict(source={"paper":"Peterer et al., PRL 114, 010501 (2015), experimental Table I",
                      "url":"https://arxiv.org/pdf/1409.6031","sha256":pin(source),"page_one_based":3},
        deployment=witness["deployment_id"], beta=witness["beta_tgl"], contract_sha=witness["canonical_manifest_sha256"],
        source_of_beta=witness["um_py_sha256"], times_relaxation_us=dict(zip(labels,times)),
        errors_tabulated_relaxation_us=dict(zip(labels,u_times)),errors_T2="approximately ±20% as tabulated; not assigned a probability law",
        rows=results,control="Population-decay experiment separate from Ramsey fringe experiment (Figs. 2 and 3). Assumes secular loss rates and negligible upward processes.",
        conditional_model="Additional hypothesis K=(H_lab-Eground I)/(h*f01) and ds/dt=2pi*f01; zero and clock shared. Frequencies from spectroscopy; external transfer of the modular clock to this apparatus unverified.",
        covariance={"labels":["r01","r12","r23","r34_censored"]+["G"+s for s in labels],
                    "residual_linear_map_in_rate_coordinates":lin.tolist(),
                    "joint_measured_covariance":None,"propagation":"C_res=A C_z A^T. No released synchronized residual or covariance for Ramsey/relaxation fits in Table I. Additional phase-noise calibration not available from those fits."},
        formal_scope="Rates returned by the local canonical bench. Physical time conversion only in the explicitly conditional branch.",
        physical_sigma=None)
    (HERE/"TRANSICOES_PETERER.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    for x in results:
        print(x['gap'], *(round(x[k],6) for k in ('freq_GHz','Gamma_total_per_us','known_relaxation_per_us','excess_central_or_bound_per_us','conditional_root_lifetime_ns')),x["conditional_ratio_to_total"])
    print(witness["deployment_id"],witness["beta_tgl"])

if __name__=="__main__":
    main()
