import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os

dat_file_name = 'jscope-sample-charge-add-disc-test.csv'

dat_dir = '/org_data/from_sheet/'
diff_gap = 180

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/..')

pd_dat = pd.read_csv(base_dir+dat_dir+dat_file_name, sep=';')

chgr_volt = np.array(pd_dat['4 Byte float RTT Data 1'])
time = np.linspace(0,(len(chgr_volt)-1)*0.02, len(chgr_volt))

plt.plot(time, chgr_volt)
plt.show()

