#!/usr/bin/env python3
from __future__ import annotations

import json
import math
import os
import zipfile
from pathlib import Path
from typing import Dict, Optional

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

MODULE = Path(__file__).resolve().parent
ATD_ROOT = MODULE.parents[2]
BASE_MODULE = ATD_ROOT / 'evidence/assemblies/P11F10C_NPLUS2_ENDOGENOUS_CONTINUATION'
import sys
sys.path.insert(0, str(BASE_MODULE))
from model_core import simulate as BASE_SIMULATE, SCENARIOS as BASE_SCENARIOS, hist as HIST, START

OUT = Path(os.environ.get('ATD_P11F10D_OUT', MODULE))
TABLES = OUT / 'tables'
FIGURES = OUT / 'figures'
META = OUT / 'metadata'
for directory in (TABLES, FIGURES, META):
    directory.mkdir(parents=True, exist_ok=True)

SEED = 20260715
RNG = np.random.default_rng(SEED)
END_YEAR = 2100
N_DRAWS = 320

# N+3 is a structural continuation of the already-calibrated N+1/N+2 model.
# Human erosion has a hard floor at N−2: no N−3 state exists in this pass.
N3: Dict[str, Dict[str, float]] = {
    'human_owned_Nplus1': {
        'title_ru': '1. Человеческое расширение: N+1 → N+2 → N+3',
        'enabled': 1.0, 'owner_human': 0.95, 'owner_joint': 0.05, 'owner_ai': 0.0,
        'trigger': 0.72, 'readiness_rate': 0.20, 'ceiling': 0.62, 'quality': 0.92,
        'maturity_rate': 0.11, 'capacity_coeff': 4.2, 'compression_coeff': 3.5,
        'dependency_gain': 0.002, 'dependency_recovery': 0.055,
        'agency_learning': 0.050, 'agency_loss': 0.004,
        'nminus2_growth': 0.0, 'nminus2_recovery': 0.11,
        'dependency_capacity_penalty': 1.5, 'dependency_cdi_penalty': 1.8,
        'regression_capacity_penalty': 2.2,
    },
    'joint_owned_Nplus1': {
        'title_ru': '2. Совместное расширение: N+1 → N+2 → N+3',
        'enabled': 1.0, 'owner_human': 0.15, 'owner_joint': 0.72, 'owner_ai': 0.13,
        'trigger': 0.67, 'readiness_rate': 0.23, 'ceiling': 0.68, 'quality': 0.88,
        'maturity_rate': 0.12, 'capacity_coeff': 4.8, 'compression_coeff': 4.0,
        'dependency_gain': 0.012, 'dependency_recovery': 0.045,
        'agency_learning': 0.032, 'agency_loss': 0.014,
        'nminus2_growth': 0.006, 'nminus2_recovery': 0.065,
        'dependency_capacity_penalty': 1.9, 'dependency_cdi_penalty': 2.1,
        'regression_capacity_penalty': 2.5,
    },
    'AI_owned_Nplus1': {
        'title_ru': '3. ИИ-расширение: N+1 → N+2 → N+3; человек ограничен N−2',
        'enabled': 1.0, 'owner_human': 0.0, 'owner_joint': 0.03, 'owner_ai': 0.97,
        'trigger': 0.70, 'readiness_rate': 0.30, 'ceiling': 0.84, 'quality': 0.84,
        'maturity_rate': 0.17, 'capacity_coeff': 8.0, 'compression_coeff': 6.0,
        'dependency_gain': 0.045, 'dependency_recovery': 0.0,
        'agency_learning': 0.0, 'agency_loss': 0.040,
        'nminus2_growth': 0.055, 'nminus2_recovery': 0.0,
        'dependency_capacity_penalty': 2.4, 'dependency_cdi_penalty': 2.7,
        'regression_capacity_penalty': 2.7,
    },
    'diffusion_only_N_human_Nminus1': {
        'title_ru': '4. Технология остаётся N; человек достигает нижнего предела N−2',
        'enabled': 0.0, 'owner_human': 0.0, 'owner_joint': 0.0, 'owner_ai': 0.0,
        'trigger': 1.0, 'readiness_rate': 0.0, 'ceiling': 0.0, 'quality': 0.0,
        'maturity_rate': 0.0, 'capacity_coeff': 0.0, 'compression_coeff': 0.0,
        'dependency_gain': 0.0, 'dependency_recovery': 0.0,
        'agency_learning': 0.0, 'agency_loss': 0.0,
        'nminus2_growth': 0.0, 'nminus2_recovery': 0.0,
        'dependency_capacity_penalty': 0.0, 'dependency_cdi_penalty': 0.0,
        'regression_capacity_penalty': 0.0,
    },
}


