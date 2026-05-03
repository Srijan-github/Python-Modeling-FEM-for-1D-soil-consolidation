from mesh import create_mesh
from material_mcc import MCCMaterial
from fem_solver import solve_consolidation
from postprocess import plot_results

# geometry
L = 3.0
N = 50

z, elements = create_mesh(L, N)

# material (MCC)
material = MCCMaterial(
    M=1.2,
    lam=0.2,
    kap=0.05,
    e0=0.8
)

# parameters
params = {
    "k": 1e-9,
    "gamma_w": 9.81e3,
    "dt": 0.05,
    "steps": 200,
    "sigma": 100e3,
    "u0": 80e3,
    "pc0": 90e3
}

# solve
u, p, pc, eps_v, settlement = solve_consolidation(
    z, elements, material, params
)

# postprocess
plot_results(z, u, eps_v, settlement, pc)