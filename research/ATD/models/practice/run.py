"""Run from this folder with Python, numpy and pandas. No writes outside this experiment."""
import ast
import csv
import hashlib
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
from cohort_kernel import simulate, extend_with_n3

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "output" / "practice"
OUT.mkdir(parents=True, exist_ok=True)
DATA = ROOT / "inputs" / "practice"
C = DATA / "model_core.py"
D = DATA / "calculate_portable.py"
SHORT = DATA / "current_continuation_central.csv"
TAIL = DATA / "conditional_tail.csv"
HISTORY = DATA / "updated_data_fixed_parameters_history.csv"
COPY = DATA / "four_scenarios_saved.csv"
FIRST, LAST = 2025, 2100
YEARS = np.arange(FIRST, LAST + 1)
HALF_ROLLOUT, HALF_NORM = 5, 7
METRICS = ("CDI_effective_Nplus3", "K_effective_Nplus3", "systematization_debt", "agency_stock")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def coefficients(path, name):
    for node in ast.parse(path.read_text(encoding="utf-8-sig")).body:
        if isinstance(node, ast.AnnAssign) and node.target.id == name:
            return ast.literal_eval(node.value)
    raise KeyError(name)


CONFIGS = coefficients(C, "SCENARIOS")
N3 = coefficients(D, "N3")


def make_reference(history):
    short = pd.read_csv(SHORT).set_index("year")
    gap = pd.concat([short.Gap_effective, pd.read_csv(TAIL).set_index("year").gap.loc[2031:]])
    assert np.array_equal(gap.index.to_numpy(), YEARS)
    row = short.loc[FIRST]
    # After 2030 use the already saved illustrative saturation. Apply the same slowdown
    # to the two original slopes: reference Gap is unchanged, D/K split is conditional.
    dt = (gap - gap.iloc[0]) / (row.annual_demand_increment - row.annual_capacity_increment)
    ref = pd.DataFrame(index=YEARS)
    ref[METRICS[0]] = row.CDI_effective + dt * row.annual_demand_increment
    ref[METRICS[1]] = row.K_effective + dt * row.annual_capacity_increment
    ref.loc[short.index, [METRICS[0], METRICS[1]]] = short[["CDI_effective", "K_effective"]].to_numpy()
    debt = [history.loc[FIRST, "systematization_debt"]]
    for year in YEARS[:-1]:
        # Same debt carry-over as ChronologicalEstimator.history in the historical bridge.
        debt.append(0.86 * debt[-1] + 0.16 * max(gap.loc[year], 0.0))
    ref[METRICS[2]] = debt
    ref[METRICS[3]] = 0.72
    assert np.allclose(ref[METRICS[0]] - ref[METRICS[1]], gap, atol=1e-10, rtol=0)
    return ref


def coverage(age, half):
    if age <= 0 or math.isinf(half):
        return 0.0
    if half == 0:
        return 1.0
    return -math.expm1(-math.log(2) * (age / half) ** 2)


def norm_share(ages, half):
    if math.isinf(half):
        return np.zeros(len(ages))
    if half == 0:
        return np.ones(len(ages))
    return -np.expm1(-math.log(2) * ages / half)


def closure(gap):
    for i in range(len(gap) - 4):
        if np.all(gap[i:i+5] <= 0):
            return int(YEARS[i])
    return None