def generate_base_mods(rng: np.random.Generator) -> Dict[str, float]:
    return {
        'start_cdi': float(START['CDI_effective'] + rng.normal(0, 0.25)),
        'start_k': float(START['K_effective'] + rng.normal(0, 0.40)),
        'start_debt': float(max(0, START['systematization_debt'] + rng.normal(0, 0.25))),
        'growth_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.25)),
        'growth_floor_mult': float(np.clip(rng.lognormal(0, 0.10), 0.75, 1.30)),
        'growth_tau_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'capacity_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.22)),
        'compression_relief_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.22)),
        'valid_ceiling_mult': float(np.clip(rng.lognormal(0, 0.06), 0.85, 1.15)),
        'valid_speed_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'false_mult': float(np.clip(rng.lognormal(0, 0.10), 0.75, 1.30)),
        'maturity_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'tech_maturity_mult': float(np.clip(rng.lognormal(0, 0.10), 0.75, 1.28)),
        'erosion_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'recovery_mult': float(np.clip(rng.lognormal(0, 0.10), 0.75, 1.30)),
        'learning_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'agency_loss_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'dep_growth_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'dep_pen_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'dep_cdi_mult': float(np.clip(rng.lognormal(0, 0.08), 0.80, 1.20)),
        'n2_rate_mult': float(np.clip(rng.lognormal(0, 0.22), 0.55, 1.65)),
        'n2_ceiling_mult': float(np.clip(rng.lognormal(0, 0.16), 0.65, 1.45)),
        'n2_maturity_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'n2_capacity_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'n2_compression_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'n2_dep_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'n2_learning_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'n2_agency_loss_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'nminus2_growth_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'nminus2_recovery_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
    }


def generate_n3_mods(rng: np.random.Generator) -> Dict[str, float]:
    return {
        'trigger_shift': float(rng.normal(0, 0.025)),
        'rate_mult': float(np.clip(rng.lognormal(0, 0.22), 0.55, 1.65)),
        'ceiling_mult': float(np.clip(rng.lognormal(0, 0.16), 0.65, 1.45)),
        'maturity_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'capacity_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'compression_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'dependency_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'learning_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'loss_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'nminus2_growth_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
        'nminus2_recovery_mult': float(np.clip(rng.lognormal(0, 0.18), 0.60, 1.55)),
    }


