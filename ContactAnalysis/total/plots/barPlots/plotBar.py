#!/usr/bin/env python3
import numpy as np
import json, os
import glob
import matplotlib.pyplot as plt

try:
    with open('../blockAvg/errors.json', 'r') as inFile:
        jsonFile = json.load(inFile)
except:
    print('Failed to load in JSON file')
    exit()

meanList = []
errList = []
sysList = ['kg_eg','ka_ea','kl_el','kkg_eeg','kka_eea','kkl_eel']
ffList = ['C36m-DL','C36m-L','SIRAH-L','SIRAH-DL']

for s in sysList:
    for ff in ffList:
        fileList = sorted(glob.glob(f"../../xvgFiles/*{s}*{ff}*"))
        keys = [os.path.basename(f) for f in fileList]
        means = [jsonFile[k]['mu'] for k in keys]
        errs = np.array([jsonFile[k]['err'] for k in keys])
        meanList.append(np.mean(means))
        errList.append(np.sqrt((errs**2).sum())/len(keys))

xLabels = [s+'_'+f for s in sysList for f in ffList]
cList = ['blue','purple','green','red']
plt.bar(xLabels,meanList,yerr=errList,capsize=3,color=cList*len(sysList))
plt.ylabel('Average Backbone Contacts')
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.savefig('totalBar.png',dpi=300)
