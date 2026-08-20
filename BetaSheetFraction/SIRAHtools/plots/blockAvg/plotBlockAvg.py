#!/usr/bin/env python3
import sys,os
import numpy as np
import glob,json
sys.path.append('../../../')
from mylibrary import blockAvg,expFunc

def main():
    fileList = sorted(glob.glob("../../*run[1-3].xvg"))
    minB = 1 # min block size
    maxB = 100 # max block size
    nframes = 10000 # Use the last nFrames (rows) of dataset

    try:
        with open('errors.json', 'r') as inFile:
            toJson = json.load(inFile)
    except:
        toJson = {}

    for f in fileList:
        print(f)
        out = os.path.basename(f).split('.xvg')[0]
        data = np.loadtxt(f,comments=['@','#'],usecols=[2])
        t0 = data.shape[0] - nframes
        sem,jsonElem = blockAvg(data[t0:,],minBlockSize=minB,maxBlockSize=maxB,out=out)
        toJson[out] = jsonElem
    
    with open("errors.json", "w") as outfile:
        json.dump(toJson, outfile, indent=4)

if __name__ == "__main__":
    main()
    