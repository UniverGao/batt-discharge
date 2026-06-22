import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/../..')

dat_dir = '/data_buf/full_discharge_2k/from_vofa/'
dat_name = 'discharge_900w.csv'

pd_dat = pd.read_csv(base_dir+dat_dir+dat_name)

i0 = np.array(pd_dat['I0'])
# i1 = np.array(pd_dat['I1'])
i2 = np.array(pd_dat['I2'])
# i3 = np.array(pd_dat['I3'])

time = np.linspace(0, len(i2) * 0.02079, num = len(i2))

power_buf = np.sum(i0)

Wh = power_buf * 0.02079 / 3600

print('output energy: ',Wh)

# plt.plot(i0)
# plt.plot(i1)
plt.plot(time, i2)
# plt.plot(i3)
plt.show()