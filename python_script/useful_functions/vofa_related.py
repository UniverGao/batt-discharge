import numpy as np

def illegal_data_filter(dat):
    
    for num in np.arange(1, len(dat) - 1):
        
        if np.abs(dat[num] - dat[num-1]) > 5 and np.abs(dat[num] - dat[num+1]) > 5:
            dat[num] = dat[num-1]
    
    return dat
