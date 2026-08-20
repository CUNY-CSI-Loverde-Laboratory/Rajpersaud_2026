#!/usr/bin/env python3
import matplotlib.pyplot as plt
import numpy as np
import glob
import os

ffList = ["C36m-DL","C36m-L","SIRAH-DL","SIRAH-L"]
sysList = ["kg_eg","ka_ea","kl_el","kkg_eeg","kka_eea","kkl_eel"]
#cList = ['red','gold','blue']
cList = ['blue','green','red','pruple'] 
minB = 99999
maxB = 0

## swap loop order if you want to plot based on sequence or FF
for s in sysList:
    out=s
    dfList = []
    for ff in ffList:
        file = glob.glob(f"../../npyFiles/*{s}*{ff}.npy")[0]
        print(file)
        data = np.load(file)
        nFrame = int(0.1*data.shape[0])
        data = data[-nFrame:]
        x = data.reshape(-1)
        print(x.shape)
        minB = np.min([minB,np.min(x)])
        maxB = np.max([maxB,np.max(x)])
        dfList.append(x)
    binVal = np.linspace(int(minB),int(maxB),40)
    for i,df in enumerate(dfList):
        plt.hist(df,color=cList[i],density=True,alpha=0.7,bins=binVal,label=ffList[i])
        plt.axvline(df.mean(), color=cList[i], linestyle='dashed', linewidth=2)
    plt.legend()
    plt.title(out)
    plt.xlabel("Intramolecular Contact Count",fontsize=20)
    plt.ylabel('Frequency',fontsize=20)
    plt.yticks(fontsize=20)
    plt.xticks(fontsize=20,rotation=45)
    plt.tight_layout()
    plt.savefig(f"{out}.png",dpi=300)
    plt.clf()
