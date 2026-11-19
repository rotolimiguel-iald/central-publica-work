"""Real Daya Bay spectra and conditional vacuum-shape reach. No simulated events."""
import hashlib
import io
import json
import math
import zipfile
from itertools import combinations
from pathlib import Path

import numpy as np
import yaml
from scipy.stats import chi2


HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "dayabay_analysis_dataset_npz_1-0-0.zip"
ORDER = Path("C:/IALD/Central de Patentes/Chatgpt/TUNEL/DO_CHATGPT/ORDEM_019")
PREREG = ORDER / "F8.2.NU4/PREREGISTRO_R1.json"
BENCH = Path("C:/IALD/Bancada_Um")
ALPHA_FINE_CODATA_2018 = 7.2973525693e-3
PUBLISHED_MD5 = "dfc33dce75508b53e9821329b3e06a17"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_spectra(archive, period, edges):
    path = f"npz/dayabay_dataset/dayabay_ibd_spectra_{period}.npz"
    histograms = {}
    with np.load(io.BytesIO(archive.read(path)), allow_pickle=False) as data:
        for key in data.files:
            values = data[key]
            lo = values["E_min_MeV"]
            hi = values["E_max_MeV"]
            counts = values["N"]
            assert np.all((counts >= 0) & (counts == np.floor(counts)))
            assert np.allclose(hi[:-1], lo[1:], atol=1e-12, rtol=0)
            source_edges = np.r_[lo, hi[-1]]
            indices = [int(np.abs(source_edges - x).argmin()) for x in edges]
            assert np.allclose(source_edges[indices], edges, atol=1e-12, rtol=0)
            assert np.sum(counts[:indices[0]]) == np.sum(counts[indices[-1]:]) == 0
            histograms[key.removeprefix("ibd_spectrum_")] = [
                int(counts[i:j].sum()) for i, j in zip(indices, indices[1:])
            ]
    return histograms


