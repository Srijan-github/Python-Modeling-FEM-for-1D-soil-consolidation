import numpy as np

def assemble_matrices(N, dz, Cv):
    K = np.zeros((N, N))
    M = np.zeros((N, N))

    for i in range(N-1):
        k_local = Cv / dz * np.array([[1, -1], [-1, 1]])
        m_local = dz / 6 * np.array([[2, 1], [1, 2]])

        K[i:i+2, i:i+2] += k_local
        M[i:i+2, i:i+2] += m_local

    return M, K


def apply_bc(u):
    u[0] = 0          # drained top
    u[-1] = u[-2]     # no flow bottom
    return u


def solve_consolidation(z, elements, material, params):
    N = len(z)
    dz = z[1] - z[0]

    # parameters
    k = params["k"]
    gamma_w = params["gamma_w"]
    dt = params["dt"]
    steps = params["steps"]
    sigma = params["sigma"]

    # initial fields
    u = np.ones(N) * params["u0"]
    p = sigma - u
    pc = np.ones(N) * params["pc0"]
    eps_v = np.zeros(N)

    settlement = []

    for step in range(steps):
        # update Cv locally (use average)
        mv = material.mv(np.maximum(p, 1e-5))
        Cv = k / (mv * gamma_w)
        Cv_avg = np.mean(Cv)

        M, K = assemble_matrices(N, dz, Cv_avg)

        A = M + dt * K
        b = M @ u

        u_new = np.linalg.solve(A, b)
        u_new = apply_bc(u_new)

        # update stresses
        p_new = sigma - u_new

        # strain + plasticity
        for i in range(N):
            dp = p_new[i] - p[i]

            K_bulk = material.bulk_modulus(max(p[i], 1e-5))
            deps = dp / K_bulk

            if material.yield_check(p_new[i], pc[i]):
                pc[i] = material.plastic_update(p_new[i], pc[i], deps)

            eps_v[i] += deps

        u = u_new.copy()
        p = p_new.copy()

        # settlement
        s = np.sum(eps_v) * dz
        settlement.append(s)

    return u, p, pc, eps_v, settlement