import numpy as np

cutoff_0pct = 21.0
cutoff_100pct = 18.85

def cutoff_volt_cal(cutoff_0pct, cutoff_100pct, pct):
    return cutoff_0pct - (cutoff_0pct - cutoff_100pct) * pct / 100


pct_ary = np.zeros(5)
pct_ary[0] = 10
pct_ary[1] = 25
pct_ary[2] = 50
pct_ary[3] = 75
pct_ary[4] = 100

cutoff_volt = cutoff_volt_cal(cutoff_0pct, cutoff_100pct, pct_ary)

for i in range(0, 5):
    print('cutoff_volt[', pct_ary[i], '%]:', cutoff_volt[i])