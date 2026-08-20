#!/usr/bin/env python3
import sys,os
import numpy as np
import glob,json
sys.path.append('../../../')
from mylibrary import blockAvg,expFunc

def main():
    fileList = sorted(glob.glob("../../*_sheet.out"))
    minB = 1 # min block size
    maxB = 100 # max block size
    nframes = 1000 #use the last nFrames (rows in dataset)

    try:
        with open('errors.json', 'r') as inFile:
            toJson = json.load(inFile)
    except:
        toJson = {}

    for f in fileList:
        print(f)
        out = os.path.basename(f).split('.out')[0]
        data = np.loadtxt(f,comments=['@','#'],usecols=[1,2])
        ## cpptraj ss results are reported as fractions (scale of 1.00). Convert to percentage.
        data = data.sum(axis=1)*100
        print("RAW data:",data.shape)
        sem,jsonElem = blockAvg(data[-nframes:,],minBlockSize=minB,maxBlockSize=maxB,out=out)
        toJson[out] = jsonElem
    
    with open("errors.json", "w") as outfile:
        json.dump(toJson, outfile, indent=4)

if __name__ == "__main__":
    main()
