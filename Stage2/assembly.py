'''
This file contains the definition of the GlobalStiffnessMatrix class, which represents the global stiffness matrix of a finite element model.
'''

import numpy as np

class GlobalStiffnessMatrix:
    def __init__(self,number_of_nodes=2):
        self.K = np.zeros((number_of_nodes,number_of_nodes))

    def add_element(self,element):
        node1_index = element.node1.id
        node2_index = element.node2.id
        self.K[node1_index,node1_index] += element.K[0,0]
        self.K[node1_index,node2_index] += element.K[0,1]
        self.K[node2_index,node1_index] += element.K[1,0]
        self.K[node2_index,node2_index] += element.K[1,1]
