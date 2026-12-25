"""Solve the 1D heat equation  u_t = alpha * u_xx  with finite differences.

Rod of length 1, both ends kept at temperature 0,
starting temperature u(x, 0) = sin(pi * x).
Exact answer: u(x, t) = exp(-alpha * pi**2 * t) * sin(pi * x)

Usage:
    python3 heat.py                                   # r = 0.4, T = 0.1
    python3 heat.py 0.6 0.03 unstable_result.png      # r, final time, file name
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")  # save pictures to files, no window needed
import matplotlib.pyplot as plt

# Settings you can change from the command line
r = float(sys.argv[1]) if len(sys.argv) > 1 else 0.4
T = float(sys.argv[2]) if len(sys.argv) > 2 else 0.1
filename = sys.argv[3] if len(sys.argv) > 3 else "explicit_result.png"

alpha = 1.0          # how fast heat spreads
L = 1.0              # length of the rod
nx = 51              # number of grid points

dx = L / (nx - 1)    # distance between grid points
x = np.linspace(0, L, nx)

# r = alpha*dt/dx^2 must be <= 0.5 for the explicit method to be stable
dt = r * dx**2 / alpha
nt = int(round(T / dt))
print(f"dx={dx:.4f}, dt={dt:.6f}, steps={nt}, r={r:.2f}")

# Starting temperature
u = np.sin(np.pi * x)

# Move forward in time, one small step at a time
for n in range(nt):
    u_new = u.copy()
    # new value = old value + r * (left - 2*centre + right)
    u_new[1:-1] = u[1:-1] + r * (u[2:] - 2 * u[1:-1] + u[:-2])
    u_new[0] = 0.0   # left end stays at 0
    u_new[-1] = 0.0  # right end stays at 0
    u = u_new

# Compare with the exact answer
t_final = nt * dt
u_exact = np.exp(-alpha * np.pi**2 * t_final) * np.sin(np.pi * x)
error = np.max(np.abs(u - u_exact))
print(f"Max error at t={t_final:.4f}: {error:.2e}")

plt.plot(x, np.sin(np.pi * x), label="start (t=0)")
plt.plot(x, u, "o", markersize=3, label="numerical")
plt.plot(x, u_exact, "-", label="exact")
plt.xlabel("x")
plt.ylabel("temperature")
plt.title(f"Heat equation, explicit method, r = {r}")
plt.legend()
plt.savefig(filename, dpi=150)
print(f"Saved {filename}")
