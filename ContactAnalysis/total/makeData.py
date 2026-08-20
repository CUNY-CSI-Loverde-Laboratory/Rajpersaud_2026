#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np
import glob
import os

def getRuns(pthUnres):
    fileList = sorted(glob.glob(pthUnres))
    dataList = []
    for file in fileList:
        x = np.loadtxt(file,comments=['#','@'])
        print(x.shape)
        dataList.append(x[-nFrames:,1])
    data = np.stack(dataList)
    print("combined data:",data.shape)
    return data

nFrames=2000
for ff in ['C36m-DL','C36m-L']:
    for s in ['kg_eg','ka_ea','kl_el','kkg_eeg','kka_eea','kkl_eel']:
        fnm = f"xvgFiles/[0-9]*{s}*{ff}*run*"
        print(fnm)
        df = getRuns(fnm)
        file = os.path.basename(glob.glob(fnm)[0])[:-9]
        print(f"{file}.npy")
        np.save(f"npyFiles/{file}.npy",df)

