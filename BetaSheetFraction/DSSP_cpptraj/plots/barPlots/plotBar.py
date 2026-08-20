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
ff='C36m-DL'

## NOTE: Erros taken from the block averging results in the other folder
with open('../blockAvg/errors.json', 'r') as file:
    data = json.load(file)

sysMu = [] # mean
sysErr = [] # error
for s in sysList:
    files = sorted(glob.glob(f"../../outFiles/*{s}*{ff}*run[1-3]_sheet.out"))
    runMu = np.zeros(len(files))
    runErr = np.zeros(len(files))
    for i,f in enumerate(files): #iterate over replicates
        key = os.path.basename(f).split('.out')[0]
        runMu[i] = data[key]['mu']
        runErr[i] = data[key]['err']
    sysMu.append(np.mean(runMu)) # reported mean
    sysErr.append(np.sqrt((runErr**2).sum())/len(key)) # reported error

cDict = {'SIRAH-DL':["#FF0000","#BE0000","#800000"]*3,\
        'SIRAH-L':["#00FF2A","#00BE1C","#008010"]*3,\
        'C36m-DL':["#2600FF","#1900BE","#0D0080"]*3,\
        'C36m-L':["#7b02cc","#5a0197","#3a0065"]*3,\
        'SIRAH-DL-BM':["#333333","#555555","#999999"]*3}

plt.bar(sysList,sysMu,yerr=sysErr,capsize=5,color=cDict[ff])
plt.title("Avg β-Sheet %")
plt.ylabel("β-Sheet %")
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.savefig(f"{ff}.png",dpi=300)
