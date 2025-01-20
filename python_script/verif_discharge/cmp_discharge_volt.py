import numpy as np
import matplotlib.pyplot as plt
import os
import pandas as pd

org_dat_dir = '/org_data/full_discharge_1k/from_bench/'

base_dir = os.path.abspath(__file__)

base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/../..')

pd_dat_1219 = pd.read_table(base_dir + org_dat_dir + 'discharge_200w_1219_1700.DAT', header=3)
pd_dat_1220 = pd.read_table(base_dir + org_dat_dir + 'discharge_200w_1220_1022.DAT', header=3)
pd_dat_1231 = pd.read_table(base_dir + org_dat_dir + 'discharge_200w_1231_1512.DAT', header=3)
pd_dat_0109 = pd.read_table(base_dir + org_dat_dir + 'discharge_200w_0109_1008.DAT', header=3)

plt.plot(np.array(pd_dat_1219['Time']), np.array(pd_dat_1219['DMM #1']), label='1219')
plt.plot(np.array(pd_dat_1220['Time']), np.array(pd_dat_1220['DMM #1']), label='1220')
plt.plot(np.array(pd_dat_1231['Time']), np.array(pd_dat_1231['DMM #1']), label='1231')
plt.plot(np.array(pd_dat_0109['Time']), np.array(pd_dat_0109['DMM #1']), label='0109')
plt.legend()
plt.show()