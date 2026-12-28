import numpy as np
import pandas as pd
from pathlib import Path

def generate():
    rng = np.random.default_rng(42)
    n = 10000
    hours = np.arange(24)
    weights = 0.5 + np.exp(-((hours-16)/6)**2)
    hour = rng.choice(hours,n,p=weights/weights.sum())
    day = rng.integers(0,90,n)
    arrival = pd.Timestamp('2026-01-01') + pd.to_timedelta(day,unit='D') + pd.to_timedelta(hour,unit='h') + pd.to_timedelta(rng.integers(0,60,n),unit='m')
    acuity = rng.choice([1,2,3,4,5],n,p=[.03,.17,.45,.28,.07])
    ambulance = rng.random(n) < np.array([.85,.55,.2,.07,.03])[acuity-1]
    busy = np.exp(-((hour-16)/5)**2)
    initial = np.maximum(1,np.round(rng.gamma(2,2,n)+acuity*1.5)).astype(int)
    wait = initial + np.round(rng.gamma(2,8,n)+busy*35+(acuity-1)*8).astype(int)
    admitted = rng.random(n) < np.array([.75,.45,.22,.06,.02])[acuity-1]
    treatment = np.round(rng.gamma(3,25,n)+(6-acuity)*18+admitted*100+busy*35).astype(int)
    los = wait+treatment
    df = pd.DataFrame({'encounter_id':[f'ED{i:05d}' for i in range(1,n+1)],'arrival_timestamp':arrival,'arrival_date':arrival.date,'day_of_week':arrival.day_name(),'arrival_hour':hour,'triage_acuity':acuity,'arrival_mode':np.where(ambulance,'Ambulance','Walk-in'),'initial_assessment_timestamp':arrival+pd.to_timedelta(initial,unit='m'),'provider_assessment_timestamp':arrival+pd.to_timedelta(wait,unit='m'),'departure_timestamp':arrival+pd.to_timedelta(los,unit='m'),'disposition':np.where(admitted,'Admitted','Discharged'),'waiting_time_minutes':wait,'length_of_stay_minutes':los,'prolonged_stay':(los>240).astype(int)})
    assert df.encounter_id.is_unique and not df.isna().any().any()
    assert (df.initial_assessment_timestamp>=df.arrival_timestamp).all() and (df.provider_assessment_timestamp>=df.initial_assessment_timestamp).all() and (df.departure_timestamp>=df.provider_assessment_timestamp).all()
    assert ((df.departure_timestamp-df.arrival_timestamp).dt.total_seconds()/60==los).all()
    assert ((df.provider_assessment_timestamp-df.arrival_timestamp).dt.total_seconds()/60==wait).all()
    return df

if __name__=='__main__':
    df=generate()
    data_dir = Path(__file__).resolve().parent.parent / '01_Data'
    data_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(data_dir / 'ed_encounters.csv', index=False)
    print(df[['waiting_time_minutes','length_of_stay_minutes','prolonged_stay']].describe())
