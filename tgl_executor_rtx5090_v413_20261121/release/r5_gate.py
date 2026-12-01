"""CPU checks for the separate R5 design, result and exact-work receipts."""
from collections import Counter
from itertools import permutations
import json
import math
import random
from statistics import median

from prepare_release import HEX, require


CELLS = {"n25_unique", "n31_unique"}
LABELS = ("A0", "A1", "B")
CRITERION = dict(ci_samples=50000, ci_seed=413509025, upper_amortized=.90, upper_warm_p95=1.05,
                 aa_equivalence_ratio=1.05, upper_board_energy_ratio=1.0)


def validate_design(freeze):
    cells = freeze["cells"]
    require(freeze["schema"] == 5 and freeze["horizon"] == 8 and freeze["criterion"] == CRITERION,
            "Unexpected R5 design or criterion")
    require(len(cells) == 2 and {cell["key"] for cell in cells} == CELLS, "Unexpected R5 cells")
    seen = set()
    for cell in cells:
        orders = Counter({order: 3 for order in permutations(LABELS)})
        for extra in (("A0", "B", "A1"), ("B", "A1", "A0")):
            orders[extra if cell["key"] == "n25_unique" else extra[::-1]] += 1
        require(Counter(tuple(r["order"]) for r in cell["pairs"]) == orders, "Unbalanced R5 order")
        require(sorted(cell["pilot"]["order"]) == sorted(LABELS), "Invalid pilot")
        for row in [cell["pilot"], *cell["pairs"]]:
            require(all(HEX.fullmatch(row[k]) for k in ("input", "oracle")) and row["input"] not in seen,
                    "Invalid or repeated input permutation")
            seen.add(row["input"])


def positive(x):
    return type(x) in (int, float) and math.isfinite(x) and x > 0


def interval(xs):
    require(isinstance(xs, list) and len(xs) == 2 and all(positive(x) for x in xs) and xs[0] <= xs[1],
            "Invalid ratio confidence interval")
    return xs


def eligible(cell):
    require(cell["horizon"] == 8 and cell["exact_completed_triples"] == 20, "Incomplete H8 cell")
    session = cell["amortized_session_ms"]
    aa_lo, aa_hi = interval(session["aa_late_over_early_ci95"])
    aa = 1 / 1.05 <= aa_lo and aa_hi <= 1.05
    warm = cell["warm_p95_ratio"]
    require(positive(warm), "Invalid warm p95")
    timing = interval(session["ratio_ci95"])[1] <= .90 and warm <= 1.05 and aa
    energy = cell["shared_desktop_energy"]
    count = energy["eligible_triples"]
    require(type(count) is int and 0 <= count <= 20, "Invalid board window count")
    nonincrease = count == 20 and interval(energy["board_j_per_task"]["ratio_ci95"])[1] <= 1.0
    decision = timing and nonincrease
    require(session["aa_equivalent"] is aa and cell["time_criteria_pass"] is timing and
            energy["nonincrease"] is nonincrease and cell["eligible_for_runtime_review"] is decision,
            "R5 result flags disagree with measured controls")
    cold = cell["cold_ms"]["medians_by_replica"]
    require(set(cold) == set(LABELS) and all(positive(x) for x in cold.values()), "Missing cold cost in ms")
    require(set(cell["concurrency"]) == set(LABELS), "Missing environment observations")
    return decision


def quantile(values, fraction):
    ordered = sorted(values)
    position = (len(values) - 1) * fraction
    lower = int(position)
    return ordered[lower] + (position - lower) * (ordered[math.ceil(position)] - ordered[lower])


