#!/usr/bin/env python3.10
import numpy as np
import sys
import MDAnalysis as mda

def calcRg(uSel):
    arr = []
    for ts in u.trajectory:
        rg = uSel.radius_of_gyration()
        arr.append(rg)
        #print(F"frame = {ts.frame},Rgyr = {rg}")
    return(np.array(arr))

def calc40(u):
    ## Wrapper function to isolate the individual peptides based
    ## on residue count (each peptide is a 30-mer).
    arr = []
    print("Calculating Rg for each peptide...")
    for i in range(40):
        print(i,end=" ",flush=True)
        st = (i * 30) + 1
        en = st + 29
        uSel = u.atoms.residues[st:en]
        print(st,en,uSel)
        rgList = calcRg(uSel)
        arr.append(rgList)
    rg2d = np.vstack(arr)
    print("rg2d shape:",rg2d.shape)
    return(rg2d)

if __name__ == "__main__":
    top = sys.argv[1]
    traj = sys.argv[2]
    out = sys.argv[3]
    print(out,flush=True)
    u = mda.Universe(top,traj)
    rg2d = calc40(u)
    np.savetxt(out+".csv",rg2d.T,delimiter=',')
    
    exit()
    ## Swap out the above chunk w/ below chunk if
    ## you dont like using the ./jobBatch.sh method.
    with open("batch.in", 'r') as inFile:
        for line in inFile:
            if line[0] != '#':
                print(line)
                pth = line.split()[0]
                top = pth + "whole_nw.gro"
                traj = pth + "whole_nw.xtc"
                out = f"{line.split()[1]}_{line.split()[2]}"
                u = mda.Universe(top,traj) 
                print(u)
                rg2d = calc40(u)
                np.savetxt(out+".csv",rg2d.T,delimiter=',')
