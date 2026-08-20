#!/usr/bin/env python3
import numpy as np
import os
import math
import matplotlib.pyplot as plt
import glob

def angle2XY(data):
    X = np.cos(data)
    Y = np.sin(data)
    XY = np.hstack((X,Y))
    
    return XY

def calcCMD1(X1,X2):
    C1 = np.cov(X1)
    C2 = np.cov(X2)
    F1 = np.linalg.norm(R1, ord='fro')
    F2 = np.linalg.norm(R2, ord='fro')

    return( 1 - ( np.trace( np.dot(C1,C2) ) / (F1*F2) ))

def calcCMD(X1,X2):
    R1 = X1 @ X1.T #np.corrcoef(X1)
    R2 = X2 @ X2.T #np.corrcoef(X2)
    F1 = np.linalg.norm(R1, ord='fro')
    F2 = np.linalg.norm(R2, ord='fro')

    return( 1 - ( np.trace( np.dot(R1,R2) ) / (F1*F2) ))

def test():
    X1 = np.random.randn(2, 5)
    X2 = np.random.randn(2, 5)
    X3 = 3 * X2 + 2 * X1
    X4 = 5 * X2 + 3 * X1

    #angle2Xy(X1)
    print( "Random overlap: ", calcCMD(X1,X2) )
    print( "Full overlap: ", calcCMD(X1,X1) )
    print( "Moderate overlap:", calcCMD(X2,X3) )
    print( "Significant overlap:", calcCMD(X3,X4) )

if __name__ == "__main__":
    sysList = ['kg_eg','ka_ea','kl_el','kkg_eeg','kka_eea','kkl_eel']
    avgList = []
    for s in sysList:
        Xpair = []
        filePairs = [f"csvFiles/*{s}*SIRAH-DL*.csv",f"csvFiles/*{s}*SIRAH-L*.csv"]
        for f in filePairs:
            file = glob.glob(f)[0]
            x = np.loadtxt(file,delimiter=',')
            Xpair.append(x)

        print(filePairs) 
        cmd = calcCMD(Xpair[0],Xpair[1])
        avgList.append(cmd)
        print(cmd)
    print(np.array(avgList).mean(),np.array(avgList).std())

