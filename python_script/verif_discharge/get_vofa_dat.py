import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys

dat_range = [313630, 358931]

sys.path.append(os.path.join(os.path.dirname(__file__), '../'))
print(sys.path)
import useful_functions.vofa_related as vofa

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/../..')

dat_dir = '/org_data/full_discharge_1k/from_vofa/'
dat_name = 'vofa_0109_1025.csv'

pd_dat = pd.read_csv(base_dir+dat_dir+dat_name)

i0 = np.array(pd_dat['I0'])
i1 = np.array(pd_dat['I1'])
i2 = np.array(pd_dat['I2'])
i3 = np.array(pd_dat['I3'])

i0 = vofa.illegal_data_filter(i0)
i1 = vofa.illegal_data_filter(i1)
i2 = vofa.illegal_data_filter(i2)
i3 = vofa.illegal_data_filter(i3)

plt.plot(i0)
plt.plot(i1)
plt.plot(i2)
plt.plot(i3)
plt.show()

data_aim = {
    'bat_volt': i0[dat_range[0]:dat_range[1]],
    'zfuel': i1[dat_range[0]:dat_range[1]],
    'cfuel': i2[dat_range[0]:dat_range[1]],
    'wfuel': i3[dat_range[0]:dat_range[1]]
}
data_aim_drame = pd.DataFrame(data_aim)

data_aim_drame.to_csv(base_dir+'/data_buf/full_discharge_1k/from_vofa/vofa_discharge_fuel_test_200w.csv', index=False)
