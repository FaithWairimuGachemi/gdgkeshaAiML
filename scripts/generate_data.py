# Regenerates the synthetic datasets. Run from the repo root: python scripts/generate_data.py
# The data is SYNTHETIC (made up) for teaching. It is not a real study of students.
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
n = 400
study = np.clip(rng.normal(12, 5, n), 0, 30).round(1)          # hrs/week
attend = np.clip(rng.normal(75, 15, n), 20, 100).round(0)       # %
prev = np.clip(rng.normal(60, 14, n), 15, 100).round(0)         # previous exam mark
sleep = np.clip(rng.normal(6.5, 1.3, n), 3, 10).round(1)        # hrs/night
phone = np.clip(rng.normal(4.5, 2, n), 0.5, 12).round(1)        # hrs/day
score = (0.07*study + 0.035*attend + 0.04*prev + 0.15*sleep - 0.12*phone
         + rng.normal(0, 0.35, n))
thr = np.median(score) - 0.1
passed = (score > thr).astype(int)
df = pd.DataFrame({"study_hours":study,"attendance_pct":attend,"prev_mark":prev,
                   "sleep_hours":sleep,"phone_hours":phone,"passed":passed})
import os; os.makedirs("data", exist_ok=True)
df.to_csv("data/student_performance.csv", index=False)
m = df.copy()
for c in ["sleep_hours","phone_hours"]:
    idx = rng.choice(n, 20, replace=False); m.loc[idx, c] = np.nan
m.to_csv("data/student_performance_messy.csv", index=False)
print(df.head()); print(df.passed.value_counts())
