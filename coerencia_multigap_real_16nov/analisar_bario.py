"""Reanalyse published Ramsey summaries, verifying the Git object ID of each acquisition."""
import ast
import collections
import csv
import hashlib
import io
import json
import math
import re
import zipfile
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
SEGMENT = re.compile(r"data/ramseys_segmented_PM_data/Ramsey_experiment_(\[\[.*?\]\])_(\d+)_us_none_(\d{8}_\d{4})\.txt")
COLLECTIVE = re.compile(r"data/ramseys_contrasts_dimensions_PM_data/Ramsey_qudit_WaitTime0us_d=(\d+)_Cal_True_U1only_False_0_(\d{8}_\d{4})\.txt")


def first_measurements(content):
    result = []
    for line in content.decode().splitlines():
        fields = line.split(",")
        if len(fields) != 2:
            break
        try:
            result.append(tuple(map(float, fields)))
        except ValueError:
            break
    return np.array(result)


def envelope(entries):
    time = np.array([row["delay_us"] for row in entries], float)
    visibility = np.array([row["contrast"] for row in entries])
    scaled = time / max(time)
    def residual(q):
        return q[0] * np.exp(-q[1]*scaled - q[2]*scaled**2) - visibility
    result = least_squares(residual, [1, 1, 1], bounds=([0, 0, 0], [1, np.inf, np.inf]))
    assert result.success
    amp, linear, quadratic = result.x
    tau = 2 * max(time) / (linear + np.sqrt(linear**2 + 4*quadratic))
    return dict(scans=len(entries), delays_us=[min(time),max(time)],
                number_of_blocks=len({row["block"] for row in entries}),
                amplitude=amp, linear_per_us=linear/max(time), quadratic_per_us2=quadratic/max(time)**2,
                T_1e_ms=tau/1e3, rms_contrast_residual=math.sqrt(np.mean(result.fun**2)))


def load_counts(read_verified, header_name, header):
    files=ast.literal_eval(header.decode().splitlines()[-1])
    base=header_name.rsplit("/",1)[0]+"/raw_data_fluorescence/"
    images=[]
    for raw_file in files:
        local="/".join(raw_file.replace("\\","/").split("/")[-2:])
        raw=read_verified(base+local)
        exposures=np.array([json.loads(line)[0]["0"] for line in raw.splitlines()],dtype=int)
        images.append(exposures)
    return images


def threshold_for(images, upper):
    counts=np.concatenate([a.ravel() for a in images if a.size])
    return int(np.argmin(np.bincount(counts,minlength=upper)[:upper]))


def population(counts, threshold, drop_dark):
    if not counts.size:
        return np.nan,0
    bright=counts>threshold
    keep=~bright[:,0]
    if drop_dark:
        keep &= bright.any(axis=1)
    accepted=int(keep.sum())
    if not accepted:
        return np.nan,0
    return float(np.sum(keep & bright[:,1])/accepted),accepted


