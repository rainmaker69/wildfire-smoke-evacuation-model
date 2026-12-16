"""Gridded fire spread driven by Rothermel head-fire ROS and an elliptical fire shape.

Planned design (milestone M2):
* Raster domain (UTM metres) holding fuel model codes, slope/aspect, fuel moisture.
* Per-cell head ROS from :func:`wildfire.fire.rothermel.rothermel_ros` with the local wind
  (ambient + fire-induced from :mod:`wildfire.weather.coupling`).
* Directional ROS from an Anderson (1983) ellipse -> minimum-travel-time / cellular automaton
  on a 16-neighbour stencil (level-set solver as an option, M2b).
* Output: arrival-time raster + perimeter polygons per output step.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


def length_to_breadth(midflame_wind_mph: float) -> float:
    """Anderson (1983) length-to-breadth ratio of a wind-driven fire ellipse, capped at 8."""
    u = max(midflame_wind_mph, 0.0)
    lb = 0.936 * math.exp(0.2566 * u) + 0.461 * math.exp(-0.1548 * u) - 0.397
    return min(max(lb, 1.0), 8.0)


def ellipse_ros(head_ros: float, lb: float, theta_rad: float) -> float:
    """Spread rate in direction ``theta`` (radians from the head direction) for an ellipse
    with the ignition point at its rear focus."""
    if lb <= 1.0:
        return head_ros
    ecc = math.sqrt(lb**2 - 1.0) / lb
    return head_ros * (1.0 - ecc) / (1.0 - ecc * math.cos(theta_rad))


@dataclass
class FireState:
    arrival_time_s: np.ndarray  # inf where unburned
    cell_size_m: float

    def burned_mask(self, t_s: float) -> np.ndarray:
        return self.arrival_time_s <= t_s


def simulate_spread(*args, **kwargs) -> FireState:
    """TODO(M2): minimum-travel-time spread over the raster domain."""
    raise NotImplementedError("fire spread solver is milestone M2")
