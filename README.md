# Heat Equation Solver

A Python program that solves the 1D heat equation u_t = alpha * u_xx
with finite differences.

## Problem
A rod of length 1 with both ends kept at temperature 0.
The starting temperature is sin(pi * x). The exact solution is
u(x, t) = exp(-alpha * pi^2 * t) * sin(pi * x),
so I can measure the error of my code.

## Method
Explicit finite difference scheme (forward in time, central in space):
u_new = u_old + r * (u_right - 2 * u_centre + u_left), r = alpha * dt / dx^2.
The scheme is stable only when r <= 0.5.

## How to run
pip install numpy scipy matplotlib
python3 heat.py

## Result
With 51 grid points and r = 0.4, the maximum error at t = 0.1 is about 1.7e-4.

![result](explicit_result.png)

## Stability test
With r = 0.6 (time step too large), the explicit method becomes unstable.
The error grows to about 32 at t = 0.03, while the true temperature stays below 1.

![unstable](unstable_result.png)

## Next steps
- Add the implicit Crank-Nicolson method with SciPy

Author: Mushtariy Zokirova, Applied Mathematics, New Uzbekistan University
