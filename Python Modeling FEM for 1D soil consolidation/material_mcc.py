import numpy as np

class MCCMaterial:
    def __init__(self, M, lam, kap, e0):
        self.M = M
        self.lam = lam
        self.kap = kap
        self.e0 = e0

    def bulk_modulus(self, p):
        return p * (1 + self.e0) / self.kap

    def mv(self, p):
        return (self.lam - self.kap) / ((1 + self.e0) * p)

    def yield_check(self, p, pc):
        return p >= pc

    def plastic_update(self, p, pc, deps_v):
        pc_new = pc * np.exp(deps_v / (self.lam - self.kap))
        return pc_new