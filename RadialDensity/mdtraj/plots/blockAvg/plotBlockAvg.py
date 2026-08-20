#!/usr/bin/env python3
import sys,os
import numpy as np
import glob,json
sys.path.append('/media/taniaraj/DATA/datasets/')
from mylibrary import blockAvg,expFunc,tanh_profile,getWidth


def main():
    fileList = sorted(glob.glob("../../npyFiles/*M3A*.npy"))
    minB = 1
    maxB = 60
    nframes = 2500

    try:
        with open('errors.json', 'r') as inFile:
            toJson = json.load(inFile)
    except:
        toJson = {}

    for f in fileList:
        print(f)
        key = os.path.basename(f).split('.npy')[0]
        data = np.load(f)[-nframes:]
        print(data.shape)
        width,err = getWidth(data[:,1], data[0,0], data.shape[2])
        sem,jsonElem = blockAvg(width,minBlockSize=minB,maxBlockSize=maxB,out=key)
        toJson[key] = jsonElem
        print(key)

    with open("errors.json", "w") as outfile:
        json.dump(toJson, outfile, indent=4)

if __name__ == "__main__":
    main()
