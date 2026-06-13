import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

# Config
START_DATE = datetime(2024, 1, 1)
END_DATE   = datetime(2024, 12, 31)
SHIFTS     = ['Shift 1', 'Shift 2']
LINES      = [f'Line {i}' for i in range(1, 6)]
DEFECT_TYPES = ['Crack', 'Discoloration', 'Warping', 'Surface Defect', 'Size Deviation']
DOWNTIME_CAUSES = ['Machine Breakdown', 'Material Shortage', 'Setup/Changeover', 'Planned Maintenance', 'Operator Issue']

# Simulate improvement after intervention (Oct 2024)
def get_period_params(date):
    if date < datetime(2024, 10, 1):
        return dict(
            output_mean=1200, output_std=80,
            defect_rate_mean=0.17, defect_rate_std=0.03,
            downtime_mean=45, downtime_std=15,
            availability=0.82
        )
    else:
        return dict(
            output_mean=1450, output_std=70,
            defect_rate_mean=0.11, defect_rate_std=0.02,
            downtime_mean=38, downtime_std=12,
            availability=0.88
        )

records = []
current = START_DATE
while current <= END_DATE:
    for shift in SHIFTS:
        for line in LINES:
            params = get_period_params(current)

            planned_time    = 480  # minutes per shift
            downtime        = max(0, int(np.random.normal(params['downtime_mean'], params['downtime_std'])))
            operating_time  = planned_time - downtime
            availability    = round(operating_time / planned_time, 4)

            ideal_cycle_time = 0.38  # min per unit
            output           = max(0, int(np.random.normal(params['output_mean'], params['output_std'])))
            performance      = round(min((output * ideal_cycle_time) / operating_time, 1.0), 4) if operating_time > 0 else 0

            defect_rate = max(0, min(np.random.normal(params['defect_rate_mean'], params['defect_rate_std']), 0.5))
            good_units  = int(output * (1 - defect_rate))
            quality     = round(good_units / output, 4) if output > 0 else 0

            oee = round(availability * performance * quality, 4)

            downtime_cause = np.random.choice(DOWNTIME_CAUSES) if downtime > 10 else 'None'
            defect_type    = np.random.choice(DEFECT_TYPES)

            records.append({
                'date':            current.strftime('%Y-%m-%d'),
                'shift':           shift,
                'line':            line,
                'planned_time':    planned_time,
                'downtime_min':    downtime,
                'operating_time':  operating_time,
                'output':          output,
                'good_units':      good_units,
                'defect_count':    output - good_units,
                'defect_rate':     round(defect_rate, 4),
                'defect_type':     defect_type,
                'downtime_cause':  downtime_cause,
                'availability':    availability,
                'performance':     performance,
                'quality':         quality,
                'oee':             oee,
            })
    current += timedelta(days=1)

df = pd.DataFrame(records)
os.makedirs('data', exist_ok=True)
df.to_csv('data/manufacturing_data.csv', index=False)
print(f'Generated {len(df)} records')
print(df.head())