def replay_metrics(triples, cell):
    """Rebuild the gate from the observed chronological triples; units match the frozen analyzer."""
    h8, drift, joules = [], [], []
    warm = {k: [] for k in LABELS}
    cold = {k: [] for k in LABELS}
    for triple in triples:
        session, energy = {}, {}
        for label, r in triple.items():
            times = r["request_ns"][:7]
            require(len(times) == 7 and all(type(t) is int and t > 0 for t in [r["cold_ns"], *times]),
                    "Missing positive cold or warm request")
            warm[label].extend(t / 1e6 for t in times)
            cold[label].append(r["cold_ns"] / 1e6)
            session[label] = (r["cold_ns"] + sum(times)) / 1e6
            if r["energy"] is not None:
                start, end = r["marks"]
                value = (end["energy_mj"] - start["energy_mj"]) / 1000 / r["repeats"]
                require(positive(value) and value == r["energy"]["board_j_per_task"] and
                        r["wall_ns"] >= 3_000_000_000 and r["energy_exclusion"] is None, "Invalid warm board energy")
                energy[label] = value
        early, late = [k for k in triple if k != "B"]
        h8.append(session["B"] / math.sqrt(session["A0"] * session["A1"]))
        drift.append(session[late] / session[early])
        if len(energy) == 3:
            joules.append(energy["B"] / math.sqrt(energy["A0"] * energy["A1"]))

    def bootstrap(ratios):
        if min(ratios) == max(ratios):
            return [ratios[0], ratios[0]]
        rng = random.Random(CRITERION["ci_seed"])
        draws = [median(rng.choices(ratios, k=20)) for _ in range(CRITERION["ci_samples"])]
        return [quantile(draws, .025), quantile(draws, .975)]

    tail = {k: quantile(v, .95) for k, v in warm.items()}
    result = cell["amortized_session_ms"]
    require(cell["warm_p95_ratio"] == tail["B"] / math.sqrt(tail["A0"] * tail["A1"])
            and cell["cold_ms"]["medians_by_replica"] == {k:median(v) for k,v in cold.items()}
            and result["ratio_ci95"] == bootstrap(h8) and result["aa_late_over_early_ci95"] == bootstrap(drift),
            "Timing report differs from chronological raw triples")
    board = cell["shared_desktop_energy"]
    require(board["eligible_triples"] == len(joules), "Board window count differs from raw receipts")
    if len(joules) == 20:
        require(board["board_j_per_task"]["ratio_ci95"] == bootstrap(joules),
                "Board CI differs from raw energy counter")


def check_receipts(raw, freeze, freeze_sha, cells):
    """Match start, pilot, all 120 measured arms and finish to the same predeclared agenda."""
    events = (json.loads(line) for line in raw.splitlines())

    def take(kind):
        event = next(events, None)
        require(isinstance(event, dict) and event.get("kind") == kind, f"Expected {kind} receipt")
        return event

    require(take("start")["freeze"] == freeze_sha, "Wrong R5 start")
    warm_positions = 0
    for ci, cell in enumerate(freeze["cells"]):
        reps = 3
        measured = []
        for i, pair in enumerate([cell["pilot"], *cell["pairs"]], -1):
            triple = {}
            for label in pair["order"]:
                event = take("arm")
                arm = event["result"]
                require((event["cell"], event["triple"], event["label"], arm["replica"], arm["arm"]) ==
                        (ci, i, label, label, "B" if label == "B" else "A"), "Unexpected arm or chronology")
                require(all(arm[k] == pair[k] for k in ("input", "oracle")) and arm["repeats"] == reps
                        and len(arm["request_ns"]) == reps and arm["formulas"] == reps * 1024,
                        "Incomplete per-position oracle receipt")
                if i >= 0:
                    warm_positions += arm["formulas"]
                    triple[label] = arm
            if i == -1:
                sized = take("repetitions")
                reps = sized["repeats"]
                require(sized["cell"] == ci and type(reps) is int and 7 <= reps <= 1024, "Invalid warm work")
            else:
                measured.append(triple)
        replay_metrics(measured, cells[cell["key"]])
    require(take("finish")["freeze"] == freeze_sha and next(events, None) is None, "Incomplete or trailing R5 run")
    return warm_positions
