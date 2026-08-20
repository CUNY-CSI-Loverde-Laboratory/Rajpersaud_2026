#!/usr/bin/env python3
import numpy as np
import matplotlib.pyplot as plt
import glob
import os

sysList = ['pkg','pka','pkl','pkkg','pkka','pkkl']
for s in sysList:
    files = sorted(glob.glob(f"../../datFiles/*{s}*SIRAH-L*_pep.dat"))
    out = os.path.basename(files[0]).split('_run')[0]
    dataList = []
    for f in files:
        print(f)
        x = np.loadtxt(f)
        data = x[1:,1:]
        dataList.append(data)
    xAxis = x[0,1:]
    yAxis = x[1:,0]
    data = np.stack(dataList)
    data = data.mean(axis=0)
    print(data.shape,xAxis.shape,yAxis.shape)
    
    ## Plot heat map of 2D density map
    plt.figure(figsize=(5, 10))
    img = plt.imshow(data, cmap='viridis', interpolation='nearest',vmin=0,vmax=30)
    plt.colorbar(img)
    plt.xticks(range(0,35,5),xAxis[::5])
    plt.yticks(range(0,70,5),yAxis[::5])
    plt.xlabel("Radial Length/(nm)")
    plt.ylabel("Axis direction")
    plt.title(f"{out}")
    plt.savefig(f'pngFiles/{out}_avgMap.png')
    plt.clf()
    plt.close()
    
    continue
    ## Plot estimated radial density profile
    mask = (x[1:,0] == 0)
    i = np.where(mask)
    plt.figure()
    plt.plot(x[i].reshape(-1))
    plt.xticks(range(0,35,5),xAxis[::5])
    plt.xlabel("Radial Length/(nm)")
    plt.ylabel("Number Density/($nm^3$)")
    plt.title(f'{out}')
    plt.savefig(f'pngFiles/{out}_profile.png',dpi=200)
    plt.clf()
    plt.close()
