"""Retrospective same-device conventional-channel prediction from Wang control 01."""
import csv
import hashlib
import json
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    root = Path(__file__).resolve().parent
    dossier = json.loads((root / "manifesto_wang.json").read_text(encoding="utf-8"))
    for file, pin in dossier["sha256"].items():
        assert sha(root / file) == pin
    assert sha(root / dossier["source_pdf"]) == dossier["source_sha256"]
    with (root / "wang_fig1d.csv").open(encoding="utf-8", newline="") as stream:
        control = next(csv.DictReader(stream))
    assert control["n"] == "1"
    u, v = float(control["Tnn_us"]), float(control["T0n_us"])
    u_lo, u_hi = (float(control[k]) for k in ("Tnn_bar_lo_us","Tnn_bar_hi_us"))
    v_lo, v_hi = (float(control[k]) for k in ("T0n_bar_lo_us","T0n_bar_hi_us"))
    kappa, phi = 1/u, 1/v - .5/u
    sources = {(1,3):"b",(2,3):"c"}
    targets = {}
    for (m,n), panel in sources.items():
        group, = [r for r in dossier["figure_3_descriptive"]
                  if r["panel"] == panel and r["rho"] == [m,n]]
        # Upper coherence of an ideal preparation (|m> + |3>)/sqrt(2).
        # Eq. 1 gives the rate of |rho_mn|, not of its square.
        s = (m+n)/2
        q = (n-m)**2
        rate = s*kappa + q*phi
        a, b = s-q/2, q  # rate = a/u + b/v
        assert a >= 0 and b >= 0 and abs(rate-(a/u+b/v)) < 1e-13
        lifetime = group["descriptive_exponential_zero_floor"]["lifetime_us"]
        measured = 1/lifetime
        targets[f"{m}{n}"] = dict(m=m,n=n,gap_in_Fock_levels=n-m, amplitude_rate_per_us=rate,
            predicted_lifetime_us=1/rate, extracted_target_lifetime_us=lifetime,
            extracted_target_rate_per_us=measured, observed_minus_predicted_rate_per_us=measured-rate,
            observed_minus_predicted_lifetime_us=lifetime-1/rate,
            graph_bar_extrema_for_control_only_per_us=[a/u_hi+b/v_hi,a/u_lo+b/v_lo],
            control_rate_weights_on_inverse_T11_T01=[a,b], figure_3_panel=panel,
            target_points=group["points"], absolute_coherence_fit="A*exp(-t/T); A and T fitted, constant floor fixed to zero, unweighted")
    w, z = (targets[key]["extracted_target_lifetime_us"] for key in ("13","23"))
    jac_pred = [[0.,-4/v**2],[-2/u**2,-1/v**2]]
    jac_res = [[0.,4/v**2,-1/w**2,0.],[2/u**2,1/v**2,0.,-1/z**2]]
    # Validate both analytic Jacobians against centered finite differences.
    def evaluate(vec):
        uu,vv,ww,zz = vec
        r13, r23 = 4/vv, 2/uu + 1/vv
        return [r13,r23,1/ww-r13,1/zz-r23]
    inputs = [u,v,w,z]
    derivatives = [p+[0.,0.] for p in jac_pred] + jac_res
    max_delta = 0.
    for j,val in enumerate(inputs):
        step = 1e-5*val
        plus, minus = inputs.copy(),inputs.copy()
        plus[j] += step
        minus[j] -= step
        for row,(hi,lo) in enumerate(zip(evaluate(plus),evaluate(minus))):
            max_delta=max(max_delta,abs((hi-lo)/(2*step)-derivatives[row][j]))
    assert max_delta < 1e-7
    result = dict(analysis="Retrospectiva, modelo convencional, validação de forma; controle 01 exclusivamente",
        equations_source="Wang et al. PRL 103, 200404, Eq. 1 and Eq. 2; |rho_mn| decays exponentially if rho_(m+1,n+1) is zero.",
        units="Lifetimes in microseconds; kappa, phi, Gamma in inverse microseconds, amplitude damping of off-diagonal matrix element; no factor of 2*pi.",
        controls=dict(T11_us=u,T01_us=v,kappa_per_us=kappa,phi_total_per_us=phi), targets=targets,
        covariance=dict(input_order_lifetimes_us=["T11","T01","T13","T23"],
            J_prediction_wrt_T11_T01=jac_pred, J_observed_minus_prediction_wrt_all=jac_res,
            finite_difference_max_abs_error=max_delta,
            formulas="C_pred = J_pred C_(T11,T01) J_pred^T; C_res = J_res C_(T11,T01,T13,T23) J_res^T. All off-diagonal control/target terms belong in C.",
            status="No joint fit covariance for four lifetimes; unavailable counts and correlations. Printed bar extrema cover controls alone. No numerical C_res or Z."),
        identifiability="If additional rates g_mn enter, the 01 control contains g01; with population relaxation fixed by T11, residual is sensitive to g_mn-(n-m)^2*g01. A common quadratic component cancels exactly. An unmeasured preparation-specific secular drift could change the channel coefficients.",
        sign_convention="positive residual means faster observed amplitude decay",
        fit_scope="Model conditions: single stationary oscillator, common kappa and pure dephasing; ideal state support through n=3 eliminates feed from n=4. Target A and T obtained from Fig.3 only. Leakage and reconstruction floor may affect the measured times.",
        significance=None, source_sha256=dossier["source_sha256"],
        input_sha256={k:sha(root / k) for k in
               ("manifesto_wang.json","wang_fig1d.csv","wang_fig3.csv","wang_extrair.py","wang_controle01.py")})
    (root / "wang_controle01.json").write_text(json.dumps(result,indent=2,ensure_ascii=False,
                                             allow_nan=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()