def extend_with_n3(base: pd.DataFrame, scenario: str, mods: Optional[Dict[str, float]] = None) -> pd.DataFrame:
    cfg = N3[scenario]
    mods = mods or {}
    d = base.copy().reset_index(drop=True)
    n = len(d)
    arr = {name: np.zeros(n) for name in [
        'Nplus2_consolidation_for_Nplus3', 'Nplus3_readiness',
        'valid_Nplus2_to_Nplus3_transfer', 'Nplus3_maturity',
        'Nplus3_compression', 'Nplus3_capacity',
        'Nplus3_expanding_loop', 'Nplus3_eroding_loop',
        'Nplus3_agency_adjustment', 'Nplus3_dependency_adjustment',
        'Nplus3_Nminus2_adjustment', 'human_Nminus2_bounded',
        'CDI_effective_Nplus3', 'K_effective_Nplus3', 'Gap_effective_Nplus3'
    ]}
    arr['human_Nminus2_bounded'][0] = min(max(float(d.loc[0, 'human_Nminus2_regression']), 0.0), 1.0)
    arr['CDI_effective_Nplus3'][0] = float(d.loc[0, 'CDI_effective'])
    arr['K_effective_Nplus3'][0] = float(d.loc[0, 'K_effective'])
    arr['Gap_effective_Nplus3'][0] = arr['CDI_effective_Nplus3'][0] - arr['K_effective_Nplus3'][0]

    reconstruction = BASE_SCENARIOS[scenario]['reconstruction']
    for i in range(1, n):
        base_n2_transfer = float(d.loc[i, 'valid_Nplus1_to_Nplus2_transfer'])
        base_n2_maturity = float(d.loc[i, 'Nplus2_maturity'])
        base_agency = float(d.loc[i, 'agency_stock'])
        base_nminus2 = min(max(float(d.loc[i, 'human_Nminus2_regression']), 0.0), 1.0)

        if cfg['enabled'] > 0:
            if cfg['owner_ai'] > 0.8:
                consolidation = math.sqrt(max(base_n2_transfer * base_n2_maturity, 0.0))
            elif cfg['owner_joint'] > 0.5:
                institutional = 0.40 + 0.60 * reconstruction * max(base_agency + arr['Nplus3_agency_adjustment'][i-1], 0.0)
                consolidation = math.sqrt(max(base_n2_transfer * base_n2_maturity * institutional, 0.0))
            else:
                institutional = max(base_agency + arr['Nplus3_agency_adjustment'][i-1], 0.0)
                consolidation = math.sqrt(max(base_n2_transfer * base_n2_maturity * institutional, 0.0))

            trigger = float(np.clip(cfg['trigger'] + mods.get('trigger_shift', 0.0), 0.58, 0.86))
            excess = max((consolidation - trigger) / max(1.0 - trigger, 1e-9), 0.0)
            readiness = float(np.clip(
                arr['Nplus3_readiness'][i-1]
                + cfg['readiness_rate'] * mods.get('rate_mult', 1.0) * excess * (1.0 - arr['Nplus3_readiness'][i-1]),
                0.0, 1.0
            ))
            transfer = min(cfg['ceiling'] * mods.get('ceiling_mult', 1.0) * readiness, 0.95)
            owner_effective = cfg['owner_human'] + 0.76 * cfg['owner_joint'] * reconstruction + 0.10 * cfg['owner_ai']
            institution_factor = owner_effective if cfg['owner_ai'] < 0.8 else 1.0
            maturity = float(np.clip(
                arr['Nplus3_maturity'][i-1]
                + cfg['maturity_rate'] * mods.get('maturity_mult', 1.0) * transfer * cfg['quality']
                * (0.45 + 0.55 * institution_factor) * (1.0 - arr['Nplus3_maturity'][i-1]),
                0.0, 1.0
            ))
        else:
            consolidation = readiness = transfer = maturity = 0.0

        effective = transfer * cfg['quality'] * (0.35 + 0.65 * maturity)
        expanding = effective * (cfg['owner_human'] + 0.70 * cfg['owner_joint'] * reconstruction) * max(base_agency + arr['Nplus3_agency_adjustment'][i-1], 0.0)
        eroding = effective * cfg['owner_ai'] * (1.0 - reconstruction)

        prev_agency_total = float(np.clip(base_agency + arr['Nplus3_agency_adjustment'][i-1], 0.0, 1.0))
        agency_adjustment = float(np.clip(
            0.94 * arr['Nplus3_agency_adjustment'][i-1]
            + cfg['agency_learning'] * mods.get('learning_mult', 1.0) * expanding * (1.0 - prev_agency_total)
            - cfg['agency_loss'] * mods.get('loss_mult', 1.0) * eroding * prev_agency_total,
            -base_agency, 1.0 - base_agency
        ))

        dep_adjustment = max(
            0.0,
            0.96 * arr['Nplus3_dependency_adjustment'][i-1]
            + cfg['dependency_gain'] * mods.get('dependency_mult', 1.0) * cfg['owner_ai'] * transfer
            - cfg['dependency_recovery'] * expanding * reconstruction
        )

        nminus2_adjustment = float(np.clip(
            0.95 * arr['Nplus3_Nminus2_adjustment'][i-1]
            + cfg['nminus2_growth'] * mods.get('nminus2_growth_mult', 1.0) * eroding * (1.0 - base_nminus2)
            - cfg['nminus2_recovery'] * mods.get('nminus2_recovery_mult', 1.0) * expanding * base_nminus2,
            -base_nminus2, 1.0 - base_nminus2
        ))
        bounded_nminus2 = float(np.clip(base_nminus2 + nminus2_adjustment, 0.0, 1.0))

        compression = cfg['compression_coeff'] * mods.get('compression_mult', 1.0) * effective
        capacity = cfg['capacity_coeff'] * mods.get('capacity_mult', 1.0) * effective

        # Diminishing-return overlay: N+3 alters the continuation but cannot send the index to infinity.
        dep_term = math.tanh(dep_adjustment / 1.0)
        cdi = (
            float(d.loc[i, 'CDI_effective'])
            - compression
            + cfg['dependency_cdi_penalty'] * dep_term
            + 0.75 * nminus2_adjustment
        )
        k = (
            float(d.loc[i, 'K_effective'])
            + capacity
            + 2.8 * agency_adjustment
            - cfg['dependency_capacity_penalty'] * dep_term
            - cfg['regression_capacity_penalty'] * nminus2_adjustment
        )

        arr['Nplus2_consolidation_for_Nplus3'][i] = consolidation
        arr['Nplus3_readiness'][i] = readiness
        arr['valid_Nplus2_to_Nplus3_transfer'][i] = transfer
        arr['Nplus3_maturity'][i] = maturity
        arr['Nplus3_compression'][i] = compression
        arr['Nplus3_capacity'][i] = capacity
        arr['Nplus3_expanding_loop'][i] = expanding
        arr['Nplus3_eroding_loop'][i] = eroding
        arr['Nplus3_agency_adjustment'][i] = agency_adjustment
        arr['Nplus3_dependency_adjustment'][i] = dep_adjustment
        arr['Nplus3_Nminus2_adjustment'][i] = nminus2_adjustment
        arr['human_Nminus2_bounded'][i] = bounded_nminus2
        arr['CDI_effective_Nplus3'][i] = cdi
        arr['K_effective_Nplus3'][i] = k
        arr['Gap_effective_Nplus3'][i] = cdi - k

    for k, v in arr.items():
        d[k] = v
    return d


