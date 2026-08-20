import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
from scipy.ndimage.filters import gaussian_filter
from scipy.stats import kde
    
def cal_2d(x,y,temp,R,pmf_max,bin_val,r_val):

    H, xedges, yedges = np.histogram2d(x,y,density=True,bins=(bin_val,bin_val),range=([-1*r_val,r_val],[-1*r_val,r_val])) #[PC1,PC2] [x,y]

    stepx = xedges[1]-xedges[0]
    stepy = yedges[1]-yedges[0]
    xx, yy = np.mgrid[xedges.min():xedges.max():stepx,yedges.min():yedges.max():stepy]
    pos = np.dstack((xx, yy))

    pmax = 0
    for i in H:
        p = i.sum()
        if p >=pmax:
            pmax = p
    print("Found pmax = ",pmax)

    #Convert probabilities in H into energy values:
    for i in range(len(H)):
        for j in range(len(H.T)):
            if H[i,j]!=0:
                H[i,j]=-R*temp*np.log(H[i,j]/pmax)
            else:
                H[i,j]=pmf_max

	#print(" xedges, yedges, H = ",(H, xedges, yedges))	
    return xedges,yedges,pos,H

def plotEmap(df,bins,range_val,_cmap="gray"):
    
    xedges, yedges,pos,H = cal_2d(df[0],df[1],310,0.001987,6.0,bins,range_val) ##
    smoothing_factor = 0.6
    H = gaussian_filter(H,smoothing_factor)     
    plot = plt.contourf(pos[:,:,0],pos[:,:,1],H,extend='max',cmap=_cmap) #plasma
    plt.axhline(y = 0, color = 'black', linestyle = '-')
    plt.axvline(x = 0, color = 'black', linestyle = '-')

    cbar = plt.colorbar(plot, pad = 0.01, aspect = 35)
    cbar.set_label('kcal/mol',rotation=90,labelpad=5,fontsize=25)
    cbar.ax.tick_params(labelsize=20)
    cbar.minorticks_on()

    return plot
