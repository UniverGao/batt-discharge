import pandas as pd
import os
import numpy as np

# user defined variables
# dat_file_name = ['discharge_80w.DAT', 'discharge_200w.DAT', 'discharge_400w.DAT', 'discharge_600w.DAT', 'discharge_800w.DAT']
# aim_file_name = ['discharge_80w.csv', 'discharge_200w.csv', 'discharge_400w.csv', 'discharge_600w.csv', 'discharge_800w.csv']
# xls_file_name = 'kunlun_1k_discharge.xlsx'
# xls_sheet_name = ['Run-Time Test 1','Run-Time Test 2', 'Run-Time Test 3','Run-Time Test 4','Run-Time Test 5']

# org_dat_dir = '/org_data/full_discharge_1k/from_bench/'
# aim_dat_dir = '/data_buf/full_discharge_1k/from_bench/'

# for 1k new batt
dat_file_name = ['discharge_80w_0117_1405.DAT', 'discharge_200w_0121_1422.DAT', 'discharge_400w_0119_1139.DAT', 'discharge_600w_0120_1004.DAT', 'discharge_800w_0120_1434.DAT']
aim_file_name = ['discharge_80w.csv', 'discharge_200w.csv', 'discharge_400w.csv', 'discharge_600w.csv', 'discharge_800w.csv']
xls_file_name = 'kunlun_1k_discharge_LP12.xlsx'
xls_sheet_name = ['Run-Time Test 1','Run-Time Test 2', 'Run-Time Test 3','Run-Time Test 4','Run-Time Test 5']

org_dat_dir = '/org_data/full_discharge_1k_new_batt/from_bench/'
aim_dat_dir = '/data_buf/full_discharge_1k_new_batt/from_bench/'

#for 2k
# dat_file_name = ['discharge_160w_0313_1025.DAT', 'discharge_400w_0314_0925.DAT', 'discharge_800w_0314_1628.DAT', 'discharge_1200w_0317_1647.DAT', 'discharge_1600w_0318_0938.DAT']
# aim_file_name = ['discharge_160w.csv', 'discharge_400w.csv', 'discharge_800w.csv', 'discharge_1200w.csv', 'discharge_1600w.csv']
# xls_file_name = 'kunlun_2k_discharge_LP12.xlsx'
# xls_sheet_name = ['Run-Time Test 1','Run-Time Test 2', 'Run-Time Test 3','Run-Time Test 4','Run-Time Test 5']

# org_dat_dir = '/org_data/full_discharge_2k/from_bench/'
# aim_dat_dir = '/data_buf/full_discharge_2k/from_bench/'

cutoff_0pct = 22.0
# cutoff_0pct = 22.2
cutoff_100pct = 18.5

# cutoff_0pct = 33.0
# # cutoff_0pct = 22.2
# cutoff_100pct = 29.5

pct_ary = np.array([10,25,50,75,100])

max_volt_gap = [0.01, 0.01, 0.01, 0.01, 0.02]

# common used part

def cutoff_volt_cal(cutoff_0pct, cutoff_100pct, pct):
    return cutoff_0pct - (cutoff_0pct - cutoff_100pct) * pct / 100

def find_table_start_line(table, max_volt_gap):
    for num in range(1,len(table)):
        if np.abs(table['DMM #1'][num] - table['DMM #1'][num-1]) < max_volt_gap \
            and table['DMM #1'][num] < table['DMM #1'][num-1]:
            break

    return num

def find_table_endline(table, cutoff_volt):
    for num in range(0,len(table)):
        if table['DMM #1'][num] < cutoff_volt:
            break
    return num + 1

base_dir = os.path.abspath(__file__)
base_dir = os.path.dirname(base_dir)
base_dir = os.path.abspath(base_dir+'/../..')

org_dat_dir = base_dir + org_dat_dir

aim_dat_dir = base_dir + aim_dat_dir

cutoff_volt = cutoff_volt_cal(cutoff_0pct, cutoff_100pct, pct_ary)

excel_writer = pd.ExcelWriter(aim_dat_dir + xls_file_name)

for num in np.arange(0,5):
    excel_frame = pd.DataFrame()
    table = pd.read_table(org_dat_dir + dat_file_name[num], header=3)

    startline_num = find_table_start_line(table, max_volt_gap[num])
    endline_num = find_table_endline(table, cutoff_volt[num])

    table = table[startline_num:endline_num]

    # add column to frame
    excel_frame['Time'] = table['Time'].astype(np.float64)
    excel_frame['Voltage'] = table['DMM #1'].astype(np.float64)
    # excel_frame['power'] = table['ORMS Voltage'] * table['ORMS Current']
    excel_frame['power'] = table['OReal Power'].astype(np.float64)

    excel_frame['capacity'] = 100 * (table['Time'].max() - table['Time']) / table['Time'].max()
    
    table.to_csv(aim_dat_dir + aim_file_name[num],index=False)
    excel_frame.to_excel(excel_writer, sheet_name=xls_sheet_name[num], index=False)
    print('cutoff_volt: ',  cutoff_volt[num])

excel_writer.close()




