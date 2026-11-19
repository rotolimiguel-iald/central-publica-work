"""Transferred phase-noise control and the conditional square-root signature in a Fock ladder."""
import hashlib
import json
import math
from pathlib import Path

HERE=Path(__file__).resolve().parent
control_path=HERE/"fontes_oscilador/wang_controle01.json"
control=json.loads(control_path.read_text(encoding="utf-8"))
beta_data=json.loads((HERE/"TRANSICOES_PETERER.json").read_text(encoding="utf-8"))
beta=beta_data["beta"]
targets=control["targets"]
# The signed rate residuals use r01 as a conventional phase-noise calibrator.
# If the control includes the candidate, the same term must be subtracted in predictions.
result={}
for name in ["13","23"]:
    row=targets[name]
    m,n=row["m"],row["n"]
    root_coefficient=(math.sqrt(n)-math.sqrt(m))**2-(n-m)**2
    residual=row["observed_minus_predicted_rate_per_us"]
    result[name]=dict(coefficient=root_coefficient, measured_residual_per_us=residual,
          implied_coefficient_per_us=residual/root_coefficient)
ratio=result["13"]["coefficient"]/result["23"]["coefficient"]
shape=result["13"]["measured_residual_per_us"]-ratio*result["23"]["measured_residual_per_us"]
a=beta*math.pi*6971  # Only if s-dot/µs equals the angular frequency 2π × 6971 MHz in the article.
for row in result.values():
    row["conditional_residual_per_us"]=a*row["coefficient"]
data=dict(source="H. Wang et al., Phys Rev Lett 103, 200404 (2009), resonator 6.971 GHz",
          control_sha256=hashlib.sha256(control_path.read_bytes()).hexdigest(),beta=beta,
          observable=["r13 - 4*r01","r23 - 2*kappa - r01"],
          units="inverse microseconds",ideal_Fock_assumption="K=N with k0=0",
          usual_expectations=[0,0],candidate="a times the coefficients, a=(beta/2) ds/dt",
          targets=result,scale_free_coefficient_ratio=ratio,shape_residual_per_us=shape,
          shape_definition="D13 - (c13/c23) * D23; null and root model both give zero. Tests relative magnitudes.",
          conditional_a_if_angular_clock_per_us=a,implied_coefficients_are_descriptive_only=True,
          phase_control_identifiability="An independent phase PSD excluding candidate contamination is needed for an absolute phase-background statement; these two differences cancel a stationary common quadratic-in-gap phase component.",
          covariance="Apply J C J^T, with J in wang_controle01.json; published joint C not identified.",
          comparisons="secondary retrospective, no selection on sign",Z=None)
(HERE/"DISCRIMINANTE_FOCK.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
print(json.dumps(data["targets"]),ratio,shape,a)
