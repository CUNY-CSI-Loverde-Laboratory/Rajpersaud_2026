#!/usr/bin/env python3
import sys,os
import numpy as np
import glob,json
sys.path.append('/media/taniaraj/DATA/datasets/')
from mylibrary import blockAvg,expFunc,doPymbar

def main():
    fileList = sorted(glob.glob("../../xvgFiles/*chiralSirah*run[1-3].xvg"))
    minB = 1
    maxB = 100
    nframes = 2000

    try:
        with open('errors.json', 'r') as inFile:
            toJson = json.load(inFile)
    except:
        toJson = {}

    for f in fileList:
        print(f)
        out = os.path.basename(f).split('.xvg')[0]
        data = np.loadtxt(f,comments=['@','#'],usecols=[1])
        print(data.shape)
        sem,jsonElem = blockAvg(data[-nframes:,],minBlockSize=minB,maxBlockSize=maxB,out=out)
        jsonElem['numFrames'] = data.shape[0]
        toJson[out] = jsonElem
    
    with open("errors.json", "w") as outfile:
        json.dump(toJson, outfile, indent=4)

if __name__ == "__main__":
    main()
