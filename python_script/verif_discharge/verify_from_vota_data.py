import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/../..')

pd_dat = pd.read_csv(base_dir+'/org_data/full_discharge_1k/from_vofa/vofa_discharge_test_200w.csv')
pd_ref_dat = pd.read_csv(base_dir+'/org_data/full_discharge_1k/from_vofa/ava_engy_list_200w.csv')
pd_old_dat = pd.read_csv(base_dir +'/data_buf/full_discharge_1k/from_bench/discharge_200w.csv')

i0_dat = np.array(pd_dat['I0'])[29350:66600]
i1_dat = np.array(pd_dat['I1'])[29350:66600]
i2_dat = np.array(pd_dat['I2'])[29350:66600]    # w_fuel refered by voltage
i3_dat = np.array(pd_dat['I3'])[29350:66600]

ref_engy = np.array(pd_ref_dat['ava_engy'])
ref_volt = np.array(pd_ref_dat['volt'])

for num in np.arange(0, len(i0_dat) - 1):
    
    if np.abs(i0_dat[num] - i0_dat[num-1]) > 5 and np.abs(i0_dat[num] - i0_dat[num+1]) > 5:
        i0_dat[num] = i0_dat[num-1]
    if np.abs(i1_dat[num] - i1_dat[num-1]) > 5 and np.abs(i1_dat[num] - i1_dat[num+1]) > 5:
        i1_dat[num] = i1_dat[num-1]
    if np.abs(i2_dat[num] - i2_dat[num-1]) > 5 and np.abs(i2_dat[num] - i2_dat[num+1]) > 5:
        i2_dat[num] = i2_dat[num-1]
    if np.abs(i3_dat[num] - i3_dat[num-1]) > 5 and np.abs(i3_dat[num] - i3_dat[num+1]) > 5:
        i3_dat[num] = i3_dat[num-1]

volt_new_test = np.interp(i2_dat, ref_engy, ref_volt, left=ref_volt[0], right=ref_volt[-1])
time_new_test = np.arange(0, len(i0_dat))
time_new_test = np.float64(time_new_test)
time_new_test *= 0.0208

time_old_test = np.array(pd_old_dat['Time'])
volt_old_test = np.array(pd_old_dat['DMM #1'])
time_old_test *= 60.0

print(time_new_test[-1], time_old_test[-1])

plt.plot(time_new_test, volt_new_test)
plt.plot(time_old_test, volt_old_test)

# plt.plot(i0_dat)
# plt.plot(i1_dat)
# plt.plot(i2_dat)
# plt.plot(i3_dat)
# plt.ylim([0,100])
plt.show()