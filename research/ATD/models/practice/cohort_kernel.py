"""Cohort variant of the ATD P11F10C simulate and P11F10D extend_with_n3 recurrences.

Scenario coefficients come from the preserved calibration. Each cohort inherits its
entry state. A separate norm clock modulates durable human-stock increments only.
The zero-delay path is checked against every saved numerical field to 2100.
"""
import math
import numpy as np
import pandas as pd


def norm_exposure(age, half_time):
    """Mean fraction consolidated over the cohort's current annual interval."""
    if half_time == 0:
        return 1.0
    if math.isinf(half_time):
        return 0.0
    rate = math.log(2) / half_time
    return 1 + math.exp(-rate * (age - 1)) * math.expm1(-rate) / rate


def simulate(cfg, start, entry_year, end_year, norm_half_time):
    mods = {}
    years = np.arange(entry_year, end_year + 1, dtype=int)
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
    start_cdi=float(mods.get('start_cdi', start['CDI_effective']))
    start_k=float(mods.get('start_k', start['K_effective']))
    start_debt=max(0.0,float(mods.get('start_debt',start['systematization_debt'])))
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
        norm = norm_exposure(i, norm_half_time)
        # External technology follows calendar time; mastery follows time spent in the practice.
        practice_year = 2025 + i
        a['base_CDI'][i]=a['base_CDI'][i-1]+growth_floor+growth_initial*math.exp(-(year-2025)/growth_tau)
        diffusion=1/(1+math.exp(-cfg['diff_speed']*mods.get('diff_speed_mult',1.0)*(year-cfg['diff_center'])))
        if cfg['valid_ceiling']>0:
            valid=min(cfg['valid_ceiling']*mods.get('valid_ceiling_mult',1.0)/(1+math.exp(-cfg['valid_speed']*mods.get('valid_speed_mult',1.0)*(practice_year-cfg['valid_center']))),0.98)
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
        regression = a['human_Nminus1_regression'][i-1] + norm * (regression - a['human_Nminus1_regression'][i-1])
        nminus2_trigger=max((regression-0.74)/0.26,0.0)
        nminus2=float(np.clip(a['human_Nminus2_regression'][i-1]+cfg['nminus2_growth']*mods.get('nminus2_growth_mult',1.0)*(nminus2_trigger*(0.45+eroding)+1.25*n2_eroding)*(1-a['human_Nminus2_regression'][i-1])-cfg['nminus2_recovery']*mods.get('nminus2_recovery_mult',1.0)*(n2_expanding+expanding)*a['human_Nminus2_regression'][i-1],0,1))
        nminus2 = a['human_Nminus2_regression'][i-1] + norm * (nminus2 - a['human_Nminus2_regression'][i-1])
        agency=float(np.clip(a['agency_stock'][i-1]+cfg['agency_learning']*mods.get('learning_mult',1.0)*expanding*(1-a['agency_stock'][i-1])+cfg['n2_agency_learning']*mods.get('n2_learning_mult',1.0)*n2_expanding*(1-a['agency_stock'][i-1])-cfg['agency_loss']*mods.get('agency_loss_mult',1.0)*(eroding+0.22*a['external_dependency'][i-1])*a['agency_stock'][i-1]-cfg['n2_agency_loss']*mods.get('n2_agency_loss_mult',1.0)*n2_eroding*a['agency_stock'][i-1],0,1))
        agency = a['agency_stock'][i-1] + norm * (agency - a['agency_stock'][i-1])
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


def extend_with_n3(base, cfg, reconstruction, norm_half_time):
    mods = {}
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

        norm = norm_exposure(i, norm_half_time)
        previous_agency = arr['Nplus3_agency_adjustment'][i-1]
        agency_adjustment = float(np.clip(previous_agency + norm * (agency_adjustment - previous_agency),
                                          -base_agency, 1.0 - base_agency))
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
        previous_regression = arr['Nplus3_Nminus2_adjustment'][i-1]
        nminus2_adjustment = float(np.clip(previous_regression + norm * (nminus2_adjustment - previous_regression),
                                            -base_nminus2, 1.0 - base_nminus2))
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
