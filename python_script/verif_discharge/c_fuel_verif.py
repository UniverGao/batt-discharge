import numpy as np
import matplotlib.pyplot as plt
import os
import pandas as pd

org_dat_dir = '/org_data/full_discharge_1k/from_bench/'

base_dir = os.path.abspath(__file__)

base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/../..')
print(base_dir)

pd_dat_1231 = pd.read_table(base_dir + org_dat_dir + 'discharge_200w_1231_1512.DAT', header=3)
pd_dat_0109 = pd.read_table(base_dir + org_dat_dir + 'discharge_200w_0109_1008.DAT', header=3)
pd_dat_org = pd.read_table(base_dir + org_dat_dir + 'discharge_200w.DAT', header=3)
pd_dat_vofa_0109 = pd.read_csv(base_dir + '/data_buf/full_discharge_1k/from_vofa/vofa_discharge_fuel_test_200w.csv')

dat_sel = pd_dat_1231

batt_volt = np.array(dat_sel['DMM #1'])
time = np.array(dat_sel['Time'])
power = np.array(dat_sel['OReal Power'])
power = np.mean(power)

volt_0109 = np.array(pd_dat_vofa_0109['bat_volt'])

def __calVCutoff(pwr_pct, cutoff_zeropct, cutoff_m):
    v_cutoff = cutoff_zeropct - cutoff_m * pwr_pct
    return v_cutoff

def __calCFuel(delta_bat, sv, k):
    cFuel = ((delta_bat - sv) / k) ** 2
    return cFuel

def __calSV(pwr_pct, bvSV0, bvSV1, bvSV2):
    SV = bvSV2 * pwr_pct ** 2 + bvSV1 * pwr_pct + bvSV0
    return SV

def __calK(pwr_pct, bvK1, bvK2):
    K = bvK1 * pwr_pct + bvK2
    return K

def c_fuel_calCFuel(volt_ary, pwr, pwr_max, vcutoff_0pct, vcutoff_m, SV0, SV1, SV2, K1, K2):
    pwr_pct = 100 * pwr / pwr_max
    delta_volt = volt_ary - __calVCutoff(pwr_pct, vcutoff_0pct, vcutoff_m)
    sv = __calSV(pwr_pct, SV0, SV1, SV2)
    k = __calK(pwr_pct, K1, K2)
    cfuel = __calCFuel(delta_volt, sv, k)
    return cfuel

        # .bvSV0 = -0.026045553f,
        # .bvSV1 = 0.002086729f,
        # .bvSV2 = -2.70722E-05f,
        # .bvK1 = -0.0001995f,
        # .bvK2 = 0.3789586f,
        # .float_25degC = 27.3f,
        # .cutoff_100pct = 19.2305f,
        # .cutoff_0pct = 21.8660f,
        # .cutoff_m = 0.02635424f,
        # .calCutoff = 21.0f,
max_pwr = 800
pwr_pct = power / max_pwr * 100
bvSV = np.array([-0.026045553, 0.002086729,-2.70722E-05])
bvK = np.array([-0.0001995, 0.3789586])
VCutoff = np.array([21.8660, 0.02635424])

batt_delta = batt_volt - (VCutoff[0] - VCutoff[1] * pwr_pct)
c_fuel = c_fuel_calCFuel(batt_volt, power, max_pwr, VCutoff[0], VCutoff[1], bvSV[0], bvSV[1], bvSV[2], bvK[0], bvK[1])


plt.plot(time, c_fuel)
plt.plot(time, batt_delta)
plt.show()