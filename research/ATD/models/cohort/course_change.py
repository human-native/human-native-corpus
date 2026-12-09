"""Experimental link between formative exposure, average working horizon and continued action."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

import model_inputs as source

OUT = source.ROOT / "output" / "cohort"
OUT.mkdir(parents=True, exist_ok=True)
LOW, HIGH = .75, 4/3
RATIOS = [.25, .5, LOW, 1, HIGH, 2]
REACH = [0, .25, .5, .75, 1]
AGE = pd.read_csv(source.MENTOR/"central_parameters.csv").iloc[0]


def crossing(series, level):
    dates = series.index[series > level]
    return int(dates[0]) if len(dates) else None


def aggregate(pop, rows, post_alpha=True, exponent=1, group_depth=None):
    data = pop.merge(rows[["birth_year","new_norm_exposure","reference_loss"]], on="birth_year",
                     validate="many_to_one", how="left")
    assert not data[["new_norm_exposure","reference_loss"]].isna().any().any()
    exposed = data.new_norm_exposure**exponent
    for group, depth in (group_depth or {}).items():
        exposed = exposed.where(data.group!=group,depth*exposed)
    if not post_alpha:
        exposed = exposed.where(data.birth_year<=2024,0)
    weights = data.population_thousands / data.groupby("year").population_thousands.transform("sum")
    # A greater normalized horizon loss means a lower cohort average, not a label for every member.
    data["weighted_exposure"] = exposed*weights
    work_age = data.age.between(int(AGE.work_entry_age),34)
    mentors = data.age.between(int(AGE.mentor_min_age),int(AGE.work_exit_age))
    carrier = 1-data.reference_loss
    mentor_weights = weights[mentors].groupby(data.year[mentors]).sum()
    stock = (weights[mentors]*carrier[mentors]).groupby(data.year[mentors]).sum()/mentor_weights
    result = pd.DataFrame({"autonomous":data.groupby("year").weighted_exposure.sum(),
                           "mentor_reference":stock,
                           "offset_at_full_reach":data[work_age].groupby("year").weighted_exposure.sum()*stock})
    # Exposure plus compensation for a currently shared task. No carry-over to the junior's next solo task.
    for reach in REACH:
        result[f"joint_{reach:g}"] = result.autonomous-reach*result.offset_at_full_reach
    for group in ["older","Z","Alpha","later"]:
        chosen = data.group==group
        numerator = data.loc[chosen].groupby("year").weighted_exposure.sum()
        total = weights[chosen].groupby(data.year[chosen]).sum()
        result[f"relative_horizon_loss_{group}"] = numerator/total
        result[f"weight_{group}"] = total.reindex(result.index,fill_value=0)
    assert np.allclose(result.joint_0,result.autonomous)
    assert (result.joint_1>=-1e-10).all() and (result.joint_1<=result.autonomous+1e-10).all()
    assert np.allclose(sum(result["weight_"+g]*result["relative_horizon_loss_"+g].fillna(0)
                           for g in ["older","Z","Alpha","later"]), result.autonomous)
    return result


def main():
    pins = json.loads((source.ROOT / "inputs" / "cohort_inputs.json").read_bytes())
    assert all(source.fingerprint(source.ROOT/p)==h for p,h in pins.items())
    pop = pd.read_csv(source.DEM/"raw_data.csv").rename(columns={"official_reference_year":"year"})
    pop=pop[pop.year.between(2010,2050) & pop.age.between(15,64)].copy()
    assert (pop.groupby("year").size()==50).all()
    pop["birth_year"] = pop.year-pop.age
    pop["group"] = pd.cut(pop.birth_year,[-np.inf,1996,2012,2024,np.inf],labels=source.GROUPS)
    all_rows = pd.read_csv(source.EXP/"outputs/cohort_metrics_by_scenario.csv")
    cohort = all_rows[all_rows.scenario_id==source.MAIN]
    central = aggregate(pop,cohort)
    archive = pd.read_csv(source.EXP/"outputs/central_exposure_curve.csv").set_index("year")
    np.testing.assert_allclose(central.autonomous,archive.mean_new_norm_exposure,atol=1e-12,rtol=0)
    central.to_csv(OUT/"course_change_by_year.csv")
    results=[]
    def measure(design, curve):
        for ratio in RATIOS:
            level=1/(1+ratio)
            for reach in REACH:
                no_assist=crossing(curve.autonomous,level)
                shared=crossing(curve[f"joint_{reach:g}"],level)
                assert shared is None or (no_assist is not None and shared>=no_assist)
                results.append(dict(design=design,ratio=ratio,mentor_reach=reach,threshold=level,
                                    autonomous_crossing=no_assist,shared_crossing=shared))
    measure("central",central)
    measure("post_2024_old_regime",aggregate(pop,cohort,post_alpha=False))
    for exponent in (.5,2):
        measure(f"power_{exponent:g}",aggregate(pop,cohort,exponent=exponent))
    # At identical formative exposure, test a smaller mean horizon shift in each named cohort independently.
    for group in ("Z","Alpha"):
        measure(f"smaller_horizon_shift_{group}",aggregate(pop,cohort,group_depth={group:.75}))
    # Original formation schedules and reversible no-permanent-transmission control.
    # R3/R8 change the previous-standard reserve; D3/D8 change exposure itself.
    for name in ["N2015_D3_central_R5","N2015_D8_central_R5","N2015_D5_central_R3","N2015_D5_central_R8"]:
        measure(name,aggregate(pop,all_rows[all_rows.scenario_id==name]))
    sensitivity = pd.DataFrame(results)
    sensitivity.to_csv(OUT/"course_change_sensitivity.csv",index=False)
    early,late = (crossing(central.autonomous,1/(1+r)) for r in (HIGH,LOW))
    out=dict(base=source.MAIN,source_checks="original age-specific reconstruction agrees with archived mean, <= 1e-12",
             majority_autonomous_window=[early,late],autonomous_central=crossing(central.autonomous,.5),
             quality_crossings={str(r):crossing(central[f"joint_{r:g}"],.5) for r in REACH},
             unidentifiable="Absolute probabilities and horizon units are not measured.",
             input_sha256=pins)
    assert all(source.fingerprint(source.ROOT/p)==h for p,h in pins.items())
    (OUT/"course_change_checks.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print({k:v for k,v in out.items() if k!="input_sha256"})
    print(sensitivity.query("mentor_reach==0 and ratio==1")[["design","autonomous_crossing"]].to_string(index=False))


if __name__=="__main__":
    main()
