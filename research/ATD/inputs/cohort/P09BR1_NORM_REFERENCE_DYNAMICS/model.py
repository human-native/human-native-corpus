from pathlib import Path
import pandas as pd
import numpy as np
import itertools

HERE=Path(__file__).resolve().parent

def simulate(raw, cfg, configuration_id='CENTRAL'):
    anchor=int(cfg.get('wpp_anchor_year',2025)); horizon=int(cfg.get('horizon_years',60))
    entry=int(cfg.get('work_entry_age',20)); exit_age=int(cfg.get('work_exit_age',64)); mentor_min=int(cfg.get('mentor_min_age',35)); full_ref=float(cfg.get('full_reference_years',15))
    mid=float(cfg.get('practice_midpoint_relative_year',20)); k=float(cfg.get('practice_diffusion_rate',0.15)); upper=float(cfg.get('practice_upper_bound',0.90))
    beta=float(cfg['institution_rate']); gamma=float(cfg['cultural_rate']); m=float(cfg['mentor_transmission_rate']); fidelity=float(cfg['mentor_fidelity']); eta=float(cfg['substitution_rate'])
    atrophy=float(cfg.get('reference_atrophy_rate',0.018)); recovery=float(cfg.get('substitution_recovery_rate',0.008))
    pop={(int(r.package_year),int(r.age)):float(r.population_thousands) for r in raw.itertuples()}
    cohorts=np.arange(anchor-exit_age-horizon,anchor-entry+horizon+1)
    q={}
    for c in cohorts:
        age=anchor-c
        q[c]=float(np.clip((age-entry)/full_ref,0,1)) if entry<=age<=exit_age else 0.0
    I=C=D=0.0; out=[]
    for t in range(horizon+1):
        y=anchor+t; P=upper/(1+np.exp(-k*(t-mid)))
        active=[]; mentors=[]
        for c in cohorts:
            age=y-c
            if entry<=age<=exit_age:
                wt=pop.get((y,age),0.0); active.append((c,age,wt,q[c]))
                if age>=mentor_min: mentors.append((c,age,wt,q[c]))
        total=sum(v[2] for v in active); mtot=sum(v[2] for v in mentors)
        ref_stock=sum(wt*qq for _,_,wt,qq in active)/total if total else 0.0
        mentor_stock=sum(wt*qq for _,_,wt,qq in mentors)/mtot if mtot else 0.0
        authority=max(0.08,1-0.65*I-0.25*C)
        ref_capacity_abs=ref_stock*(0.35+0.65*authority)
        mentor_signal=mentor_stock*authority*fidelity
        out.append({'configuration_id':configuration_id,'relative_year':t,'demographic_reference_year':y,'practice_diffusion':P,'institutional_formalization':I,'cultural_baseline':C,'reference_stock_abs':ref_stock,'reference_capacity_abs':ref_capacity_abs,'mentor_stock':mentor_stock,'old_norm_authority':authority,'substitution_dependence':D,'population_thousands':total,'data_status':'model_reconstructed'})
        # Only current and past states are used: no future formative years enter the update.
        for c,age,wt,qq in active:
            transmission=m*mentor_signal*(1-qq) if age<=34 else 0.0
            decay=atrophy*D*qq
            q[c]=float(np.clip(qq+transmission-decay,0,1))
        I=float(np.clip(I+beta*P*(1-I),0,0.95))
        C=float(np.clip(C+gamma*(I-C),0,0.95))
        D=float(np.clip(D+eta*P*(1-D)-recovery*ref_capacity_abs*D,0,0.98))
    df=pd.DataFrame(out)
    r0=max(df.reference_capacity_abs.iloc[0],1e-12); s0=max(df.reference_stock_abs.iloc[0],1e-12)
    df['reference_stock']=np.clip(df.reference_stock_abs/s0,0,1)
    df['reference_capacity']=np.clip(df.reference_capacity_abs/r0,0,1)
    df['reference_loss']=1-df.reference_capacity
    df['new_norm_dominance']=0.25*df.practice_diffusion+0.40*df.institutional_formalization+0.35*df.cultural_baseline
    df['lockin_pressure']=(np.maximum(df.cultural_baseline,1e-12)*np.maximum(df.substitution_dependence,1e-12)*np.maximum(df.reference_loss,1e-12))**(1/3)
    df['reversal_cost']=np.clip(0.35*df.reference_loss+0.35*df.substitution_dependence+0.20*df.cultural_baseline+0.10*df.institutional_formalization,0,1)
    return df
