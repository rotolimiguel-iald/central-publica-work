"""Digitize the experimental PDF vector markers, not the theoretical lines."""
from pathlib import Path
import csv
import hashlib
import json

import fitz
import numpy as np
import scipy
from scipy.optimize import curve_fit

ROOT = Path(__file__).resolve().parent
PDF = ROOT / "Wang2009.pdf"
EXPECTED_SHA = "000b26d57e4c073abe86ac19db7bc4313b528592f618ef4e82fd12d4bcea80e4"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def table(name, rows):
    with (ROOT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def center(path):
    rect = path["rect"]
    return (rect.x0 + rect.x1) / 2, (rect.y0 + rect.y1) / 2


def extract_times(pdf):
    drawing = pdf[1].get_drawings()
    ticks = [drawing[k]["items"][0][1].y for k in (1014, 1018, 1020, 1023)]
    decades = np.array([-1., 0., 1., 2.])
    a, b = np.polyfit(ticks, decades, 1)
    assert np.max(abs(a * np.array(ticks) + b - decades)) < .00015

    def lifetime(y):
        return float(10 ** (a * y + b))

    def measured(n, marker, bar, color):
        d = drawing[marker]
        assert d["fill"] == color
        x, y = center(d)
        kind, p, q = drawing[bar]["items"][n-1]
        assert kind == "l" and abs(p.x - q.x) < .001 and abs(x - p.x) < .003
        assert min(p.y, q.y) <= y <= max(p.y, q.y)
        return lifetime(y), lifetime(max(p.y, q.y)), lifetime(min(p.y, q.y))

    rows = []
    for n in range(1, 9):
        nn, nn_lo, nn_hi = measured(n, 966 + n, 963, (0., 0., 1.))
        cn, cn_lo, cn_hi = measured(n, 975 + 2*n, 964, (1., 0., 0.))
        residual = 1/cn - .5/nn
        lower = 1/cn_hi - .5/nn_lo
        upper = 1/cn_lo - .5/nn_hi
        black = lifetime(center(drawing[993 + n])[1]) if n <= 7 else None
        rows.append(dict(n=n, spectral_gap_GHz=6.971*n, Tnn_us=nn, Tnn_bar_lo_us=nn_lo,
                         Tnn_bar_hi_us=nn_hi, T0n_us=cn, T0n_bar_lo_us=cn_lo,
                         T0n_bar_hi_us=cn_hi, rate_residual_per_us=residual,
                         residual_min_graphical_box=lower, residual_max_graphical_box=upper,
                         residual_over_n_squared_per_us=residual / n**2,
                         derived_black_marker_Tphi_n_us=black))
    return rows


def extract_traces(pdf):
    drawing = pdf[2].get_drawings()
    tx = [drawing[i]["items"][0][1].x for i in (998, 1000, 1002, 1005)]
    a, b = np.polyfit(tx, (0., 5., 10., 15.), 1)
    assert max(abs(a*np.asarray(tx) + b - [0,5,10,15])) < .001

    def points(panel, background, prepared_m, m, n, ids, color):
        rect = drawing[background]["rect"]
        def convert(x, y, marker):
            return dict(panel=panel, prepared_first_index=prepared_m, prepared_second_index=3,
                        rho_m=m, rho_n=n, absolute_gap=n-m, pdf_vector_marker=marker,
                        time_us=float(a*x+b), absolute_coherence=.5*(rect.y1-y)/rect.height)
        if color == "cross":
            pairs = drawing[994]["items"]
            assert len(pairs) == 66
            for j in range(0,66,2):
                l1, l2 = pairs[j:j+2]
                assert l1[0] == l2[0] == "l"
                x1,y1 = (l1[1] + l1[2]) / 2
                x2,y2 = (l2[1] + l2[2]) / 2
                assert abs(x2-x1)<.003 and abs(y2-y1)<.003
                yield convert((x1+x2)/2, (y1+y2)/2, f"994/{j//2}")
        else:
            for k in ids:
                d = drawing[k]
                assert d["fill"] == color and d['items'][0][0] in ('c','re')
                yield convert(*center(d), str(k))

    red, blue = (1.,0.,0.), (0.,0.,1.)
    series = [
        ("a",1241,0,0,3,range(1242,1274),red),
        ("b",1069,1,0,2,range(1070,1103),red),
        ("b",1069,1,1,3,range(1103,1169,2),blue),
        ("c",894,2,0,1,range(895,928),red),
        ("c",894,2,1,2,range(928,994,2),blue),
        ("c",894,2,2,3,(), "cross"),
    ]
    rows = []
    descriptions = []
    for spec in series:
        group = list(points(*spec))
        t = np.array([row["time_us"] for row in group])
        z = np.array([row["absolute_coherence"] for row in group])
        assert np.all(np.diff(t) > 0) and np.all((z>-.001) & (z<=.51))
        stats = dict(panel=spec[0], rho=[spec[3],spec[4]], points=len(t),
                     t_start_us=t[0], t_end_us=t[-1], initial=z[0], maximum=z.max(),
                     t_at_maximum_us=t[z.argmax()], final=z[-1])
        if spec[4] == 3:
            def expo(t, amplitude, lifetime):
                return amplitude*np.exp(-t/lifetime)
            params, _ = curve_fit(expo, t, z, p0=(.45,1.5), bounds=(0,np.inf))
            stats["descriptive_exponential_zero_floor"] = dict(amplitude=params[0],
                     lifetime_us=params[1], rms=float(np.sqrt(np.mean((z-expo(t,*params))**2))))
        rows.extend(group)
        descriptions.append(stats)
    assert len(rows) == 197
    return rows, descriptions


def extract_populations(pdf):
    d = pdf[1].get_drawings()
    ticks = [d[i]["items"][0][1].x for i in (908,910,912,914,916)]
    a, b = np.polyfit(ticks, [0,2,4,6,8], 1)
    y0, ymax = (d[i]["items"][0][1].y for i in (918,922))
    rows = []
    for j in range(29):
        # Use the outlines for square markers: the corresponding filled
        # rectangles are clipped to the chart boundary on several markers.
        series = {f"rho_{k}": center(d[i]) for k,i in
                  (("00",732+2*j),("11",789+j),("33",819+j),("03",850+2*j))}
        seg1, seg2 = d[818]["items"][2*j:2*j+2]
        assert seg1[0] == seg2[0] == "l"
        p = (seg1[1] + seg1[2])/2
        assert abs(p - (seg2[1]+seg2[2])/2) < .003
        series["rho_22"] = (p.x,p.y)
        xy = np.array(list(series.values()))
        assert np.ptp(xy[:,0]) < .003
        row = dict(time_us=float(a*np.mean(xy[:,0])+b))
        row.update({k:float(.8*(y0-y)/(y0-ymax)) for k,(x,y) in series.items()})
        row["population_sum_0_to_3"] = sum(row[k] for k in ("rho_00","rho_11","rho_22","rho_33"))
        rows.append(row)
    return rows



def main():
    assert sha(PDF) == EXPECTED_SHA
    with fitz.open(PDF) as pdf:
        lifetimes = extract_times(pdf)
        traces, summary = extract_traces(pdf)
        populations = extract_populations(pdf)
    table("wang_fig1d.csv", lifetimes)
    table("wang_fig3.csv", traces)
    table("wang_fig1c.csv", populations)
    c3 = [z for z in traces if z['panel'] == 'a']
    common = []
    for point in populations:
        candidates = [z for z in c3 if abs(z["time_us"] - point["time_us"]) < .001]
        if candidates:
            assert len(candidates) == 1
            common.append(abs(candidates[0]["absolute_coherence"] - point["rho_03"]))
    assert len(common) >= 25
    manifest = dict(source_pdf=PDF.name, source_sha256=sha(PDF),
        title="Decoherence Dynamics of Complex Photon States in a Superconducting Circuit",
        doi="10.1103/PhysRevLett.103.200404", metadata_url="https://arxiv.org/abs/0909.4585",
        author_copy="https://web.physics.ucsb.edu/~martinisgroup/papers/Wang2009b.pdf",
        experimental_gap_count=len(lifetimes), experimental_trace_markers=len(traces),
        fig1c_delays=len(populations), fig1c_tomography_markers=5*len(populations),
        fig1c_population_sum_range=[min(z['population_sum_0_to_3'] for z in populations),
                                    max(z['population_sum_0_to_3'] for z in populations)],
        fig1c_vs_fig3a_rho03_shared_times=len(common), common_max_abs_diff=float(max(common)),
        reported_resonator_frequency_GHz=6.971, figure_3_descriptive=summary,
        kind="Experimental points digitized from published vector PDF, not shot records",
        controls="Tnn population from the same acquisitions; authors' standard pure-dephasing coefficient jointly estimated. Shared reconstruction and setting.",
        unavailable="Shot-level counts, clock-noise calibration at acquisition, same-device frequency-noise PSD and joint covariance were not located.",
        graphical_error_interpretation="Rectangle extrema taking both plotted lifetime bars at their endpoints. Not a calibrated joint probability region.",
        significance=None, software=dict(pymupdf=fitz.VersionBind, numpy=np.__version__, scipy=scipy.__version__),
        sha256={f:sha(ROOT/f) for f in ("wang_extrair.py","wang_fig1c.csv","wang_fig1d.csv","wang_fig3.csv")})
    (ROOT / "manifesto_wang.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False,
                                      allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

