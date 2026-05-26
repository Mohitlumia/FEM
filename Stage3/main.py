import numpy as np
import matplotlib.pyplot as plt

import sys
sys.path.append(r'D:\GitHub Repositories\FEM\Stage2')

from mesh import BarMesh1D
from boundary_condition import BoundaryCondition as BC
from reduced_method import ReducedSystem

# Define domain
length = 10.0
test_elements = np.array([1,2,10,100,500]) # number of elements to test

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
    bc.apply_force(node_id=last_node, value=2) # force at last node
    
    # apply distributed force at each node
    force_per_length = 1
    force_at_node = (length/num_elements)*force_per_length

    for i in range(1,num_elements):
        bc.apply_force(node_id=i, value=force_at_node)

    # Solve system of equations using reduced method
    reduced_system = ReducedSystem(mesh.K_global, bc)
    reduced_system.solve()

    # Calculate Strain and Stress at fixed position
    strain_ = (reduced_system.U_full[1]-reduced_system.U_full[0])/(length/num_elements) - 1 # Assuming linear strain for simplicity
    stress_ = strain_ # Assuming Young's modulus of 1 for simplicity

    displacement.append(reduced_system.U_full[-1])
    strain.append(strain_)
    stress.append(stress_)


# Plot results

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(test_elements, displacement, marker='o')
plt.title('Displacement at Last Node vs Number of Elements')
plt.xlabel('Number of Elements')
plt.ylabel('Displacement at Last Node') 
#plt.xscale('log')
plt.grid()
plt.subplot(1, 2, 2)
plt.plot(test_elements, stress, marker='o')
plt.title('Stress in First Element vs Number of Elements')
plt.xlabel('Number of Elements')
plt.ylabel('Stress')
#plt.xscale('log')
plt.grid()
plt.tight_layout()
plt.show()
