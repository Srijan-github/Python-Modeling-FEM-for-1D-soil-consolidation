import matplotlib.pyplot as plt
import numpy as np

def plot_results(z, u, eps_v, settlement, pc):
    z_rev = -z  # for plotting depth downward

    plt.figure()
    plt.plot(u, z_rev)
    plt.xlabel("Pore Pressure (Pa)")
    plt.ylabel("Depth (m)")
    plt.title("Pore Pressure vs Depth")
    plt.grid()

    plt.figure()
    plt.plot(settlement)
    plt.xlabel("Time Step")
    plt.ylabel("Settlement (m)")
    plt.title("Settlement vs Time")
    plt.grid()

    plt.figure()
    plt.plot(eps_v, z_rev)
    plt.xlabel("Volumetric Strain")
    plt.ylabel("Depth (m)")
    plt.title("Strain Profile")
    plt.grid()

    plt.figure()
    plt.plot(pc, z_rev)
    plt.xlabel("Preconsolidation Pressure")
    plt.ylabel("Depth (m)")
    plt.title("Yield Surface Evolution")
    plt.grid()

    plt.show()