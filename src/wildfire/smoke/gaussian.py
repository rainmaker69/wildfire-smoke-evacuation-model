"""Analytic steady-state Gaussian plume with ground reflection.

C(x, y, z) = Q / (2 pi u sy sz) * exp(-y^2 / 2 sy^2)
             * [exp(-(z - H)^2 / 2 sz^2) + exp(-(z + H)^2 / 2 sz^2)]

Dispersion coefficients are Briggs (1973) open-country fits to the Pasquill-Gifford curves,
valid roughly for 100 m < x < 10 km. Used as the reference solution for acceptance
criterion 3 and as a fast plume option for far-field screening.
"""

from __future__ import annotations

import numpy as np

_SY = {"A": 0.22, "B": 0.16, "C": 0.11, "D": 0.08, "E": 0.06, "F": 0.04}


def briggs_sigmas(x_m, stability: str) -> tuple[np.ndarray, np.ndarray]:
    """sigma_y, sigma_z (m) at downwind distance x (m) for Pasquill-Gifford class A-F."""
    s = stability.upper()
    if s not in _SY:
        raise ValueError(f"stability class must be A-F, got {stability!r}")
    x = np.asarray(x_m, dtype=float)
    if np.any(x <= 0):
        raise ValueError("downwind distance must be positive")
    sy = _SY[s] * x / np.sqrt(1.0 + 1e-4 * x)
    if s == "A":
        sz = 0.20 * x
    elif s == "B":
        sz = 0.12 * x
    elif s == "C":
        sz = 0.08 * x / np.sqrt(1.0 + 2e-4 * x)
    elif s == "D":
        sz = 0.06 * x / np.sqrt(1.0 + 1.5e-3 * x)
    elif s == "E":
        sz = 0.03 * x / (1.0 + 3e-4 * x)
    else:
        sz = 0.016 * x / (1.0 + 3e-4 * x)
    return sy, sz


def gaussian_plume(x_m, y_m, z_m, q_g_s: float, u_m_s: float, h_m: float, stability: str):
    """Concentration (g/m^3) at receptor(s) (x, y, z); x is along the wind, origin at source.
    Returns 0 for x <= 0 (upwind)."""
    if u_m_s <= 0:
        raise ValueError("wind speed must be positive for the Gaussian plume")
    x, y, z = np.broadcast_arrays(*(np.asarray(a, dtype=float) for a in (x_m, y_m, z_m)))
    out = np.zeros(x.shape)
    down = x > 0
    if not np.any(down):
        return out
    sy, sz = briggs_sigmas(x[down], stability)
    yy, zz = y[down], z[down]
    lateral = np.exp(-(yy**2) / (2.0 * sy**2))
    vertical = np.exp(-((zz - h_m) ** 2) / (2.0 * sz**2)) + np.exp(
        -((zz + h_m) ** 2) / (2.0 * sz**2)
    )
    out[down] = q_g_s / (2.0 * np.pi * u_m_s * sy * sz) * lateral * vertical
    return out
