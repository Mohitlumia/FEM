
import numpy as np
import sys
sys.path.append(r'D:\GitHub Repositories\FEM\Stage2')
from node import BarNode1D
from assembly import GlobalStiffnessMatrix
from element import BarElement1D

class BarMesh1D:
    def __init__(self,length=10.0,number_of_elements=10):
        self.length = length
        self.number_of_elements = number_of_elements
        self.K_global = GlobalStiffnessMatrix(number_of_nodes=number_of_elements+1)
    
    def create_mesh(self):
        # Create nodal coordinates
        self.nodes = np.linspace(0,self.length,self.number_of_elements+1)

        # Create elements and add to global stiffness matrix
        for i in range(self.number_of_elements):

            # create nodes
            node1 = BarNode1D(x=self.nodes[i],id=i)
            node2 = BarNode1D(x=self.nodes[i+1],id=i+1)

            # create elements
            element = BarElement1D(node1,node2)

            # add element stiffness to global stiffness matrix
            self.K_global.add_element(element)
