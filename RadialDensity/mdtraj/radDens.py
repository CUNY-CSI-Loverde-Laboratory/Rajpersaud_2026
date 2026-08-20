#!/usr/bin/env python3
import mdtraj as md
import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm
import sys

def radDens(top,traj,out):
    ##Program taken from: https://mattermodeling.stackexchange.com/q/4578
    trjObj = md.load(traj,top=top)
    print(trjObj)
    maxR = trjObj.unitcell_lengths[0,0]/2
    nFrames = trjObj.xyz.shape[0]
    nSlice = 50
    step = maxR/nSlice
    sel = trjObj.top.select("not resname WT4 TIP3 W")
    df = np.zeros((nFrames,2,nSlice))
    
    pbar = tqdm(total=nFrames, desc="Overall Process")
    for i,frame in enumerate(trjObj.xyz[-nFrames:]):
        xyz = frame[sel]
        com = np.average(frame, axis=0)
        vecs = xyz - com
        d = np.linalg.norm(vecs, axis=1)
        counts, radii = np.histogram(d,bins=np.linspace(step,maxR,nSlice+1))
        df[i,1] = counts
        pbar.update(1)

    shellVol = (4/3) * np.pi * ( radii[1:]**3 - radii[:-1]**3 )
    df[:,1] = df[:,1] / shellVol
    shellDist = (radii[:-1] + radii[1:])/2
    df[:,0] = shellDist
    
    np.save(f"{out}.npy",df)
    return df

if __name__ == "__main__":
    top = sys.argv[1]
    traj = sys.argv[2]
    out = sys.argv[3]
    radDens(top,traj,out)