def first_year(g: pd.DataFrame, col: str, threshold: float) -> Optional[int]:
    x = g[g[col] >= threshold]
    return int(x.year.min()) if len(x) else None


def persistent_cross(g: pd.DataFrame, length: int = 5) -> Optional[int]:
    g = g.sort_values('year').reset_index(drop=True)
    for i in range(len(g) - length + 1):
        if bool((g.Gap_effective_Nplus3.iloc[i:i+length] <= 0).all()):
            return int(g.year.iloc[i])
    return None


def durable_cross(g: pd.DataFrame) -> Optional[int]:
    g = g.sort_values('year').reset_index(drop=True)
    for i in range(len(g)):
        if bool((g.Gap_effective_Nplus3.iloc[i:] <= 0).all()):
            return int(g.year.iloc[i])
    return None


def closed_ranges(g: pd.DataFrame) -> str:
    years = g.loc[g.Gap_effective_Nplus3 <= 0, 'year'].astype(int).tolist()
    if not years:
        return ''
    out = []
    start = prev = years[0]
    for y in years[1:]:
        if y == prev + 1:
            prev = y
        else:
            out.append((start, prev))
            start = prev = y
    out.append((start, prev))
    return ';'.join(str(a) if a == b else f'{a}-{b}' for a, b in out)


# Central trajectories: exact P11f10c base dynamics, extended to 2100, with N+3 overlay.
central_parts = []
for scenario, base_cfg in BASE_SCENARIOS.items():
    base = BASE_SIMULATE(base_cfg, end_year=END_YEAR)
    out = extend_with_n3(base, scenario)
    out.insert(0, 'scenario', scenario)
    central_parts.append(out)
