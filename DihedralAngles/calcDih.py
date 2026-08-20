#!/usr/bin/env python3.10
import numpy as np
import sys
import MDAnalysis as mda
from MDAnalysis.analysis.dihedrals import Ramachandran

def calcDih(uSel):
    r = Ramachandran(uSel.atoms, c_name='GO', n_name='GN', ca_name='GC',
                 check_protein=False).run()
    return(r.angles.shape)

if __name__ == "__main__":
    with open("batch.in", 'r') as inFile:
        for line in inFile:
            if line[0] != '#':
                print(line)
                pth = line.split()[0]
                ## For SIRAH-DL model, make sure GD-->GC in psf file 
                top = pth + "prod_nw_bm.pdb" #"whole_nw.tpr"
                traj = pth + "prod_nw_bm.xtc" #"whole_nw.xtc"
                out = f"{line.split()[1]}_{line.split()[2]}"
                aO, aN, aC = line.split()[3:6]
                try:
                    u = mda.Universe(top,traj)
                except Exception as e:
                    print(f"Something went wrong:\n{e}")
                    continue
                r = Ramachandran(u.atoms, c_name=aO, n_name=aN, ca_name=aC,\
                        check_protein=False).run()
                np.save(f'{out}.npy',r.angles)
