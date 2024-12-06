import pandas as pd
import os

dat_file_name = 'discharge-80w.DAT'
aim_file_name = 'discharge-80w.csv'
cutoff_volt = 21.35

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/..')

org_dat_dir = base_dir + '/org-data/full-discharge/'

aim_dat_dir = base_dir + '/data-buf/full-discharge/'





table = pd.read_table(org_dat_dir + dat_file_name, header=3)

for num in range(0,len(table)):
    if table['DMM #1'][num] < cutoff_volt:
        break

table = table[0:num]

table.to_csv(aim_dat_dir + aim_file_name)

print(table)


