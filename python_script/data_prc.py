import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os

dat_dir = '/data_buf/full_discharge_1k/'
dat_file_name = ['discharge_80w.csv', 'discharge_200w.csv', 'discharge_400w.csv', 'discharge_600w.csv', 'discharge_800w.csv']

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/..')


dat_dir = base_dir + dat_dir

def get_batt_cap(pd_dat):
    time_pre = 0
    cap = 0
    cap_ary = np.zeros(len(pd_dat))
    for num in range(0,len(pd_dat)):
        volt = pd_dat['DMM #1'][num]
        curr = 0 - pd_dat['DMM #2'][num] * 2
        time_now = pd_dat['Time'][num]

        cap += volt * curr * (time_now - time_pre) / 60
        cap_ary[num] = cap
        time_pre = time_now

    cap_ary = np.abs(cap_ary)

    return cap_ary

def cal_batt_pwr(pd_dat):
    bat_pwr = pd_dat['DMM #1'] * pd_dat['DMM #2'] * 2
    return bat_pwr

def cal_pct(pd_dat):
    pct_ary = 100 - pd_dat['Time'] / pd_dat['Time'].max() * 100
    return pct_ary

data_ary = [pd.read_csv(dat_dir + 'discharge_80w.csv'),
            pd.read_csv(dat_dir + 'discharge_200w.csv'),
            pd.read_csv(dat_dir + 'discharge_400w.csv'),
            pd.read_csv(dat_dir + 'discharge_600w.csv'),
            pd.read_csv(dat_dir + 'discharge_800w.csv')]

cap_ary = [get_batt_cap(data_ary[0]),
              get_batt_cap(data_ary[1]),
              get_batt_cap(data_ary[2]),
              get_batt_cap(data_ary[3]),
              get_batt_cap(data_ary[4])]

pct_ary = [cal_pct(data_ary[0]),
            cal_pct(data_ary[1]),
            cal_pct(data_ary[2]),
            cal_pct(data_ary[3]),
            cal_pct(data_ary[4])]

plt.plot(data_ary[0]['DMM #1'],pct_ary[0])
plt.plot(data_ary[1]['DMM #1'],pct_ary[1])
plt.plot(data_ary[2]['DMM #1'],pct_ary[2])
plt.plot(data_ary[3]['DMM #1'],pct_ary[3])
plt.plot(data_ary[4]['DMM #1'],pct_ary[4])

plt.show()

print('80w  cap: ', cap_ary[0][-1], 'batt ratio: ',(data_ary[0]['ORMS Voltage'][5] * data_ary[0]['ORMS Current'][5])/ (data_ary[0]['DMM #1'][5]*(data_ary[0]['DMM #2'][5]*2)))
print('200w cap: ', cap_ary[1][-1], 'batt ratio: ',(data_ary[1]['ORMS Voltage'][5] * data_ary[1]['ORMS Current'][5])/ (data_ary[1]['DMM #1'][5]*(data_ary[1]['DMM #2'][5]*2)))
print('400w cap: ', cap_ary[2][-1], 'batt ratio: ',(data_ary[2]['ORMS Voltage'][5] * data_ary[2]['ORMS Current'][5])/ (data_ary[2]['DMM #1'][5]*(data_ary[2]['DMM #2'][5]*2)))
print('600w cap: ', cap_ary[3][-1], 'batt ratio: ',(data_ary[3]['ORMS Voltage'][5] * data_ary[3]['ORMS Current'][5])/ (data_ary[3]['DMM #1'][5]*(data_ary[3]['DMM #2'][5]*2)))
print('800w cap: ', cap_ary[4][-1], 'batt ratio: ',(data_ary[4]['ORMS Voltage'][5] * data_ary[4]['ORMS Current'][5])/ (data_ary[4]['DMM #1'][5]*(data_ary[4]['DMM #2'][5]*2)))


# plt.plot([80,200,400,600,800], [cap_ary[0][-1],cap_ary[1][-1],cap_ary[2][-1],cap_ary[3][-1],cap_ary[4][-1]])
# plt.show()

        

