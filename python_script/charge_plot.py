import numpy as np
import matplotlib.pyplot as plt
import os
import pandas as pd

dat_file_name = 'charging_from_80w_0per_to_100.DAT'

dat_dir = '/org_data/full_discharge_1k/from_bench/'

jscope_file_name = 'jscope-sample-charge.csv'
jscope_data_dir = '/org_data/from_sheet/'


def calVoltDiff(time, bat_volt, time_gap, volt_gap_lvl=0.01):
    time_for_diff = np.zeros(index_ending)
    volt_diff = np.zeros(index_ending)
    ending = len(time)
    cc_cv_time = -1
    for num in range(0, ending):
        tim_buf = -1
        for num2 in range(num, index_ending):
            if time[num2] - time[num] > time_gap:
                tim_buf = time[num2]
                break
        if tim_buf > 0:
            time_for_diff[num] = tim_buf
            volt_diff[num] = bat_volt[num2] - bat_volt[num]
        else:
            break
        if volt_diff[num] < volt_gap_lvl and cc_cv_time < 0:
            print('volt diff: ', volt_diff[num]), print('time: ', time[num])
            cc_cv_time = time[num]

    time_for_diff = time_for_diff[:num]
    volt_diff = volt_diff[:num]

    return time_for_diff, volt_diff,cc_cv_time

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/..')

charge_table = pd.read_table(base_dir+dat_dir+dat_file_name, header=3)

time_ending = 470
index_ending = 0
for num in np.arange(len(charge_table['Time'])):
    if charge_table['Time'][num] > time_ending:
        index_ending = num
        break

cap = np.zeros(index_ending)
cap_buf = 0
time = np.array(charge_table['Time'][:index_ending])
bat_volt = np.array(charge_table['DMM #1'][:index_ending])
bat_curr = np.array(charge_table['DMM #2'][:index_ending]) * 2

# cal battery capacity
for num in range(0,index_ending):
    if num == 0:
        time_gap = time[0]
    else:
        time_gap = time[num] - time[num-1]
    
    time_gap /= 60

    cap_buf += bat_volt[num] * bat_curr[num] * time_gap

    cap[num] = cap_buf

# cal batt diff with 3min gap


diff_time_from_platform, diff_volt_form_platform,cc_cv_time_platform = calVoltDiff(time, bat_volt, 3)


jscope_dat = pd.read_csv(base_dir+jscope_data_dir+jscope_file_name, sep=';')
jscope_volt = np.array(jscope_dat['4 Byte float RTT Data 1'])
jscope_time = np.arange(0, len(jscope_volt)) / 60
jscope_volt -= 0.7
jscope_time += 192.8

 

ax1 = plt.subplot(2,1,1)
ax1.plot(time, bat_volt, label='bat_volt')
# ax1.plot(jscope_time, jscope_volt, linestyle='--')
ax2 = plt.twinx()
ax2.plot(time, bat_curr, 'r', label='bat_curr')
ax1.legend()
ax2.legend()

ax1 = plt.subplot(2,1,2)
# ax1.plot(time, bat_volt)
# ax1.plot(diff_time_from_platform, diff_volt_form_platform)
ax1.plot(time, cap/cap[-1],'r', label='real cap')
ax1.plot([0,cc_cv_time_platform,480],[0,0.9,0.99], linestyle='--', label='soc increase')
plt.legend()
ax2 = plt.twinx()
ax2.plot(diff_time_from_platform, diff_volt_form_platform)

plt.show()
