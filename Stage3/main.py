import numpy as np

import sys
sys.path.append(r'D:\GitHub Repositories\FEM\Stage2')

from mesh import BarMesh1D
from boundary_condition import BoundaryCondition as BC
from reduced_method import ReducedSystem

# Define domain
length = 10.0
test_elements = np.array([1,2,10,100])

# last node displacement, stain and stress for each test case
displacement = []
strain = []
stress = []

# Create mesh in domain of given number of elements

for num_elements in test_elements:
    mesh = BarMesh1D(length=length, number_of_elements=num_elements)
    mesh.create_mesh()

    # Define boundary conditions
    first_node = 0
    last_node = num_elements

    bc = BC(nodes=num_elements+1)
    bc.apply_displacement(node_id=first_node, value=0.0) # fixed at first node
    bc.apply_force(node_id=last_node, value=10.0) # force at last node

    # Solve system of equations using reduced method
    reduced_system = ReducedSystem(mesh.K_global, bc)
    reduced_system.solve()

    # Calculate Strain and Stress
    u1 = reduced_system.U_full[-2]
    u2 = reduced_system.U_full[-1]

    strain_ = 1 - (u2-u1)/(length/num_elements)
    stress_ = strain # Assuming Young's modulus of 1 for simplicity

    displacement.append([u1, u2])
    strain.append(strain_)
    stress.append(stress_)

    
print("Displacement at last node for each test case:", displacement)
print("Strain for each test case:", strain)
print("Stress for each test case:", stress)