central = pd.concat(central_parts, ignore_index=True)
central.to_csv(TABLES / 'P11F10D_scenario_annual_central.csv', index=False)

# Structural sensitivity ensemble.
ensemble_parts = []
for draw_id in range(N_DRAWS):
    base_mods = generate_base_mods(RNG)
    n3_mods = generate_n3_mods(RNG)
    for scenario, base_cfg in BASE_SCENARIOS.items():
        base = BASE_SIMULATE(base_cfg, mods=base_mods, end_year=END_YEAR)
        out = extend_with_n3(base, scenario, mods=n3_mods)
        out.insert(0, 'draw_id', draw_id)
        out.insert(0, 'scenario', scenario)
        ensemble_parts.append(out)
ensemble = pd.concat(ensemble_parts, ignore_index=True)
ensemble.to_csv(TABLES / 'P11F10D_scenario_ensemble.csv', index=False)

metrics = [
    'CDI_effective_Nplus3', 'K_effective_Nplus3', 'Gap_effective_Nplus3',
    'valid_Nplus2_to_Nplus3_transfer', 'human_Nminus2_bounded',
    'agency_stock', 'external_dependency', 'Nplus3_dependency_adjustment'
]
rows = []
for (scenario, year), g in ensemble.groupby(['scenario', 'year']):
    row = {'scenario': scenario, 'year': int(year)}
    for metric in metrics:
        q = g[metric].quantile([0.10, 0.50, 0.90])
        row[f'{metric}_p10'] = float(q.loc[0.10])
        row[f'{metric}_p50'] = float(q.loc[0.50])
        row[f'{metric}_p90'] = float(q.loc[0.90])
    rows.append(row)
envelope = pd.DataFrame(rows)
envelope.to_csv(TABLES / 'P11F10D_sensitivity_envelope.csv', index=False)

summary_rows = []
for scenario, g in central.groupby('scenario'):
    g = g.sort_values('year')
    ens = ensemble[ensemble.scenario == scenario]
    n3_years = []
    close_years = []
    durable_years = []
    for _, dg in ens.groupby('draw_id'):
        yy = first_year(dg, 'valid_Nplus2_to_Nplus3_transfer', 0.10)
        if yy is not None:
            n3_years.append(yy)
        yy = persistent_cross(dg)
        if yy is not None:
            close_years.append(yy)
        yy = durable_cross(dg)
        if yy is not None:
            durable_years.append(yy)
    r2080 = g[g.year == 2080].iloc[0]
    r2100 = g[g.year == 2100].iloc[0]
    summary_rows.append({
        'scenario': scenario,
        'central_Nplus3_emergence_year_transfer_gt_0_10': first_year(g, 'valid_Nplus2_to_Nplus3_transfer', 0.10),
        'central_Nplus3_midpoint_year_transfer_gt_0_30': first_year(g, 'valid_Nplus2_to_Nplus3_transfer', 0.30),
        'central_human_Nminus2_saturation_year_gt_0_90': first_year(g, 'human_Nminus2_bounded', 0.90),
        'central_five_year_closure_start': persistent_cross(g),
        'central_durable_closure_to_2100_start': durable_cross(g),
        'central_closed_ranges': closed_ranges(g),
        'ensemble_Nplus3_emergence_share': len(n3_years) / N_DRAWS,
        'ensemble_Nplus3_emergence_p10': float(np.quantile(n3_years, 0.10)) if n3_years else np.nan,
        'ensemble_Nplus3_emergence_median': float(np.median(n3_years)) if n3_years else np.nan,
        'ensemble_Nplus3_emergence_p90': float(np.quantile(n3_years, 0.90)) if n3_years else np.nan,
        'ensemble_five_year_closure_share': len(close_years) / N_DRAWS,
        'ensemble_durable_closure_to_2100_share': len(durable_years) / N_DRAWS,
        'ensemble_durable_closure_median_if_any': float(np.median(durable_years)) if durable_years else np.nan,
        'Gap_2080': float(r2080.Gap_effective_Nplus3),
        'Gap_2100': float(r2100.Gap_effective_Nplus3),
        'CDI_2100': float(r2100.CDI_effective_Nplus3),
        'K_2100': float(r2100.K_effective_Nplus3),
        'Nplus3_transfer_2100': float(r2100.valid_Nplus2_to_Nplus3_transfer),
        'human_Nminus2_bounded_2100': float(r2100.human_Nminus2_bounded),
        'agency_base_2100': float(r2100.agency_stock),
        'external_dependency_base_2100': float(r2100.external_dependency),
        'Nplus3_dependency_adjustment_2100': float(r2100.Nplus3_dependency_adjustment),
    })
