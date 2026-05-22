'''
This file contains the definition of the BarElement1D class, which represents a 1D bar element.
'''

import numpy as np

class BarElement1D:
    def __init__(self,node1,node2,A=1,E=1):
        self.node1 = node1
        self.node2 = node2
        self.L = node2.x - node1.x
        self.K = (A*E/self.L)*np.array([[1,-1],[-1,1]])
