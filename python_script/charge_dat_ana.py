import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os

dat_file_name = 'jscope-sample-charge.csv'

dat_dir = '/org_data/from_sheet/from_vofa/'
diff_gap = 180

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/..')

pd_dat = pd.read_csv(base_dir+dat_dir+dat_file_name, sep=';')

chgr_volt = np.array(pd_dat['4 Byte float RTT Data 1'])
chgr_volt_diff = np.zeros(len(chgr_volt))
time = np.array(pd_dat['Timestamp'])
time = time / np.float64(1000.0)

cc_cv_time = -1
cc_cv_time_no_debounce = -1
cnt = 0
for num in range(diff_gap,len(chgr_volt)):
    chgr_volt_diff[num] = chgr_volt[num] - chgr_volt[num-diff_gap]
    if chgr_volt_diff[num] < 0.01 and cnt < 10:
        cnt += 1
        if cc_cv_time_no_debounce < 0:
            cc_cv_time_no_debounce = time[num]
        continue
    if chgr_volt_diff[num] > 0.011:
        cnt = 0
        continue
    if cnt == 10:
        cc_cv_time = time[num]
        break


print('cc to cv point: ', cc_cv_time)


fig,ax1 = plt.subplots()
ax1.plot(time,pd_dat['4 Byte float RTT Data 0'], label='Data 0')
ax1.plot(time,pd_dat['4 Byte float RTT Data 1'], label='Data 1')
ax1.plot([cc_cv_time,cc_cv_time],[28, 29.5], linestyle='--', color='k')
ax1.plot([cc_cv_time_no_debounce,cc_cv_time_no_debounce],[28, 29.5], linestyle='--', color='k')
ax1.legend()

ax2 = ax1.twinx()
# ax2.plot(time[diff_gap:], chgr_volt_diff[diff_gap:], label='Data 0 diff')
plt.show()



