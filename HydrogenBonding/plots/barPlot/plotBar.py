#!/usr/bin/env python3.10
import os
import sys
import numpy as np
import glob
import pyblock
import matplotlib.pyplot as plt
from dataConfig import * #dataSets3, args3
dataSets = dataSets5
args = args5
# Set the global font size
plt.rc('font', size=16)

if __name__ == "__main__":
    f = plt.figure()
    globalData = []
    globalErr = []
    ## Iterate over independent systems (trajectories)
    for key in dataSets:
        out = key
        tmp = dataSets[key]
        ## Look over datasets in dataConfig
        pthList = ["../../" + t for t in tmp]
        print(pthList)
        localData = []
        localErr = []
        for pth in pthList:
            tmp = np.loadtxt(pth,comments=['#'],usecols=[1])
            ## Use only lastN rows of data
            tmp = tmp[-args['lastN']:]
            ## Sum over columns if multi-dim (intra Hbonds)
            if len(tmp.shape) > 1:
                tmp = tmp.sum(axis=1)
            print(tmp.shape)
            localData.append(tmp)
            ## Block averaging over individual timeseries
            rbData = pyblock.blocking.reblock(tmp)
            opt = pyblock.blocking.find_optimal_block(len(tmp), rbData)
            if(isinstance(opt[0], float)):
                localErr.append(np.std(tmp))
                txterr="std"
            else:
                localErr.append(rbData[opt[0]].std_err)
                txterr="pyblock"

        d = [ np.mean(x) for x in localData ]
        e = [ np.mean(x) for x in localErr ]
        #sem = np.std(d, ddof=1) / np.sqrt(len(d))
        ## Average the indivdual internal errors to get a "mean internal error."
        globalData.append(np.mean(d))
        globalErr.append(np.mean(e))

    print(globalData, globalErr)
    plt.bar(args['xlabel'],globalData,yerr=globalErr,capsize=5,color=args['clist'],label=txterr)
    #plt.bar(args['xlabel'],globalData,color=args['clist'])
    plt.title(args['title'])
    plt.ylabel("<HB>",fontsize=20)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{args['out']}.png",dpi=300)

exit()
