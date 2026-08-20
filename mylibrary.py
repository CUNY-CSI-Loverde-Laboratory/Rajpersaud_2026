#!/usr/bin/env python3
import os
import numpy as np
import json
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def logFunc(x,A,B,C):
    return (A/(1+np.exp(-B*(x-C))))

def expFunc(b, S_inf, A, tau):
    """
    Mathematical model for block-averaged error curve.
    S_inf: Asymptotic standard error (True uncorrelated error).
    tau: Characteristic block correlation size.
    """
    return S_inf - A * np.exp(-b / tau)

def tanh_profile(z, rho1, rho2, z0, d):
	return (rho1 + rho2) / 2 - (rho1 - rho2) / 2 * np.tanh((z - z0) / d)

def getWidth( data, xVals, nRadii):
    nframes = data.shape[0]
    widthData = np.zeros(nframes)
    errData = np.zeros(nframes)
    ymax = data[:,1].max()
    for i in range(nframes):
        yVals = data[i,:]/ymax
        ## initial guess for [rho1, rho2, z0, d]
        initial_guess = [1.0, 1.0, 3.0, 3.0]
        popt, pcov = curve_fit(tanh_profile, xVals, yVals, p0=initial_guess, maxfev = 10000)
        rho1, rho2, z0, d = popt
        se_d = pcov[3,3]
        widthData[i] = d
        errData[i] = se_d

    return(widthData, errData)

def weightedBlockAvg( ts, err, minBlockSize=1, maxBlockSize=50, doPlot=True, out="bse" ):
    n = len(ts)
    jsonElem = {}
    assert maxBlockSize <= int(n/4), f"!maxBlockSize >= {n/4}"

    w = 1/(err**2)
    SEM = np.zeros(maxBlockSize-minBlockSize)
    for j,blockSize in enumerate(range(minBlockSize,maxBlockSize)):
        nBlocks = int(n/blockSize)
        blockMean = np.zeros(nBlocks)
        truncTs = ts[:nBlocks*blockSize]
        truncW = w[:nBlocks*blockSize]
        for i in range(nBlocks):
            st = i*blockSize
            en = st+blockSize
            blockMean[i] = np.average(truncTs[st:en],weights=truncW[st:en])
        meanBlockMean = blockMean.mean()
        SEM[j] = np.std(blockMean) / np.sqrt(nBlocks)

    if(doPlot == True):
        bvals = np.arange(minBlockSize,maxBlockSize)
        guess = [SEM[-1], SEM[-1] - SEM[0], 10.0]
        popt,pcov = curve_fit( expFunc, bvals, SEM, p0=guess, maxfev = 20000)
        S, A, tau = popt
        tau = int(tau)
        mu = np.mean(ts[::tau])
        jsonElem = {'numVals':ts.shape[0],'mu':mu ,'err':S, 'tau':tau}

        plt.scatter(bvals,SEM)
        plt.plot(bvals,expFunc(bvals, *popt),'r-',label=f"S_inf={S:.2f},tau={tau:.2f}")
        plt.legend()
        plt.title(f"{out} Block Avg")
        plt.savefig(f'{out}_fit.png')
        plt.clf()

    return SEM,jsonElem

def blockAvg( ts, minBlockSize=1, maxBlockSize=50, doPlot=True, out="bse" ):
    n = len(ts)
    jsonElem = {}
    assert maxBlockSize <= int(n/4), f"!maxBlockSize >= {n/4}"

    SEM = np.zeros(maxBlockSize-minBlockSize)
    for j,blockSize in enumerate(range(minBlockSize,maxBlockSize)):
        nBlocks = int(n/blockSize)
        blockMean = np.zeros(nBlocks)
        truncTs = ts[:nBlocks*blockSize]
        for i in range(nBlocks):
            st = i*blockSize
            en = st+blockSize
            blockMean[i] = truncTs[st:en].mean()
        meanBlockMean = blockMean.mean()
        SEM[j] = np.std(blockMean) / np.sqrt(nBlocks)

    if(doPlot == True):
        bvals = np.arange(minBlockSize,maxBlockSize)
        guess = [SEM[-1], SEM[-1] - SEM[0], 10.0]
        popt,pcov = curve_fit( expFunc, bvals, SEM, p0=guess, maxfev = 20000)
        S, A, tau = popt
        tau = int(tau)
        mu = np.mean(ts[::tau])
        jsonElem = {'numVals':ts.shape[0],'mu':mu ,'err':S, 'tau':tau, 'maxB':maxBlockSize}
        
        plt.scatter(bvals,SEM)
        plt.plot(bvals,expFunc(bvals, *popt),'r-',label=f"S_inf={S:.2f},tau={tau:.2f}")
        plt.legend()
        plt.title(f"{out} Block Avg")
        plt.savefig(f'{out}_fit.png')
        plt.clf()

    return SEM,jsonElem
