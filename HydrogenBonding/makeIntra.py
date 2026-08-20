#!/usr/bin/env python3
import numpy as np
import sys

hbAll = sys.argv[1]
hbInter = sys.argv[2]
out = sys.argv[3]

x1 = np.loadtxt(hbAll,comments=['#','@'])
x2 = np.loadtxt(hbInter,comments=['#','@'])
x3 = x1 - x2
np.savetxt(out,x3)
