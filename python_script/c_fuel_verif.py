import numpy as np
import matplotlib.pyplot as plt

org_dat_dir = '/org_data/full_discharge_1k/'
aim_dat_dir = '/data_buf/full_discharge_1k/'

def __calCFuel(delta_bat, sv, k):
    cFuel = ((delta_bat - sv) / k) ** 2
    return cFuel

def __calSV(pwr_pct, bvSV0, bvSV1, bvSV2):
    SV = bvSV2 * pwr_pct ** 2 + bvSV1 * pwr_pct + bvSV0
    return SV

def __calK(pwr_pct, bvK1, bvK2):
    K = bvK1 * pwr_pct + bvK2
    return K

def __calVCutoff(pwr_pct, cutoff_zeropct, cutoff_m):
    v_cutoff = cutoff_zeropct - cutoff_m * pwr_pct
    return v_cutoff

def c_fuel_calCFuel(volt_ary, pwr, pwr_max, vcutoff_0pct, vcutoff_m, SV0, SV1, SV2, K1, K2):
    pwr_pct = 100 * pwr / pwr_max
    delta_volt = volt_ary - __calVCutoff(pwr_pct, vcutoff_0pct, vcutoff_m)
    sv = __calSV(pwr_pct, SV0, SV1, SV2)
    k = __calK(pwr_pct, K1, K2)
    cfuel = __calCFuel(delta_volt, sv, k)
    return cfuel

pwr_pct = np.linspace(0,100,64)
bvSV = np.array([0.700664364, -0.017604829,4.46466E-05])
bvK = np.array([0.000418107, 0.4039338])

volt_ary

c_fuel = c_fuel_calCFuel()


plt.plot(pwr_pct, )
plt.show()