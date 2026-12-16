"""Fire-atmosphere feedback (milestone M3).

Planned approach: a reduced-order coupling rather than a full LES.
* Heat release per cell (fireline intensity x front length) feeds a buoyant plume model
  (Briggs plume rise / Morton-Taylor-Turner entrainment).
* Plume entrainment induces a convergent near-surface indraft, solved as a 2-D potential
  flow perturbation added to the ambient wind field; this alters ROS at the next step.
* Plume rise height feeds the smoke injection height in :mod:`wildfire.smoke.transport`.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class WindField:
    u_m_s: np.ndarray  # eastward component on the fire grid
    v_m_s: np.ndarray  # northward component


def briggs_buoyancy_flux(heat_release_w: float) -> float:
    """Buoyancy flux F = g * Q_H / (pi * c_p * rho * T) (m^4/s^3), with ambient air at
    rho = 1.2 kg/m^3, c_p = 1005 J/kg/K, T = 293 K."""
    g, cp, rho, t = 9.81, 1005.0, 1.2, 293.0
    return g * heat_release_w / (3.141592653589793 * cp * rho * t)


def fire_induced_wind(*args, **kwargs) -> WindField:
    """TODO(M3): indraft perturbation from the heat-release field."""
    raise NotImplementedError("fire-atmosphere coupling is milestone M3")
