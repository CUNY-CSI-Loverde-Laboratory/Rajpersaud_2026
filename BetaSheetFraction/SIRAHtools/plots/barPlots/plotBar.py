#!/usr/bin/env python3.10
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import glob,json

# Set the global font size
plt.rc('font', size=16)
f = plt.figure()
sysList = ["kg_eg","ka_ea","kl_el","kkg_eeg","kka_eea","kkl_eel"]
ff='SIRAH-DL'

with open('../blockAvg/errors.json', 'r') as file:
    data = json.load(file)

sysMu = [] # mean
sysErr = [] # error
for s in sysList:
    files = sorted(glob.glob(f"../../xvgFiles/*{s}*{ff}*run[1-3].xvg"))
    runMu = np.zeros(len(files))
    runErr = np.zeros(len(files))
    for i,f in enumerate(files): # interate over replicates
        key = os.path.basename(f).split('.xvg')[0]
        runMu[i] = data[key]['mu']
        runErr[i] = data[key]['err']
    sysMu.append(np.mean(runMu)) # reported mean
    sysErr.append(np.sqrt((runErr**2).sum())/len(key)) # reported error

cDict = {'SIRAH-DL':["#FF0000","#BE0000","#800000"]*3,\
        'SIRAH-L':["#00FF2A","#00BE1C","#008010"]*3 }
plt.bar(sysList,sysMu,yerr=sysErr,capsize=5,color=cDict[ff])
plt.title("Avg β-Sheet %")
plt.ylabel("β-Sheet %")
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.savefig(f"{ff}.png",dpi=300)
