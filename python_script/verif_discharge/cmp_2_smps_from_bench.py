import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/../..')

# pd_dat1 = pd.read_table(base_dir+'/org_data/full_discharge_1k/discharge_200w_1219_1700.DAT', header=3)
# pd_dat2 = pd.read_table(base_dir+'/org_data/full_discharge_1k/discharge_200w_1220_1022.DAT', header=3)
pd_dat1 = pd.read_table(base_dir+'/org_data/full_discharge_1k/discharge_200w_1231_1512.DAT', header=3)
pd_dat2 = pd.read_table(base_dir+'/org_data/full_discharge_1k/discharge_200w_1220_1022.DAT', header=3)
pd_dat_org = pd.read_table(base_dir+'/org_data/full_discharge_1k/discharge_200w.DAT', header=3)

time1 = np.array(pd_dat1['Time'])
time2 = np.array(pd_dat2['Time'])
time_org = np.array(pd_dat_org['Time'])

volt1 = np.array(pd_dat1['DMM #1'])
volt2 = np.array(pd_dat2['DMM #1'])
volt_org = np.array(pd_dat_org['DMM #1'])

plt.plot(time1, volt1, label='time1 1231_1512')
plt.plot(time2, volt2, label='time2 1220_1022')
plt.plot(time_org, volt_org, label='time org')
plt.legend()
plt.show()