def run():
    inputs = [COPY, SHORT, TAIL, HISTORY, C, D]
    pins = {p.relative_to(ROOT).as_posix():digest(p) for p in inputs}
    old = pd.read_csv(COPY, float_precision="round_trip")
    history = pd.read_csv(HISTORY, float_precision="round_trip").set_index("year")
    reference = make_reference(history)
    ref_values = reference[list(METRICS)].to_numpy()
    gap_ref = ref_values[:, 0] - ref_values[:, 1]

    def path(scenario, entry, norm_half):
        inherited = reference.loc[entry]
        start = {"CDI_effective":inherited[METRICS[0]], "K_effective":inherited[METRICS[1]],
                 "systematization_debt":inherited[METRICS[2]]}
        cfg = CONFIGS[scenario]
        base = simulate(cfg, start, entry, LAST, norm_half)
        return extend_with_n3(base, N3[scenario], cfg["reconstruction"], norm_half)

    @lru_cache(maxsize=None)
    def cohort(scenario, entry, norm_half):
        return path(scenario, entry, norm_half)[list(METRICS)].to_numpy()

    def aggregate(scenario, rollout_half, norm_half):
        fractions = np.array([coverage(y - FIRST, rollout_half) for y in YEARS])
        # A cohort first participates in the year after its handover date.
        # The untransferred share stays on the common path; the handover does not reset any inherited D/K/debt.
        total = (1 - fractions[:, None]) * ref_values
        norm = np.zeros(len(YEARS))
        for idx, mass in enumerate(np.diff(fractions)):
            if mass == 0:
                continue
            values = cohort(scenario, int(YEARS[idx]), norm_half)
            total[idx+1:] += mass * values[1:]
            norm[idx+1:] += mass * norm_share(np.arange(1, len(values)), norm_half)
        assert np.all(norm <= fractions + 1e-12) and np.allclose(total[0], ref_values[0])
        assert np.all(np.diff(norm) >= -1e-12) and np.all(np.isfinite(total))
        assert total[:,2].min() >= -1e-12 and total[:,3].min() >= 0 and total[:,3].max() <= 1+1e-12
        return total, fractions, norm

    yearly, results, checks = [], [], {}
    combos = [(a,n) for a in (3,5,8) for n in (3,7,12)] + [(5,0),(0,7),(0,0)]
    for scenario in CONFIGS:
        saved = old[old.scenario == scenario].set_index("year").loc[YEARS]
        verify = path(scenario, FIRST, 0).set_index("year")
        columns = [k for k in saved if k not in ("variant","scenario")]
        assert set(columns) == set(verify.columns)
        error = np.abs(saved[columns].to_numpy() - verify[columns].to_numpy()).max()
        assert error < 1e-8, (scenario,error)
        checks[scenario] = float(error)
        no_rollout, zero_share, zero_norm = aggregate(scenario,math.inf,HALF_NORM)
        assert np.array_equal(no_rollout,ref_values) and not np.any(zero_share) and not np.any(zero_norm)
        old_gap = saved.Gap_effective_Nplus3.to_numpy()
        for a,n in combos:
            vals, adopted, established = aggregate(scenario,a,n)
            gap = vals[:,0] - vals[:,1]
            if a==0 and n==0:
                np.testing.assert_allclose(gap, old_gap, rtol=0, atol=1e-8)
            if n==0:
                np.testing.assert_allclose(adopted, established, atol=1e-12)
            results.append(dict(scenario=scenario,work_half_years=a,norm_half_years=n,
                                first_five_year_closure=closure(gap),gap_2026=gap[1],gap_2030=gap[5],
                                gap_2040=gap[15],gap_2050=gap[25],gap_2100=gap[-1]))
            if (a,n)==(HALF_ROLLOUT,HALF_NORM):
                for i,y in enumerate(YEARS):
                    yearly.append(dict(year=y, scenario=scenario, gap_saved=old_gap[i], gap_transition=gap[i],
                                       gap_reference=gap_ref[i],work_share=adopted[i],established_norm_share=established[i],
                                       demand=vals[i,0],capacity=vals[i,1],debt=vals[i,2],agency=vals[i,3]))
        cohort.cache_clear()
    pd.DataFrame(yearly).to_csv(OUT/"annual_comparison.csv",index=False)
    pd.DataFrame(results).to_csv(OUT/"sensitivity.csv",index=False)
    assert all(digest(ROOT/p)==sha for p,sha in pins.items())
    metadata = dict(origin=FIRST,end=LAST,work_half_years=HALF_ROLLOUT,norm_half_years=HALF_NORM,
                    frozen_input_sha256=pins, instantaneous_control_max_errors=checks,
                    coverage="1 - exp(-ln(2) * (years_since_origin / work_half_years)^2); share of work newly moved since the base state",
                    norm="1 - exp(-ln(2) * cohort_age / norm_half_years); independent consolidation clock, integrated across the year in human stock updates",
                    anchor="D, K and accumulated debt inherited at transfer. Other initial social stocks stay at their archived 2025 starting assumptions in the common regime.",
                    conditional_response="External technology follows calendar time. Valid transfer and organizational maturity grow with experience within each cohort. Only durable agency and regression changes get the extra norm lag, including N+3 adjustments.",
                    scope="Independent cohorts; no cross-cohort spillovers. Common continuation after 2030 uses the saved illustrative saturation. Scenario parameters, coverage and norm half-times are uncalibrated assumptions.",
                    closure="First of five successive annual Gap values <=0 through 2100.")
    (OUT/"verification.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n",encoding="utf8",newline="\n")
    print("Controls: reproduced all saved numeric columns; zero participation reproduces the common path.")
    print(pd.DataFrame(results).query("work_half_years == 5 and norm_half_years == 7").to_string(index=False))


if __name__ == "__main__":
    run()
