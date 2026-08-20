#!/usr/bin/env python3
import os,sys
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import glob

def tanh_profile(z, rho1, rho2, z0, d):
    return (rho1 + rho2) / 2 - (rho1 - rho2) / 2 * np.tanh((z - z0) / d)

def plotBar( data, x, nRadii, c):
    yVals = np.zeros(nRadii)
    yErr = np.zeros(nRadii)
    ymax = data.mean(axis=0).max()
    
    for i in range(nRadii):
        df = data[:,i] / ymax
        yVals[i] = df.mean()
        yErr[i] = df.std()
    
    #x = np.arange(0,nRadii)
    plt.errorbar(x,yVals,fmt='o',yerr=yErr,capsize=3,color=c)
    plt.ylim(0,1.1)
    plt.ylabel('Avg Density')
    plt.xlabel('Radius/(nm)')

    # initial guess for [rho1, rho2, z0, d]
    initial_guess = [1.0, 1.0, 3.0, 3.0]
    popt, pcov = curve_fit(tanh_profile, x, yVals, p0=initial_guess, maxfev = 5000)
    fitFunc = tanh_profile(x, *popt)
    rho1, rho2, z0, d = popt

    txt = f"r0={z0:.2f},d={d:.2f}"
    plt.plot(x,fitFunc,color=c,label=txt)
    #plt.legend()


def main():
    #labelList = ['kG+eG','kA+eA','kL+eL','kKg+eEg','kKa+eEa','kKl+eEl']
    labelList = ['kG_eG','kA_eA','kL_eL','kKg_eEg','kKa_eEa','kKl_eEl']
    sysList = ['pkg','pka','pkl','pkkg','pkka','pkkl']
    ffList = ['C36m','BM','chiralSirah','defaultSirah']
    cList = ['blue','purple','red','green']
    #cList=['tab:red','gold','tab:blue']
    
    plt.rcParams['font.size'] = 20

    for j,s in enumerate(sysList):
        for i,ff in enumerate(ffList):
            files = sorted(glob.glob(f"../../../npyFiles/*{s}*{ff}*_run[1-3].npy"))
            dataList = []
            for f in files:
                print(f)
                x = np.load(f)[-2500:]
                dataList.append(x)
            data = np.stack(dataList).mean(axis=0)
            ## data --> nframes, radii/density, nRadii 
            print(data.shape)
            print(data[0,0])
            plotBar(data[:,1], data[0,0], data.shape[2],c=cList[i] )
        
        plt.legend()
        plt.title(f'{labelList[j]}')
        #plt.savefig(f'{s}_fit.png',dpi=300)
        plt.show()
        plt.clf()

if __name__ == "__main__":
    sys.exit(main())