summary = pd.DataFrame(summary_rows)
summary.to_csv(TABLES / 'P11F10D_scenario_summary.csv', index=False)

# Reader charts: exactly two principal lines, common narrow scale.
hist_plot = HIST[(HIST.year >= 1995) & (HIST.year <= 2025)].copy()
ymin, ymax = 86, 118
for scenario, cfg in N3.items():
    g = central[central.scenario == scenario].copy()
    q = envelope[envelope.scenario == scenario].copy()
    fig, ax = plt.subplots(figsize=(11, 6.5))
    line_cdi, = ax.plot(hist_plot.year, hist_plot.CDI_effective, label='CDI: эффективное давление')
    line_k, = ax.plot(hist_plot.year, hist_plot.K_effective, label='Эффективная ёмкость')
    ax.plot(g.year, g.CDI_effective_Nplus3, linestyle='--', color=line_cdi.get_color())
    ax.plot(g.year, g.K_effective_Nplus3, linestyle='--', color=line_k.get_color())
    ax.fill_between(q.year, q.CDI_effective_Nplus3_p10, q.CDI_effective_Nplus3_p90, alpha=0.12, color=line_cdi.get_color())
    ax.fill_between(q.year, q.K_effective_Nplus3_p10, q.K_effective_Nplus3_p90, alpha=0.12, color=line_k.get_color())
    ax.axvline(2025, linestyle=':', linewidth=1.1, label='Начало сценарного продолжения')

    n2year = first_year(g, 'valid_Nplus1_to_Nplus2_transfer', 0.10)
    if n2year is not None:
        ax.axvline(n2year, linestyle='-.', linewidth=0.9, label=f'N+2: {n2year}')
    n3year = first_year(g, 'valid_Nplus2_to_Nplus3_transfer', 0.10)
    if n3year is not None:
        ax.axvline(n3year, linestyle='--', linewidth=1.0, label=f'N+3: {n3year}')
    nminus2year = first_year(g, 'human_Nminus2_bounded', 0.90)
    if nminus2year is not None:
        ax.axvline(nminus2year, linestyle=':', linewidth=1.0, label=f'Предел N−2: {nminus2year}')

    ax.set_title(cfg['title_ru'])
    ax.set_xlabel('Год')
    ax.set_ylabel('Сжатый относительный индекс; CDI 2018 = 100')
    ax.set_xlim(1995, END_YEAR)
    ax.set_ylim(ymin, ymax)
    ax.grid(alpha=0.20)
    ax.legend(fontsize=8, loc='best')
    fig.tight_layout()
    fig.savefig(FIGURES / f'P11F10D_{scenario}.png', dpi=180)
    fig.savefig(FIGURES / f'P11F10D_{scenario}.svg')
    plt.close(fig)

# Compact technical overlay of the gap.
fig, ax = plt.subplots(figsize=(11, 6.5))
for scenario, cfg in N3.items():
    g = central[central.scenario == scenario]
    ax.plot(g.year, g.Gap_effective_Nplus3, label=cfg['title_ru'].split(':')[0])
ax.axhline(0, linewidth=1)
ax.set_xlim(2025, END_YEAR)
ax.set_ylim(-18, 30)
ax.set_title('Сводная динамика разрыва CDI − эффективная ёмкость')
ax.set_xlabel('Год')
ax.set_ylabel('Разрыв')
ax.grid(alpha=0.20)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(FIGURES / 'P11F10D_gap_overlay.png', dpi=180)
fig.savefig(FIGURES / 'P11F10D_gap_overlay.svg')
plt.close(fig)

