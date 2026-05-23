
import numpy as np
from node import BarNode1D as Node
from element import BarElement1D
from assembly import GlobalStiffnessMatrix
from boundary_condition import BoundaryCondition as BC

# Create nodes
n1 = Node(x=0, id=0)
n2 = Node(x=1, id=1)
n3 = Node(x=2, id=2)

# Create elements
e1 = BarElement1D(node1=n1, node2=n2)
e2 = BarElement1D(node1=n2, node2=n3)

# Assemble global stiffness matrix
K_global = GlobalStiffnessMatrix(number_of_nodes=3)
K_global.add_element(e1)
K_global.add_element(e2)

# Apply boundary conditions
bc = BC(nodes=3)
bc.apply_force(node_id=2, value=10)
bc.apply_displacement(node_id=0, value=0)

# reduce the system of equations
free = np.isnan(bc.U) # free nodes
constrained = ~free # contrained nodes

K_ff = K_global.K[np.ix_(free, free)] # keep rows and colums which are free
K_fc = K_global.K[np.ix_(free, constrained)] # keep rows and colums which are free

F_f = bc.F[np.ix_(free)]
F_f = np.nan_to_num(F_f, nan=0) # replace nan with 0 for free nodes
U_c = bc.U[np.ix_(constrained)]

# solve for U_f
rhs = F_f - K_fc @ U_c
U_f = np.linalg.solve(K_ff, rhs)

# assemble full displacement vector
U_full = np.zeros(len(bc.U))
U_full[constrained] = U_c
U_full[free] = U_f

# print results
print("Global Stiffness Matrix:")
print(K_global.K)
print("Displacements:")
print(U_full)
print("Forces:")
F_full = K_global.K @ U_full
print(F_full)