def main():
    tree=json.loads((HERE/"LOW_RELEASE_TREE.json").read_text())
    assert not tree["truncated"]
    pins={e["path"]:e["sha"] for e in tree["tree"] if e["type"]=="blob"}
    pairs=collections.defaultdict(list)
    acquisitions=collections.defaultdict(list)
    grouped=collections.defaultdict(dict)
    summary_contrasts=collections.defaultdict(dict)
    shots_segmented=0
    shots_collective=0
    used_collective=set()
    with zipfile.ZipFile(HERE/"Low_v2.zip") as archive:
        top=archive.namelist()[0]
        def read_verified(name):
            data=archive.read(top+name)
            assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==pins[name]
            return data
        source_csv="analysis/ramseys_segmented_PM/bussed_decay_times.csv"
        published={row["States"]:float(row["Decay Time"])/1e3 for row in csv.DictReader(
            io.StringIO(read_verified(source_csv).decode()))}
        sens=np.loadtxt(io.BytesIO(read_verified("analysis/quick_reference_arrays/transition_sensitivities.txt")),delimiter=",")
        skipped=[]
        for name in pins:
            seg=SEGMENT.fullmatch(name)
            col=COLLECTIVE.fullmatch(name)
            if not (seg or col):
                continue
            header=read_verified(name)
            data=first_measurements(header)
            if seg:
                images=load_counts(read_verified,name,header)
                acquisitions[seg[1]].append((int(seg[2]),seg[3],images,pins[name]))
            elif 2<=int(col[1])<=13:
                assert len(data)==2 and np.all(np.isfinite(data))
                assert np.all((data[:,1]>=0)&(data[:,1]<=1)) and data[0,0]==0 and data[1,0]>0
                grouped[col[2]][int(col[1])]=(name,header)
                summary_contrasts[col[2]][int(col[1])]=float(data[1,1]-data[0,1])
        for pair,records in acquisitions.items():
            threshold=threshold_for([image for _,_,images,_ in records for image in images],15)
            for delay,block,images,sha in records:
                marginal=[population(image,threshold,drop_dark=True) for image in images]
                y=np.array([p for p,_ in marginal])
                shots_segmented+=sum(len(a) for a in images)
                phase=2*np.pi*np.arange(len(y))/10
                keep=np.isfinite(y)
                if sum(keep)<3:
                    skipped.append(sha)
                    continue
                design=np.column_stack([np.ones(len(y)),np.cos(phase),np.sin(phase)])[keep]
                coeff,_,rank,_=np.linalg.lstsq(design,y[keep],rcond=None)
                assert rank==3
                pairs[pair].append(dict(delay_us=delay,block=block,n_phase=int(sum(keep)),
                    contrast=float(2*np.hypot(*coeff[1:])),threshold=threshold,
                    accepted_shots=sum(n for _,n in marginal),sha1=sha))
        dims=list(range(2,14))
        blocks=sorted(block for block,record in grouped.items() if set(dims)<=record.keys())
        raw_contrasts=[]
        for block in blocks:
            contrasts=[]
            for dim in dims:
                name,header=grouped[block][dim]
                refs=ast.literal_eval(header.decode().splitlines()[-1])
                assert all(k not in used_collective for k in refs) and len(set(refs))==2
                used_collective.update(refs)
                counts=load_counts(read_verified,name,header)
                shots_collective+=sum(len(a) for a in counts)
                threshold=threshold_for(counts,20)
                p=[population(a,threshold,drop_dark=False)[0] for a in counts]
                contrasts.append(p[0]-p[1])
            raw_contrasts.append(contrasts)
    rows={}
    for pair,entries in sorted(pairs.items()):
        states=ast.literal_eval(pair)
        def sensitivity(state):
            m_ground,f_excited,m_excited=state
            return sens[[1,5,11,19][f_excited-1]-m_excited,2+m_ground]
        rows[pair]=dict(envelope(entries),archived_table_sensitivity_MHz_per_gauss_field_unmatched=abs(sensitivity(states[0])-sensitivity(states[1])),
            authors_T_1e_ms=published.get(pair),scans_data=entries)
    block_to_pair=collections.defaultdict(set)
    for pair,entries in pairs.items():
        for row in entries:
            block_to_pair[row["block"]].add(pair)
    X=np.asarray(raw_contrasts)
    legacy_X=np.array([[summary_contrasts[block][d] for d in dims] for block in blocks])
    sample_cov=np.cov(X,rowvar=False,ddof=1)
    assert len(blocks)==4 and np.allclose(sample_cov,sample_cov.T)
    summary=dict(source="https://doi.org/10.5281/zenodo.15831874",release_git_tree=tree["sha"],
        rows=rows,skipped_scans=skipped,number_phase_points=sum(x["n_phase"] for e in pairs.values() for x in e),
        number_raw_shots_spectral=shots_segmented,number_raw_shots_zero_delay=shots_collective,
        number_scans=sum(map(len,pairs.values())),number_distinct_spectral_blocks=len(block_to_pair),
        common_blocks_between_distinct_spectral_pairs=sum(len(v)>1 for v in block_to_pair.values()),
        collective_zero_wait=dict(observable="initial minus shifted probability of first post-herald bright channel, recomputed from raw PMT shots using the authors' population convention",
           dims=dims,blocks=blocks,measured=X.tolist(),mean=X.mean(axis=0).tolist(),
           sample_covariance_across_blocks=sample_cov.tolist(),rank=int(np.linalg.matrix_rank(sample_cov)),
           unique_raw_files=len(used_collective),distinct_header_summary_rows=len(np.unique(legacy_X,axis=0)),
           distinct_raw_contrast_rows=len(np.unique(X,axis=0)),
           interpretation="Covariance of block contrasts (4 blocks, sequential measurements within a block). "
                          "No independence of blocks or 5-sigma tail assumed. Collective zero-delay summaries are not spectral rates."),
        full_covariance_of_spectral_residuals=None,Z_TGL=None)
    (HERE/"BARIO_RAMSEY.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(summary["number_scans"],summary["number_phase_points"],summary["number_distinct_spectral_blocks"],summary["common_blocks_between_distinct_spectral_pairs"],len(skipped))
    for pair,row in rows.items():print(pair,row["T_1e_ms"],row["authors_T_1e_ms"])
    print(blocks,summary["collective_zero_wait"]["rank"],sample_cov[0,:4])


if __name__=="__main__":
    main()
