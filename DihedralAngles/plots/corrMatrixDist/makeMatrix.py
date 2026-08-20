#!/usr/bin/env python3.10
import numpy as np
import matplotlib.pyplot as plt
import glob
import sys,os
sys.path.append('../../../../')
from plotCollect import plotEmap
plt.rcParams['font.size'] = 16

ff='C36m-L'
modify='False'
nFrames=2500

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
            mask = phi < -180
            phi = phi + mask*360
            mask = psi > 180
            psi = psi - mask*360

        phiList.append(phi)
        psiList.append(psi)
    phi = np.concatenate(phiList,axis=0)
    psi = np.concatenate(psiList,axis=0)
    print(nFrames*1198*3,phi.shape,psi.shape)
    #H, xedges, yedges = np.histogram2d(phi,psi,range=[[-180,180],[-180,180]],bins=[50,50],density=True)
    #print(H.shape)
    H,xedge,yedge,img = plt.hist2d(phi, psi, bins=1000,range=[[-180,180],[-180,180]])#, vmax=5000)#density=True)
    H /= H.sum()
    np.savetxt(f'csvFiles/{out}.csv', H, delimiter=",")
    #plt.title(out,fontsize=8)
    plt.xlabel('φ')
    plt.ylabel('Ψ')
    plt.axhline(y=0,color='black')
    plt.axvline(x=0,color='black')
    plt.colorbar(shrink=0.3)
    plt.tight_layout()
    plt.savefig(f"{out}.png",dpi=300)
    plt.clf()

if __name__ == "__main__":
    for s in ['kg_eg','ka_ea','kl_el','kkg_eeg','kka_eea','kkl_eel']:
        files = sorted(glob.glob(f"../../npyFiles/*{s}*{ff}*run[1-3].npy"))
        sysnm = os.path.basename(files[0])[:-9]
        print(files)
        plotRuns(files,out=f"{sysnm}")

    exit()
