#!/usr/bin/env python3
from __future__ import annotations

import json, math, os, shutil, zipfile
from pathlib import Path
from typing import Dict, Optional

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

MODULE = Path(__file__).resolve().parent
ATD_ROOT = MODULE.parents[2]
INPUT_TABLES = Path(os.environ.get('ATD_P11F10B_TABLES', ATD_ROOT / 'evidence/assemblies/P11F10B_RETROSPECTIVE_PROXY_CALIBRATION_DUAL_LOOP/outputs/tables'))
OUT = Path(os.environ.get('ATD_P11F10C_OUT', MODULE))
TABLES = OUT / 'tables'
FIGURES = OUT / 'figures'
META = OUT / 'metadata'
for d in (TABLES, FIGURES, META):
    d.mkdir(parents=True, exist_ok=True)

SEED = 20260715
RNG = np.random.default_rng(SEED)

hist = pd.read_csv(INPUT_TABLES / 'P11F10B_historical_backcast.csv')
base_central = pd.read_csv(INPUT_TABLES / 'P11F10B_scenario_annual_central.csv')
START = hist.set_index('year').loc[2025]

SCENARIOS: Dict[str, Dict[str, float]] = {
    'human_owned_Nplus1': {
        'title_ru': '1. Человеческое расширение: N+1 → N+2',
        'diff_center': 2030, 'diff_speed': 0.28, 'valid_ceiling': 0.84, 'valid_center': 2034, 'valid_speed': 0.18,
        'false_ceiling': 0.10, 'quality': 0.92, 'human_ownership': 0.78, 'joint_ownership': 0.18, 'ai_ownership': 0.04,
        'reconstruction': 0.88, 'local_ceiling': 0.42, 'dep_gain': 0.020, 'agency_learning': 0.14,
        'agency_loss': 0.035, 'erosion_gain': 0.09, 'recovery_gain': 0.075, 'agency_capacity_weight': 1.0,
        'regression_capacity_weight': 1.0, 'dependency_capacity_penalty': 2.0, 'dependency_cdi_penalty': 2.5,
        'technical_capacity_mult': 1.0, 'compression_mult': 1.0,
        'n2_enabled': 1.0, 'n2_owner_human': 1.0, 'n2_owner_joint': 0.0, 'n2_owner_ai': 0.0,
        'n2_trigger': 0.70, 'n2_readiness_rate': 0.30, 'n2_ceiling': 0.72, 'n2_quality': 0.92,
        'n2_maturity_rate': 0.16, 'n2_capacity_coeff': 6.0, 'n2_compression_coeff': 5.0,
        'n2_dependency_gain': 0.005, 'n2_agency_learning': 0.10, 'n2_agency_loss': 0.01,
        'nminus2_growth': 0.015, 'nminus2_recovery': 0.10, 'nminus2_capacity_penalty': 3.0,
    },
    'joint_owned_Nplus1': {
        'title_ru': '2. Совместное расширение: N+1 → N+2',
        'diff_center': 2029, 'diff_speed': 0.32, 'valid_ceiling': 0.88, 'valid_center': 2032, 'valid_speed': 0.22,
        'false_ceiling': 0.16, 'quality': 0.88, 'human_ownership': 0.30, 'joint_ownership': 0.55, 'ai_ownership': 0.15,
        'reconstruction': 0.78, 'local_ceiling': 0.58, 'dep_gain': 0.035, 'agency_learning': 0.10,
        'agency_loss': 0.055, 'erosion_gain': 0.10, 'recovery_gain': 0.055, 'agency_capacity_weight': 0.75,
        'regression_capacity_weight': 0.80, 'dependency_capacity_penalty': 2.3, 'dependency_cdi_penalty': 2.7,
        'technical_capacity_mult': 1.0, 'compression_mult': 1.0,
        'n2_enabled': 1.0, 'n2_owner_human': 0.20, 'n2_owner_joint': 0.65, 'n2_owner_ai': 0.15,
        'n2_trigger': 0.70, 'n2_readiness_rate': 0.32, 'n2_ceiling': 0.76, 'n2_quality': 0.88,
        'n2_maturity_rate': 0.15, 'n2_capacity_coeff': 6.5, 'n2_compression_coeff': 5.5,
        'n2_dependency_gain': 0.018, 'n2_agency_learning': 0.06, 'n2_agency_loss': 0.025,
        'nminus2_growth': 0.025, 'nminus2_recovery': 0.065, 'nminus2_capacity_penalty': 3.2,
    },
    'AI_owned_Nplus1': {
        'title_ru': '3. ИИ-расширение: N+1 → N+2; человек N−1 → N−2',
        'diff_center': 2028, 'diff_speed': 0.36, 'valid_ceiling': 0.93, 'valid_center': 2030, 'valid_speed': 0.28,
        'false_ceiling': 0.22, 'quality': 0.82, 'human_ownership': 0.06, 'joint_ownership': 0.12, 'ai_ownership': 0.82,
        'reconstruction': 0.32, 'local_ceiling': 0.72, 'dep_gain': 0.045, 'agency_learning': 0.025,
        'agency_loss': 0.09, 'erosion_gain': 0.12, 'recovery_gain': 0.018, 'agency_capacity_weight': 0.18,
        'regression_capacity_weight': 0.30, 'dependency_capacity_penalty': 3.8, 'dependency_cdi_penalty': 3.8,
        'technical_capacity_mult': 1.20, 'compression_mult': 1.10,
        'n2_enabled': 1.0, 'n2_owner_human': 0.0, 'n2_owner_joint': 0.05, 'n2_owner_ai': 0.95,
        'n2_trigger': 0.69, 'n2_readiness_rate': 0.38, 'n2_ceiling': 0.86, 'n2_quality': 0.84,
        'n2_maturity_rate': 0.20, 'n2_capacity_coeff': 10.0, 'n2_compression_coeff': 7.5,
        'n2_dependency_gain': 0.055, 'n2_agency_learning': 0.0, 'n2_agency_loss': 0.075,
        'nminus2_growth': 0.11, 'nminus2_recovery': 0.005, 'nminus2_capacity_penalty': 4.2,
    },
    'diffusion_only_N_human_Nminus1': {
        'title_ru': '4. Технология остаётся N; человек N−1 → N−2',
        'diff_center': 2028, 'diff_speed': 0.38, 'valid_ceiling': 0.0, 'valid_center': 2030, 'valid_speed': 0.20,
        'false_ceiling': 0.42, 'quality': 0.65, 'human_ownership': 0.0, 'joint_ownership': 0.0, 'ai_ownership': 1.0,
        'reconstruction': 0.10, 'local_ceiling': 0.88, 'dep_gain': 0.085, 'agency_learning': 0.0,
        'agency_loss': 0.11, 'erosion_gain': 0.14, 'recovery_gain': 0.005, 'agency_capacity_weight': 0.50,
        'regression_capacity_weight': 0.80, 'dependency_capacity_penalty': 2.5, 'dependency_cdi_penalty': 3.0,
        'technical_capacity_mult': 1.0, 'compression_mult': 1.0,
        'n2_enabled': 0.0, 'n2_owner_human': 0.0, 'n2_owner_joint': 0.0, 'n2_owner_ai': 0.0,
        'n2_trigger': 1.0, 'n2_readiness_rate': 0.0, 'n2_ceiling': 0.0, 'n2_quality': 0.0,
        'n2_maturity_rate': 0.0, 'n2_capacity_coeff': 0.0, 'n2_compression_coeff': 0.0,
        'n2_dependency_gain': 0.0, 'n2_agency_learning': 0.0, 'n2_agency_loss': 0.0,
        'nminus2_growth': 0.13, 'nminus2_recovery': 0.0, 'nminus2_capacity_penalty': 4.5,
    },
}


