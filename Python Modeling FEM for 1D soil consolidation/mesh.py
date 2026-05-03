import numpy as np

def create_mesh(L, N):
    z = np.linspace(0, L, N)
    elements = [(i, i+1) for i in range(N-1)]
    return z, elements