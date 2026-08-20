#!/usr/bin/env python3
import matplotlib.pyplot as plt
import itertools
import numpy as np
import glob
import os

plt.rcParams['font.size'] = 20

def doPlot(dfList,binVal,labels,out):
    print(labels)
    for i,df in enumerate(dfList):
        plt.hist(df,color=cList[i],density=True,alpha=0.7,bins=50,label=labels[i])
        plt.axvline(df.mean(), color=cList[i], linestyle='dashed', linewidth=2)
    plt.legend(fontsize=14,loc="upper right")
    plt.title(out)
    plt.xlabel("Contact Count")
    plt.ylabel('Frequency')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{out}.png",dpi=300)
    plt.clf()
    return None

def main():
    global cList
    sysList = ['kg_eg','ka_ea','kl_el']#['kkg_eeg','kka_eea','kkl_eel']
    ffLabels = ["C36m-L","C36m-DL","Sirah-L","Sirah-DL"]
    #cList = ['blue','purple','green','red']
    cList = ['red','gold','blue']
    minB = 99999
    maxB = 0

    for i,ff in enumerate(ffList):
        out = ffLabels[i]
        dfList = []
        for s in sysList:
            file = glob.glob(f"../../npyFiles/*{s}*{ff}.npy")[0]
            print(file)
            data = np.load(file)
            x = data.reshape(-1)
            print(x.shape)
            minB = np.min([minB,np.min(x)])
            maxB = np.max([maxB,np.max(x)])
            dfList.append(x)
        print(minB,maxB)
        binVal = np.linspace(int(minB),int(maxB),50)
        doPlot(dfList,binVal,sysList,"gen1_"+out)

if __name__ == "__main__":
    main()
