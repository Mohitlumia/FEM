

import numpy as np

# properties of the 1D bar element
A = 1 # cross-sectional area
E = 1 # Young's modulus

# define 1D Beam element

e = np.array([0,1])
L = e[1]-e[0] # length of the element

# stifness metrix of 1D beam element

K = A*E/L * np.array([[1,-1],[-1,1]])

# displacement vector

U = np.array([np.nan, np.nan])

# force vector

F = np.array([np.nan, np.nan])

# Boundary Conditions

U[0] = 0
F[1] = 10


# Solution

# Step 1: matrix partitioning or reduction method
#         remove rows and colums of which boundary conditions (Displacements) are given

free = np.isnan(U) # free nodes
constrained = ~free # contrained nodes

K_ff = K[np.ix_(free, free)] # keep rows and colums which are free
K_fc = K[np.ix_(free, constrained)] # keep rows and colums which are free


F_f = F[np.ix_(free)]
U_c = U[np.ix_(constrained)]


# Step 2: slove for U_f
#         K_ff @ U_f + K_fc @ U_c = F_f
rhs = F_f - K_fc @ U_c
U_f = np.linalg.solve(K_ff, rhs)

# assemble full displacement vector
U_full = np.zeros(len(U))
U_full[constrained] = U_c
U_full[free] = U_f

print("Displacements:")
print(U_full)

# recover reactions
F_full = K @ U_full

print("Forces/Reactions:")
print(F_full)
