import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# 1k new batt data
# file_name = ['discharge_80w.csv', 'discharge_200w.csv', 'discharge_400w.csv', 'discharge_600w.csv', 'discharge_800w.csv']

# dir_name = '/data_buf/full_discharge_1k_new_batt/from_bench/'

# 2k data
# file_name = ['discharge_160w.csv', 'discharge_400w.csv', 'discharge_800w.csv', 'discharge_1200w.csv', 'discharge_1600w.csv']
# dir_name = '/data_buf/full_discharge_2k/from_bench/'

# 2k data 0717
file_name = ['discharge_400w.csv', 'discharge_800w.csv', 'discharge_1200w.csv', 'discharge_1600w.csv']
dir_name = '/data_buf/full_discharge_2k_0717/from_bench/'

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/../..')

file_num = len(file_name)

dat = [0] * file_num
batt_volt = [0] * file_num
time = [0] * file_num


for i in np.arange(0, len(file_name)):
    dat[i] =  pd.read_csv(base_dir + dir_name + file_name[i])
    batt_volt[i] = np.array(dat[i]['DMM #1'])
    time[i] = np.array(dat[i]['Time'])
    plt.plot(time[i], batt_volt[i], label=file_name[i])


# dat_80w = pd.read_csv(base_dir + dir_name + file_name[0])
# dat_200w = pd.read_csv(base_dir + dir_name + file_name[1])
# dat_400w = pd.read_csv(base_dir + dir_name + file_name[2])
# dat_600w = pd.read_csv(base_dir + dir_name + file_name[3])
# dat_800w = pd.read_csv(base_dir + dir_name + file_name[4])

# batt_volt_80w = np.array(dat_80w['DMM #1'])
# batt_volt_200w = np.array(dat_200w['DMM #1'])
# batt_volt_400w = np.array(dat_400w['DMM #1'])
# batt_volt_600w = np.array(dat_600w['DMM #1'])
# batt_volt_800w = np.array(dat_800w['DMM #1'])

# time_80w = np.array(dat_80w['Time'])
# time_200w = np.array(dat_200w['Time'])
# time_400w = np.array(dat_400w['Time'])
# time_600w = np.array(dat_600w['Time'])
# time_800w = np.array(dat_800w['Time'])

# plt.plot(time_80w, batt_volt_80w, label='80w')
# plt.plot(time_200w, batt_volt_200w, label='200w')
# plt.plot(time_400w, batt_volt_400w, label='400w')
# plt.plot(time_600w, batt_volt_600w, label='600w')
# plt.plot(time_800w, batt_volt_800w, label='800w')

plt.legend()
plt.show()
