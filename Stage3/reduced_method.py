
import numpy as np


class ReducedSystem:

    def __init__(self, K_global, bc):
        self.K_global = K_global
        self.bc = bc
        self.U_full = np.zeros(len(self.bc.U))
    
    def solve(self):

        # reduce the system of equations
        free = np.isnan(self.bc.U) # free nodes
        constrained = ~free # contrained nodes

        K_ff = self.K_global.K[np.ix_(free, free)] # keep rows and colums which are free
        K_fc = self.K_global.K[np.ix_(free, constrained)] # keep rows and colums which are free

        F_f = self.bc.F[np.ix_(free)]
        F_f = np.nan_to_num(F_f, nan=0) # replace nan with 0 for free nodes
        U_c = self.bc.U[np.ix_(constrained)]

        # solve for U_f
        rhs = F_f - K_fc @ U_c
        U_f = np.linalg.solve(K_ff, rhs)

        # assemble full displacement vector
        self.U_full[constrained] = U_c
        self.U_full[free] = U_f
