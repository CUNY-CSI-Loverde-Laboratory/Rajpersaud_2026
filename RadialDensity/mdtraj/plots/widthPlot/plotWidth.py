#!/usr/bin/env python3
import os,sys
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import glob

def tanh_profile(z, rho1, rho2, z0, d):
    return (rho1 + rho2) / 2 - (rho1 - rho2) / 2 * np.tanh((z - z0) / d)

def getWidth( data, x, nRadii, c):
    yVals = np.zeros(nRadii)
    yErr = np.zeros(nRadii)
    ymax = data.mean(axis=0).max()
    
    for i in range(nRadii):
        df = data[:,i] / ymax
        yVals[i] = df.mean()
        yErr[i] = df.std()
    
    # initial guess for [rho1, rho2, z0, d]
    initial_guess = [1.0, 1.0, 3.0, 3.0]
    popt, pcov = curve_fit(tanh_profile, x, yVals, p0=initial_guess, maxfev = 5000)
    fitFunc = tanh_profile(x, *popt)
    rho1, rho2, z0, d = popt
    se_d = pcov[3,3]
    
    return(d,se_d)

def main():
    #labelList = ['kG+eG','kA+eA','kL+eL','kKg+eEg','kKa+eEa','kKl+eEl']
    labelList = ['kG_eG','kA_eA','kL_eL','kKg_eEg','kKa_eEa','kKl_eEl']
    sysList = ['pkg','pka','pkl','pkkg','pkka','pkkl']
    ffList = ['C36m','chiralSirah']
    ffLabels = ['C36m-DL','Sirah-DL']
    cList = ['blue','red']
    #cList=['tab:red','gold','tab:blue']
    
    plt.rcParams['font.size'] = 20
    for j,s in enumerate(sysList):
        barList=[]
        errList=[]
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
            #print(data[0,0])
            d,se = getWidth(data[:,1], data[0,0], data.shape[2],c=cList[i] )
            barList.append(d)
            errList.append(se)
        print(barList)
        plt.bar(ffLabels,barList,yerr=errList,capsize=5,color=cList,error_kw={'elinewidth':3,'capthick':3})
        plt.title(f'{labelList[j]}')
        plt.tight_layout()
        #plt.savefig(f'{labelList[j]}_barWidth.png',dpi=300)
        plt.show()
        #plt.show()
        plt.clf()

if __name__ == "__main__":
    sys.exit(main())