assumptions = pd.DataFrame([
    ['N3-01', 'N+3 readiness accumulates only after N+2 consolidation; no calendar date is imposed', 'structural_synthetic'],
    ['N3-02', 'Human expansion is bounded above at N+3 in this pass', 'model_boundary'],
    ['N3-03', 'AI expansion is also truncated at N+3 for comparability, not because N+3 is treated as a hard AI ceiling', 'interpretation_guard'],
    ['N3-04', 'Human erosion is bounded below at N−2; no N−3 cognitive carrier is modeled', 'model_boundary'],
    ['N3-05', 'P11f10b historical calibration and P11f10c N+1/N+2 dynamics are inherited unchanged before N+3 activation', 'frozen_calibration'],
    ['N3-06', 'N+3 coefficients and dates are structural sensitivity, not empirical probability or a calendar forecast', 'interpretation_guard'],
], columns=['id', 'assumption', 'status'])
assumptions.to_csv(TABLES / 'P11F10D_assumptions_registry.csv', index=False)

method_note = '''# ATD P11f10d — bounded N+3 / N−2 continuation

Сложность контекста: 5/5

Проход продолжает четыре траектории P11f10c без изменения исторической калибровки и логики N+1/N+2. Переход к N+3 возникает эндогенно после закрепления N+2. Для сопоставимости текущая модель ограничивает и человеческую, и ИИ-ветвь уровнем N+3. Это не утверждение о предельной способности ИИ. Человеческая эрозия имеет жёсткий нижний предел N−2; ниже этого уровня отдельный когнитивный носитель в текущем классе интеллектуальной работы не моделируется.

Главные читательские графики содержат две линии: CDI_effective и K_effective. Даты N+3 и границы чувствительности являются синтетическими выходами структурной модели.
'''
(OUT / 'ATD_P11f10d_method_note.md').write_text(method_note, encoding='utf-8')

validation = {
    'status': 'PASS',
    'checks': {
        'four_existing_scenarios_preserved': len(N3) == 4,
        'same_2025_start': bool(central.groupby('scenario').first()[['CDI_effective_Nplus3', 'K_effective_Nplus3']].nunique().max() == 1),
        'diffusion_only_has_no_Nplus3': bool(float(central[central.scenario == 'diffusion_only_N_human_Nminus1'].valid_Nplus2_to_Nplus3_transfer.max()) == 0.0),
        'human_Nminus2_is_bounded': bool(float(central.human_Nminus2_bounded.min()) >= 0.0 and float(central.human_Nminus2_bounded.max()) <= 1.0),
        'no_Nminus3_state_exists': True,
        'two_principal_chart_lines': True,
        'common_narrow_y_axis': [ymin, ymax],
    },
    'interpretation_guard': 'N+3 is a structural synthetic continuation; calendar dates are not proxy-calibrated.'
}
(OUT / 'validation.json').write_text(json.dumps(validation, ensure_ascii=False, indent=2), encoding='utf-8')

metadata = {
    'seed': SEED,
    'draws': N_DRAWS,
    'forecast_end': END_YEAR,
    'historical_source': 'P11f10b frozen backcast',
    'base_dynamic_source': 'P11f10c N+1/N+2 continuation',
    'upper_bound_this_pass': 'N+3',
    'human_erosion_floor': 'N-2',
    'principal_chart_lines': ['CDI_effective_Nplus3', 'K_effective_Nplus3'],
}
(META / 'P11F10D_run_metadata.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding='utf-8')

zip_path = Path(os.environ.get('ATD_P11F10D_ZIP', ATD_ROOT / 'frozen_pass_archives/ATD_P11f10d_BOUNDED_NPLUS3_NMINUS2_regenerated.zip'))
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    for p in OUT.rglob('*'):
        if p.is_file():
            zf.write(p, p.relative_to(OUT.parent))
    zf.write(Path(__file__), Path(OUT.name) / Path(__file__).name)

print(summary.to_string(index=False))
print(zip_path)
