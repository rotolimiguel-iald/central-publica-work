"""Check scope, pins, covariance and slope derivatives without reading Ramsey contrasts."""
import hashlib
import json
from pathlib import Path

import numpy as np
from hyperfine import transition


HERE=Path(__file__).resolve().parent
result=json.loads((HERE/"LOW_CONTROL.json").read_bytes())
slope_errors=[]
pairs=result["pair_order"]
for item in pairs:
    a,b=item["labels"]
    for label in [a,b]:
        delta=0.0001
        field=result["B_PM_G"]
        ep,_=transition(label,field+delta)
        em,_=transition(label,field-delta)
        value=transition(label,field)[1]
        slope_errors.append(abs((ep-em)/(2*delta)-value))
assert max(slope_errors)<2e-7
assert sum(x["n"] for x in pairs)==320
assert len(pairs)==9 and result["git_blobs_verified"]==384
for day,rr in result["controls"].items():
    x=np.array(rr["leg_deltaHz"])
    np.testing.assert_allclose(rr["C_Hz2"],np.cov(x.T))
    C=np.array(rr["conditional_pair_cov_low_rank_Hz2"])
    assert np.max(abs(C-C.T))<1e-9
    assert np.linalg.matrix_rank(C)==1
assert result["experimental_total_C"] is None
assert result["physical_TGL_clock_s"] is None
assert result["observed_Z_TGL"] is None
files=["CONTROLES.md","analyze_low_controls.py","hyperfine.py","LOW_CONTROL.json","verify_control.py"]
pins={x:hashlib.sha256((HERE/x).read_bytes()).hexdigest() for x in files}
assert pins["analyze_low_controls.py"]==result["script_SHA256"]
assert pins["hyperfine.py"]==result["hyperfine_script_SHA256"]
receipt=dict(status="PASS_NUMERICAL_SELF_CHECK",sha256=pins,checked_semantic_scope="TGL total covariance and observed Z remain unset",
    maximum_Hellmann_Feynman_vs_centered_difference_MHz_G=max(slope_errors),
    verified_git_blobs=result["git_blobs_verified"],number_target_metadata=len(pairs),number_target_summaries=320,
    archive_sha256=result["zip_SHA256"],git_tree=result["git_tree"])
temp=HERE/"RECIBO.tmp";temp.write_text(json.dumps(receipt,indent=2)+"\n",encoding="utf-8");temp.replace(HERE/"RECIBO.json")
print(json.dumps(receipt,indent=2))

