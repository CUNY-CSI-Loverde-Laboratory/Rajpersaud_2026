#!/usr/bin/env python3.10
import numpy as np
import matplotlib.pyplot as plt
import glob
import sys,os
sys.path.append('../../../../')
from plotCollect import plotEmap

ff='C36m-DL'
modify=''
cmap='PuRd'
nFrames=1000

def plotDih(data,out):
    plotEmap(data,52,180,_cmap=cmap)
    plt.xlabel("φ[degrees]",fontsize=20)
    plt.xticks(fontsize=20,rotation=30)
    plt.ylabel("ψ[degrees]",fontsize=20)
    plt.yticks(fontsize=20)
    plt.title(out,fontsize=16)
    plt.tight_layout()
    plt.savefig(f"{out}.png",dpi=300)
    plt.clf()

def plotRuns(fileList,out="pltRun"):
    psiList = []
    phiList = []
    for f in fileList:
        print(f)
        root,ext = os.path.splitext(os.path.basename(f))
        x = np.load(f)
        print(x.shape)
        x = x[-nFrames:]
        print(x.shape)
        phi = x[:,:,0].flatten()
        psi = x[:,:,1].flatten()
        if(modify == "SIRAH"):
            ## SRIAH specific angle adjustment
            phi = phi - 20
            psi = psi + 13
        phiList.append(phi)
        psiList.append(psi)
    phi = np.concatenate(phiList,axis=0)
    psi = np.concatenate(psiList,axis=0)
    print(nFrames*1198*3,phi.shape,psi.shape)
    plotDih((phi,psi),out=f"{out}")

if __name__ == "__main__":
    sysList = ['kg_eg','ka_ea','kl_el','kkg_eeg','kka_eea','kkl_eel']
    
    for i,s in enumerate(sysList):
        files = sorted(glob.glob(f"../../npyFiles/*{s}*{ff}*run[1-3].npy"))
        print(files)
        plotRuns(files,out=f"{sysList[i]}_{ff}")

    exit()
