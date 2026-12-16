"""Network traffic loading with congestion (milestone M6).

Planned: mesoscopic link-queue model (spatial queue / simplified cell-transmission model):
each directed edge has free-flow time, storage capacity (length x lanes / jam spacing) and
outflow capacity; vehicles move link to link at each step subject to downstream storage.
Edges overrun by fire (or impassable smoke) close at the time the arrival-time raster says.
Outputs per step: density, flow and speed per edge (drives the congestion map layer), and
per-vehicle departure/arrival times (reconciled with the event log in validation).
"""

from __future__ import annotations

JAM_SPACING_M = 7.5


def free_flow_time_s(length_m: float, speed_m_s: float) -> float:
    return length_m / speed_m_s


def storage_capacity_veh(length_m: float, lanes: int) -> float:
    return max(1.0, length_m * lanes / JAM_SPACING_M)


def step_traffic(*args, **kwargs):
    """TODO(M6): one queue-propagation step."""
    raise NotImplementedError("traffic loading is milestone M6")
