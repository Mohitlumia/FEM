
import numpy as np

class BoundaryCondition:
    def __init__(self, nodes=2):
        self.nodes = nodes
        self.U = np.full((nodes,), np.nan)
        self.F = np.full((nodes,), np.nan)

    def apply_force(self, node_id, value):
        if node_id < self.nodes:
            self.F[node_id] = value
        else:
            print(f"Node ID {node_id} is out of bounds for the number of nodes {self.nodes}.")
    
    def apply_displacement(self, node_id, value):
        if node_id < self.nodes:
            self.U[node_id] = value
        else:
            print(f"Node ID {node_id} is out of bounds for the number of nodes {self.nodes}.")
