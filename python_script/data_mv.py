import pandas as pd
import os
import numpy as np

# user defined variables
dat_file_name = ['discharge_80w.DAT', 'discharge_200w.DAT', 'discharge_400w.DAT', 'discharge_600w.DAT', 'discharge_800w.DAT']
aim_file_name = ['discharge_80w.csv', 'discharge_200w.csv', 'discharge_400w.csv', 'discharge_600w.csv', 'discharge_800w.csv']

org_dat_dir = '/org_data/full_discharge_1k/'
aim_dat_dir = '/data_buf/full_discharge_1k/'

cutoff_0pct = 21.0
cutoff_100pct = 18.85

pct_ary = np.array([10,15,50,75,100])


# common used part

def cutoff_volt_cal(cutoff_0pct, cutoff_100pct, pct):
    return cutoff_0pct - (cutoff_0pct - cutoff_100pct) * pct / 100

def find_table_endline(table, cutoff_volt):
    for num in range(0,len(table)):
        if table['DMM #1'][num] < cutoff_volt:
            break
    return num + 1

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/..')

org_dat_dir = base_dir + org_dat_dir

aim_dat_dir = base_dir + aim_dat_dir

cutoff_volt = cutoff_volt_cal(cutoff_0pct, cutoff_100pct, pct_ary)

for num in np.arange(0,5):
    table = pd.read_table(org_dat_dir + dat_file_name[num], header=3)
    endline_num = find_table_endline(table, cutoff_volt[num])
    table = table[0:endline_num]
    table.to_csv(aim_dat_dir + aim_file_name[num])
    print('cutoff_volt: ',  cutoff_volt[num])





