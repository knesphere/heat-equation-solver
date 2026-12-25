import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

alpha=1.0
L=1.0
nx=51
T=0.1

dx=L/(nx-1)
x=np.linspace(0,L,nx)

dt=0.4*dx**2/alpha
nt = int(round(T / dt))
r = alpha * dt / dx**2
print(f"dx={dx:.4f}, dt={dt:.6f}, steps={nt}, r={r:.2f}")

u = np.sin(np.pi * x)

for n in range(nt):
    u_new = u.copy()
    u_new[1:-1] = u[1:-1] + r * (u[2:] - 2 * u[1:-1] + u[:-2])
    u_new[0] = 0.0
    u_new[-1] = 0.0
    u = u_new

t_final = nt * dt
u_exact = np.exp(-alpha * np.pi**2 * t_final) * np.sin(np.pi * x)
error = np.max(np.abs(u - u_exact))
print(f"Max error at t={t_final:.4f}: {error:.2e}")

plt.plot(x, np.sin(np.pi * x), label="start (t=0)")
plt.plot(x, u, "o", markersize=3, label="numerical")
plt.plot(x, u_exact, "-", label="exact")
plt.xlabel("x")
plt.ylabel("temperature")
plt.title("Heat equation, explicit method")
plt.legend()
plt.savefig("explicit_result.png", dpi=150)
print("Saved explicit_result.png")
u_exact = np.exp(-alpha * np.pi**2 * t_final) * np.sin(np.pi * x)
error = np.max(np.abs(u - u_exact))
print(f"Max error at t={t_final:.4f}: {error:.2e}")

plt.plot(x, np.sin(np.pi * x), label="start (t=0)")
plt.plot(x, u, "o", markersize=3, label="numerical")
plt.plot(x, u_exact, "-", label="exact")
plt.xlabel("x")
plt.ylabel("temperature")
plt.title("Heat equation, explicit method")
plt.legend()
plt.savefig("explicit_result.png", dpi=150)
print("Saved explicit_result.png")
