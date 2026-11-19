"""Experimental control covariance from Low et al. v2. Read original files as data only."""
import ast
from collections import defaultdict
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

import numpy as np

from hyperfine import transition


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
B_PM = 4.20958740234375
PROBES = ((0,2,0),(-1,4,-3))
SOURCE = "https://doi.org/10.1038/s41467-026-72662-8"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    archive = ROOT/"Low_v2.zip"
    tree_path = ROOT/"LOW_RELEASE_TREE.json"
    tree = json.loads(tree_path.read_bytes())
    blobs = {r["path"]:r["sha"] for r in tree["tree"] if r["type"] == "blob"}
    pins = {}
    with zipfile.ZipFile(archive) as z:
        prefix = z.namelist()[0]
        names = [s[len(prefix):] for s in z.namelist() if not s.endswith("/")]
        def read(name):
            raw = z.read(prefix+name)
            git_id = hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
            assert git_id == blobs[name],name
            pins[name] = digest(raw)
            return raw
        for name in ["class_constants.py","class_utils.py","class_barium.py",
                     "segmented_ramseys_PM.py","180Hz_magnetic_field_probe.py",
                     "calibration_analysis.py","magnetic_field_fitting.py","scripts.org"]:
            read("analysis/"+name)
        table = np.loadtxt(io.BytesIO(read("analysis/quick_reference_arrays/transition_sensitivities.txt")),delimiter=",")
        check = {}
        for bval in [B_PM,12.3]:
            differences=[]
            for F in range(1,5):
                for md in range(-F,F+1):
                    for ms in range(-2,3):
                        row=F**2-1+F-md
                        if np.isfinite(table[row,ms+2]):
                            k=transition((ms,F,md),bval)[1]
                            differences.append((ms,F,md,float(abs(table[row,ms+2]-k))))
            check[str(bval)] = dict(checked=len(differences),
                matching_1e_6=sum(row[-1]<1e-6 for row in differences),
                discrepant_labels_at_12G=[row for row in differences if row[-1]>=1e-6] if bval==12.3 else None)
        targets = defaultdict(list)
        for name in names:
            if not name.startswith("data/ramseys_segmented_PM_data/Ramsey_experiment_") or not name.endswith(".txt"):
                continue
            lines = [l for l in read(name).decode().splitlines() if l.strip()]
            idx = next(i for i,l in enumerate(lines) if l.startswith("[["))
            labs = tuple(tuple(q) for q in ast.literal_eval(lines[idx]))
            fs = ast.literal_eval(lines[idx+1])[0]
            refs = ast.literal_eval(lines[idx+2])
            assert len(labs) == len(fs) == len(refs) == 2
            targets[labs].append((fs[0]-fs[1],*refs))
        raw_xyz = read("data/magnetic_field_data/2024_10_01_2049.txt").decode()
        xyz = np.asarray([[float(t.split(":")[1]) for t in row.split(",")] for row in raw_xyz.splitlines()])
        assert xyz.shape == (60000,3)
        xyz_summary = dict(n=len(xyz),mean_G=xyz.mean(0).tolist(),
            covariance_mG2=(np.cov(xyz.T)*1e6).tolist(),correlation=np.corrcoef(xyz.T).tolist(),
            lag_autocorrelations={},batch_mean_SE_microG={})
        for k in [1,10,100,1000]:
            rho = np.corrcoef(xyz[:-k].T,xyz[k:].T)[:3,3:].diagonal()
            block = xyz.reshape(-1,k,3).mean(1)
            xyz_summary["lag_autocorrelations"][k]=rho.tolist()
            xyz_summary["batch_mean_SE_microG"][k]=(1e6*block.std(0,ddof=1)/np.sqrt(len(block))).tolist()
        controls=defaultdict(list)
        for name in names:
            if "/proper_referencing/magnet_data_coils_grounded/" not in name or not name.endswith(".txt"):
                continue
            if "Shots250_RamseyWait50us" not in name: raise ValueError(name)
            day, hhmm = re.search(r"(\d{8})_(\d{4})\.txt$",name).groups()
            l=read(name).decode().splitlines()
            assert tuple(tuple(q) for q in ast.literal_eval(l[2])) == PROBES
            applied, reference = np.array(ast.literal_eval(l[1])),np.array(ast.literal_eval(l[3]))
            controls[day].append((hhmm,float(l[0])*1e-6,(applied-reference)*1e6))
    pair_info = []
    dk = []
    for label in sorted(targets):
        rr=np.array(targets[label]); ea,ka=transition(label[0],B_PM); eb,kb=transition(label[1],B_PM)
        gap=ea-eb
        kval=ka-kb
        def saved_k(lbl):
            ms,F,md=lbl
            return float(table[F**2-1+F-md,ms+2])
        pair_info.append(dict(labels=label,n=len(rr),slopes_MHz_G=[ka,kb],signed_diff_MHz_G=kval,
            stale_table_slope_diff_MHz_G=saved_k(label[0])-saved_k(label[1]),
            signed_hyperfine_gap_MHz=gap,published_AOM_diff_MHz_min_median_max=[float(rr[:,0].min()),float(np.median(rr[:,0])),float(rr[:,0].max())],
            max_abs_measured_plus_predicted_gap_MHz=float(np.max(abs(rr[:,0]+gap)))))
        dk.append(kval)
    k0,k1 = [transition(label,B_PM)[1] for label in PROBES]
    # x=f_meas-f_reference in Hz of file; relative splittings fix opposite
    # sign to atomic transition frequencies for the stated labeling.
    to_proxy=np.array([[k1/(k1-k0),-k0/(k1-k0)],[1/(k1-k0),-1/(k1-k0)]])
    pair_map=np.array(dk)[:,None]*to_proxy[1][None,:]
    days={}
    for day,records in sorted(controls.items()):
        ordered=sorted(records); t=np.array([r[1] for r in ordered]); x=np.vstack([r[2] for r in ordered])
        design=np.column_stack((np.ones(len(t)),np.cos(2*np.pi*60*t),np.sin(2*np.pi*60*t),
                                 np.cos(2*np.pi*180*t),np.sin(2*np.pi*180*t)))
        coeffs,_,rank,_ = np.linalg.lstsq(design,x,rcond=None)
        assert rank==5
        residual=x-design@coeffs
        C=np.cov(x.T); Cres=residual.T@residual/(len(x)-rank)
        covproxy=to_proxy@Cres@to_proxy.T
        paircov=pair_map@Cres@pair_map.T
        transfer_sigma=np.sqrt(np.diag(paircov))
        assert np.allclose(transfer_sigma,abs(np.array(dk))*np.sqrt(covproxy[1,1]))
        days[day]=dict(n=len(t),dof=len(t)-int(rank),timestamp_hhmm=[r[0] for r in ordered],
            LT_wait_seconds=t.tolist(),leg_deltaHz=x.tolist(),field_source="permanent magnets; grounded coils",Ramsey_wait_us=50,shots=250,
            C_Hz2=C.tolist(),C_after_common_harmonic_design_Hz2=Cres.tolist(),correlation_after=np.corrcoef(residual.T).tolist(),
            harmonic_coeffs_Hz=coeffs.tolist(),component_order=["constant","cos60","sin60","cos180","sin180"],
            cov_commonHz_fieldmicroG_proxy_raw=(to_proxy@C@to_proxy.T).tolist(),
            cov_commonHz_fieldmicroG_proxy_residual=covproxy.tolist(),
            lag1_residual_cor=np.corrcoef(residual[1:].T,residual[:-1].T)[:2,2:].diagonal().tolist(),
            conditional_pair_cov_low_rank_Hz2=paircov.tolist(),conditional_rank=int(np.linalg.matrix_rank(paircov)),
            conditional_pair_rms_Hz=transfer_sigma.tolist(),conditional_quasistatic_magnetic_T1e_seconds=(1/(np.sqrt(2)*np.pi*transfer_sigma)).tolist())
    per_label={str(tuple(label)):dict(slope_PM_MHz_G=transition(label,B_PM)[1],index=[label[1]**2-1+label[1]-label[2],label[0]+2]) for label in sorted(set(PROBES)|{t for pair in targets for t in pair})}
    out=dict(source=SOURCE,git_tree=tree["sha"],git_blobs_verified=len(pins),member_SHA256=pins,
        zip_SHA256=digest(archive.read_bytes()),reference_tree_SHA256=digest(tree_path.read_bytes()),
        script_SHA256=digest(Path(__file__).read_bytes()),hyperfine_script_SHA256=digest((HERE/"hyperfine.py").read_bytes()),
        B_PM_G=B_PM,control_sensitivity_MHz_G=[k0,k1],saved_table_check=check,per_label=per_label,
        pair_order=pair_info,probe_to_proxy_matrix=to_proxy.tolist(),probe_to_pair_matrix=pair_map.tolist(),controls=days,
        xyz=xyz_summary,experimental_total_C=None,physical_TGL_clock_s=None,observed_Z_TGL=None,
        timing_link="Independent PM control on 20250312 before March targets; 20250513 independent later comparison. "
        "Minute-scale filenames, no synchronized per-shot field or laser phase; attached reference frequency is not a cross-covariance estimate.",
        note="Both proxy covariance and pair coherence times combine control measurement error with apparatus noise; "
        "the transfer is conditional on linear sensitivities at the PM field, one-to-one frequency-difference gain and a shared quasi-static Gaussian field.")
    temp=HERE/"LOW_CONTROL.tmp";temp.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    assert json.loads(temp.read_bytes())["controls"]["20250312"]["n"]==22;temp.replace(HERE/"LOW_CONTROL.json")
    print("labels", len(pair_info),"checks",check)
    for day,r in days.items():
        print(day,r["cov_commonHz_fieldmicroG_proxy_residual"],r["conditional_quasistatic_magnetic_T1e_seconds"])


if __name__=="__main__":
    main()