def main():
    raw = ARCHIVE.read_bytes()
    assert hashlib.md5(raw).hexdigest() == PUBLISHED_MD5
    prereg = json.loads(PREREG.read_bytes())
    physics = prereg["reference_inputs"]
    constants = prereg["constants"]
    hbar = prereg["hbar_implementation_eV_s"]
    c = constants["c_m_s"]
    tau = math.sqrt(constants["h_J_s"] / math.tau * constants["G_SI"] / c**5)
    beta = ALPHA_FINE_CODATA_2018 * math.sqrt(math.e)
    mass2 = [0.0, physics["dm21_eV2"], physics["dm31_eV2"]]
    s12, s13 = physics["sin2theta12"], physics["sin2theta13"]
    weights = [(1-s12)*(1-s13), s12*(1-s13), s13]
    lower_pee = (2*max(weights) - 1)**2
    assert 2*max(weights) > 1
    with zipfile.ZipFile(ARCHIVE) as z:
        def parameters(name):
            return yaml.safe_load(z.read("npz/parameters/" + name + ".yaml"))
        mass = parameters("pdg2024")["parameters"]
        mp, mn, me = (mass[k] for k in ("ProtonMass","NeutronMass","ElectronMass"))
        energy_floor = ((mn+me-mp)*(mn+me+mp)/(2*mp)) * 1e6
        baselines = parameters("baselines")["parameters"]["baseline"]
        edges = np.loadtxt(io.BytesIO(z.read("npz/parameters/final_erec_bin_edges.tsv")), skiprows=1)
        full = read_spectra(z, "total", edges)
        periods = {p:read_spectra(z, p, edges) for p in ["6AD","8AD","7AD"]}
        for detector, counts in full.items():
            combined = np.sum([q[detector] for q in periods.values() if detector in q], axis=0)
            assert np.array_equal(counts, combined)
        covariance_inputs = {k:parameters(k)["correlations"] for k in
                            ["detector_relative","reactor_fission_fractions_scale"]}
        metadata = {n:sha(z.read(n)) for n in z.namelist() if not n.endswith("/")}
    total_deviance_bound = 0.0
    total_kl_bound = 0.0
    detectors = {}
    for detector, spectrum in full.items():
        length = max(baselines[detector].values())
        relative = 0.0
        losses = {}
        for i,j in combinations(range(3), 2):
            freq = (mass2[j]-mass2[i])/(2*energy_floor*hbar)
            rate = beta*tau*physics["Kfac"]*freq**2/2
            loss = -math.expm1(-rate * length/c)
            losses[f"{j+1}{i+1}"] = loss
            relative += 2*weights[i]*weights[j]*loss / lower_pee
        count = sum(spectrum)
        bound = 2*count*(math.log1p(relative) - math.log1p(-relative))
        kl_bound = count*(2*relative/(1-relative))**2
        total_deviance_bound += bound
        total_kl_bound += kl_bound
        detectors[detector] = dict(events=count, baselines_m=baselines[detector],
            spectrum=spectrum, max_coherence_loss=losses, max_relative_intensity_change=relative,
            twice_abs_log_lr_ceiling=bound)
    events = sum(row["events"] for row in detectors.values())
    a_max = max(row["max_relative_intensity_change"] for row in detectors.values())
    exposure_upper = 0.5 * chi2.isf(0.001, 2*(events+1)) / (1-a_max)
    poisson_KL = exposure_upper * a_max**2
    poisson = dict(
        scope="Unconditioned independent Poisson cells at fixed common instrument parameters. "
              "99.9% coverage bound for null expected total from observed count, valid under "
              "either endpoint; this is an exposure interval, not clock calibration.",
        confidence=0.999, expected_null_total_upper=exposure_upper,
        max_relative_mean_change=a_max, KL_upper=poisson_KL,
        power_minus_size_upper=math.sqrt(poisson_KL/2),
        twice_abs_log_lr_ceiling=2*(events*(-math.log1p(-a_max)) + exposure_upper*a_max))
    sources = [PREREG, ORDER/"F8.2.NU3/archive_contracts/CONTRATOS_RECUPERADOS_R1.md",
        BENCH/"bancada/neutrino_contract.py", BENCH/"fontes_externas/F7.2/TABELA_DE_PODER_POR_CANAL_V3.md"]
    limits = [
        dict(texture="Gamma21=Gamma31, Gamma32=0",UL90_GeV=3.75e-27,eq=13),
        dict(texture="Gamma31=Gamma32, Gamma21=0",UL90_GeV=2.07e-25,eq=16),
    ]
    for bound in limits:
        bound["damping_at_UL_on_published_texture_only"] = {}
        for E_MeV in (2,4,8):
            gamma_eV = 1e9*bound["UL90_GeV"]*(E_MeV/1000)**-2
            exponent = gamma_eV/hbar * 52500/c
            bound["damping_at_UL_on_published_texture_only"][f"{E_MeV}MeV"] = -math.expm1(-exponent)
    answer = dict(scope="Observed counts; conditional law and shape-only power inequality; no observed TGL fit",
        release_url="https://doi.org/10.5281/zenodo.17587229",
        analysis_paper="https://doi.org/10.1103/PhysRevLett.130.161802", release_md5=PUBLISHED_MD5,
        release_sha256=sha(raw), release_member_sha256=metadata,
        source_hashes={str(p):sha(p.read_bytes()) for p in sources}, self_sha256=sha(Path(__file__).read_bytes()),
        beta=beta, tau_s_conditional=tau, Kfac=physics["Kfac"], mass_squared_eV2=mass2,
        coupling_weights=weights, vacuum_Pee_lower=lower_pee, true_IBD_threshold_eV=energy_floor,
        texture_normalized_to_31={f"{j+1}{i+1}":((mass2[j]-mass2[i])/mass2[2])**2 for i,j in combinations(range(3),2)},
        reconstructed_bin_edges_MeV=edges.tolist(), detectors=detectors,
        all_events=events, all_detector_period_spectra=sum(map(len,periods.values())),
        extended_Poisson=poisson,
        period_counts={p:sum(sum(a) for a in h.values()) for p,h in periods.items()},
        twice_abs_shape_log_lr_ceiling_conditional=total_deviance_bound,
        KL_upper_conditional=total_kl_bound, sqrt_2KL_upper_conditional=math.sqrt(2*total_kl_bound),
        test_power_minus_size_upper_conditional=math.sqrt(total_kl_bound/2),
        one_sided_5sigma_size=math.erfc(5/math.sqrt(2))/2,
        released_correlations_examples=covariance_inputs, independent_tau_calibration=None,
        full_joint_covariance_TGL=None, Z_observed_TGL=None, target_fit_performed=False,
        juno=dict(IBD_candidates=8294,days=207.2,TAO_IBD_candidates=90280,source="https://arxiv.org/html/2609.37895v1",
        damping_primary_reanalysis="https://arxiv.org/html/2606.13362v2", shared_sample=True,
        n=-2, reference_energy_GeV=1, limits=limits))
    data=json.dumps(answer,indent=2,ensure_ascii=False,allow_nan=False)+"\n"
    temp=HERE/"RESULTADO_F7.tmp"
    temp.write_text(data,encoding="utf-8")
    assert json.loads(temp.read_bytes())["all_events"] == answer["all_events"]
    temp.replace(HERE/"RESULTADO_F7.json")
    for k in ["all_events","all_detector_period_spectra","period_counts","twice_abs_shape_log_lr_ceiling_conditional",
             "sqrt_2KL_upper_conditional","test_power_minus_size_upper_conditional","true_IBD_threshold_eV"]:
        print(k, answer[k])


if __name__ == "__main__":
    main()