def simulate(cfg: Dict[str, float], mods: Optional[Dict[str, float]] = None, end_year: int = 2080) -> pd.DataFrame:
    mods = mods or {}
    years = np.arange(2025, end_year + 1, dtype=int)
    n = len(years)
    names = [
        'base_CDI','CDI_effective','K_effective','technology_diffusion','valid_N_to_Nplus1_transfer',
        'reuse_without_assimilation','orchestration_maturity','technical_Nplus1_maturity','agency_stock',
        'human_Nminus1_regression','human_Nminus2_regression','systematization_debt','external_dependency',
        'Gap_effective','orchestration_compression','local_N_relief','expanding_loop_strength','eroding_loop_strength',
        'Nplus1_consolidation','Nplus2_readiness','valid_Nplus1_to_Nplus2_transfer','Nplus2_maturity',
        'Nplus2_compression','Nplus2_capacity','Nplus2_expanding_loop','Nplus2_eroding_loop'
    ]
    a={k:np.zeros(n) for k in names}
    start_cdi=float(mods.get('start_cdi', START['CDI_effective']))
    start_k=float(mods.get('start_k', START['K_effective']))
    start_debt=max(0.0,float(mods.get('start_debt',START['systematization_debt'])))
    a['base_CDI'][0]=start_cdi; a['CDI_effective'][0]=start_cdi; a['K_effective'][0]=start_k
    a['technology_diffusion'][0]=0.18; a['valid_N_to_Nplus1_transfer'][0]=0.01 if cfg['valid_ceiling']>0 else 0.0
    a['reuse_without_assimilation'][0]=0.10; a['orchestration_maturity'][0]=0.02; a['technical_Nplus1_maturity'][0]=0.03
    a['agency_stock'][0]=0.72; a['human_Nminus1_regression'][0]=0.55; a['human_Nminus2_regression'][0]=0.02
    a['systematization_debt'][0]=start_debt; a['external_dependency'][0]=0.10; a['Gap_effective'][0]=start_cdi-start_k

    ownership_effective=(cfg['human_ownership']+0.78*cfg['joint_ownership']*cfg['reconstruction']+0.08*cfg['ai_ownership']*cfg['reconstruction'])
    growth_initial=0.23*mods.get('growth_mult',1.0); growth_floor=0.09*mods.get('growth_floor_mult',1.0); growth_tau=18.0*mods.get('growth_tau_mult',1.0)
    capacity_coeff=10.5*mods.get('capacity_mult',1.0); compression_coeff=9.2*mods.get('compression_relief_mult',1.0)

    for i in range(1,n):
        year=int(years[i])
        a['base_CDI'][i]=a['base_CDI'][i-1]+growth_floor+growth_initial*math.exp(-(year-2025)/growth_tau)
        diffusion=1/(1+math.exp(-cfg['diff_speed']*mods.get('diff_speed_mult',1.0)*(year-cfg['diff_center'])))
        if cfg['valid_ceiling']>0:
            valid=min(cfg['valid_ceiling']*mods.get('valid_ceiling_mult',1.0)/(1+math.exp(-cfg['valid_speed']*mods.get('valid_speed_mult',1.0)*(year-cfg['valid_center']))),0.98)
        else: valid=0.0
        false_reuse=cfg['false_ceiling']*mods.get('false_mult',1.0)*diffusion*(1-0.45*cfg['reconstruction'])
        maturity=float(np.clip(a['orchestration_maturity'][i-1]+0.15*mods.get('maturity_mult',1.0)*valid*cfg['quality']*ownership_effective*(1-a['orchestration_maturity'][i-1])-0.04*false_reuse*a['orchestration_maturity'][i-1],0,1))
        tech_maturity=float(np.clip(a['technical_Nplus1_maturity'][i-1]+0.19*mods.get('tech_maturity_mult',1.0)*valid*cfg['quality']*diffusion*(1-a['technical_Nplus1_maturity'][i-1])-0.025*false_reuse*a['technical_Nplus1_maturity'][i-1],0,1))
        effective_valid=valid*cfg['quality']*(0.30+0.70*maturity)
        expanding=effective_valid*ownership_effective*cfg['reconstruction']*a['agency_stock'][i-1]
        eroding=float(np.clip(false_reuse*(1-ownership_effective)+0.055*cfg['ai_ownership']*valid+0.018*max(a['Gap_effective'][i-1],0),0,1.5))

        # Endogenous N+2 gate: begins only after N+1 is technically and institutionally consolidated.
        if cfg['n2_enabled']>0:
            if cfg['n2_owner_ai']>0.8:
                consolidation=math.sqrt(max(tech_maturity*valid,0.0))
            elif cfg['n2_owner_joint']>0.5:
                institutional=max(maturity,0.75*cfg['reconstruction']*a['agency_stock'][i-1])
                consolidation=math.sqrt(max(tech_maturity*institutional,0.0))
            else:
                institutional=maturity*a['agency_stock'][i-1]
                consolidation=math.sqrt(max(tech_maturity*institutional,0.0))
            excess=max((consolidation-cfg['n2_trigger'])/max(1-cfg['n2_trigger'],1e-9),0.0)
            readiness=float(np.clip(a['Nplus2_readiness'][i-1]+cfg['n2_readiness_rate']*mods.get('n2_rate_mult',1.0)*excess*(1-a['Nplus2_readiness'][i-1]),0,1))
            n2_transfer=min(cfg['n2_ceiling']*mods.get('n2_ceiling_mult',1.0)*readiness,0.95)
            n2_owner_effective=cfg['n2_owner_human']+0.78*cfg['n2_owner_joint']*cfg['reconstruction']+0.10*cfg['n2_owner_ai']
            n2_maturity=float(np.clip(a['Nplus2_maturity'][i-1]+cfg['n2_maturity_rate']*mods.get('n2_maturity_mult',1.0)*n2_transfer*cfg['n2_quality']*(0.45+0.55*(n2_owner_effective if cfg['n2_owner_ai']<0.8 else 1.0))*(1-a['Nplus2_maturity'][i-1])-0.02*false_reuse*a['Nplus2_maturity'][i-1],0,1))
        else:
            consolidation=0.0; readiness=0.0; n2_transfer=0.0; n2_maturity=0.0
        n2_effective=n2_transfer*cfg['n2_quality']*(0.35+0.65*n2_maturity)
        n2_expanding=n2_effective*(cfg['n2_owner_human']+0.70*cfg['n2_owner_joint']*cfg['reconstruction'])*a['agency_stock'][i-1]
        n2_eroding=n2_effective*cfg['n2_owner_ai']*(1-cfg['reconstruction'])

        regression=float(np.clip(a['human_Nminus1_regression'][i-1]+cfg['erosion_gain']*mods.get('erosion_mult',1.0)*(eroding+0.35*n2_eroding)*(1-a['human_Nminus1_regression'][i-1])-cfg['recovery_gain']*mods.get('recovery_mult',1.0)*(expanding+0.65*n2_expanding)*a['human_Nminus1_regression'][i-1],0,1.5))
        nminus2_trigger=max((regression-0.74)/0.26,0.0)
        nminus2=float(np.clip(a['human_Nminus2_regression'][i-1]+cfg['nminus2_growth']*mods.get('nminus2_growth_mult',1.0)*(nminus2_trigger*(0.45+eroding)+1.25*n2_eroding)*(1-a['human_Nminus2_regression'][i-1])-cfg['nminus2_recovery']*mods.get('nminus2_recovery_mult',1.0)*(n2_expanding+expanding)*a['human_Nminus2_regression'][i-1],0,1))
        agency=float(np.clip(a['agency_stock'][i-1]+cfg['agency_learning']*mods.get('learning_mult',1.0)*expanding*(1-a['agency_stock'][i-1])+cfg['n2_agency_learning']*mods.get('n2_learning_mult',1.0)*n2_expanding*(1-a['agency_stock'][i-1])-cfg['agency_loss']*mods.get('agency_loss_mult',1.0)*(eroding+0.22*a['external_dependency'][i-1])*a['agency_stock'][i-1]-cfg['n2_agency_loss']*mods.get('n2_agency_loss_mult',1.0)*n2_eroding*a['agency_stock'][i-1],0,1))
        debt=max(0.0,0.91*a['systematization_debt'][i-1]+0.08*max(a['Gap_effective'][i-1],0)+0.35*false_reuse-0.95*expanding-1.15*n2_expanding-0.55*n2_effective)
        dependency=max(0.0,0.95*a['external_dependency'][i-1]+cfg['dep_gain']*mods.get('dep_growth_mult',1.0)*(cfg['ai_ownership']*valid+0.55*false_reuse*diffusion)+cfg['n2_dependency_gain']*mods.get('n2_dep_mult',1.0)*cfg['n2_owner_ai']*n2_transfer-0.07*expanding*cfg['reconstruction']-0.08*n2_expanding*cfg['reconstruction'])
        local_relief=cfg['local_ceiling']*diffusion
        rebound=0.35*local_relief+0.45*valid*diffusion+0.25*n2_transfer*diffusion
        compression=effective_valid*(0.75+0.25*cfg['quality'])*cfg['compression_mult']*mods.get('comp_mult',1.0)
        n2_compression=cfg['n2_compression_coeff']*mods.get('n2_compression_mult',1.0)*n2_effective
        cdi_effective=(a['base_CDI'][i]+2.2*math.tanh((debt-start_debt)/4.0)+cfg['dependency_cdi_penalty']*mods.get('dep_cdi_mult',1.0)*math.tanh((dependency-0.10)/1.2)+0.8*rebound-compression_coeff*compression-n2_compression+0.9*nminus2)
        nplus_capacity=capacity_coeff*effective_valid*cfg['technical_capacity_mult']*mods.get('tech_mult',1.0)
        n2_capacity=cfg['n2_capacity_coeff']*mods.get('n2_capacity_mult',1.0)*n2_effective
        k_effective=(start_k+1.1*local_relief+nplus_capacity+n2_capacity+cfg['agency_capacity_weight']*3.5*(agency-0.72)-cfg['regression_capacity_weight']*3.8*(regression-0.55)-cfg['nminus2_capacity_penalty']*nminus2-cfg['dependency_capacity_penalty']*mods.get('dep_pen_mult',1.0)*math.tanh((dependency-0.10)/1.2))

        vals={
            'technology_diffusion':diffusion,'valid_N_to_Nplus1_transfer':valid,'reuse_without_assimilation':false_reuse,
            'orchestration_maturity':maturity,'technical_Nplus1_maturity':tech_maturity,'agency_stock':agency,
            'human_Nminus1_regression':regression,'human_Nminus2_regression':nminus2,'systematization_debt':debt,
            'external_dependency':dependency,'Gap_effective':cdi_effective-k_effective,'orchestration_compression':compression,
            'local_N_relief':local_relief,'expanding_loop_strength':expanding,'eroding_loop_strength':eroding,
            'Nplus1_consolidation':consolidation,'Nplus2_readiness':readiness,'valid_Nplus1_to_Nplus2_transfer':n2_transfer,
            'Nplus2_maturity':n2_maturity,'Nplus2_compression':n2_compression,'Nplus2_capacity':n2_capacity,
            'Nplus2_expanding_loop':n2_expanding,'Nplus2_eroding_loop':n2_eroding,'CDI_effective':cdi_effective,'K_effective':k_effective,
        }
        for k,v in vals.items(): a[k][i]=v
    out=pd.DataFrame({'year':years})
    for k in names: out[k]=a[k]
    return out

