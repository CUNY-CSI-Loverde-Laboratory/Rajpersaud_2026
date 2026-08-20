#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np
import glob

def getData(pth):
    dataList = []
    fileList = sorted(glob.glob(f"{pth}/intra*.xvg"))
    for f in fileList:
        x = np.loadtxt(f,comments=['#','@'])
        dataList.append(x[-nFrames:,1])
    data = np.stack(dataList,axis=1)
    print(data.shape)
    return data

def getRuns(pthUnres):
    pthList = sorted(glob.glob(pthUnres))
    dataList = []
    for pth in pthList:
        dataList.append(getData(pth))
    data = np.dstack(dataList)
    print("combined data:",data.shape)
    return data

nFrames=15000
ffList=["SIRAH-L","SIRAH-DL","C36m-DL","C36m-L"]
for ff in ffList:
    for s in ['kg_eg','ka_ea','kl_el','kkg_eeg','kka_eea','kkl_eel']:
        fnm = f"*{s}*{ff}*run*"
        print(fnm)
        df = getRuns(fnm)
        out = glob.glob(fnm)[0][:-5]
        np.save(f"npyFiles/{out}.npy",df)

#df = getRuns("012*chiralSirah*")
#print(df.shape)

