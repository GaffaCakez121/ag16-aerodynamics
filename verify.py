from pathlib import Path
import csv, hashlib, subprocess, sys
import numpy as np
root=Path(__file__).resolve().parent
src=root
def read(name):
    return np.loadtxt(src/name,delimiter=',',skiprows=1)
def check_foil():
    x=read('xfoil.csv')
    exp=read('experiment.csv')
    angle,lift,drag=exp[exp[:,1].argmax()]
    cl,cd=[np.interp(angle,x[:,0],q) for q in x.T[1:]]
    print('AG16 L/D at',angle,cl/cd,lift/drag)
    assert abs(cl/cd-19.6)<.1 and abs(lift/drag-8.6)<.1
    ep=read('kepsilonstarccm.csv')
    om=read('komegastarccm.csv')
    assert np.array_equal(ep[:,0],om[:,0])
    print('STAR-CCM+ lift differences',ep[:,1]-om[:,1])

if __name__=='__main__':
    check_foil()
