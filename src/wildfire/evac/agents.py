"""Resident agents: alert reception, response delay and imperfect information (milestone M6).

Planned behavior model:
* Households are placed on road nodes (from building/address tags or a population raster).
* Alerts (zone-based WEA/SMS, door-to-door, observed smoke/flame cues) reach each household
  with a channel-dependent probability; the decision-to-leave delay after receipt follows a
  fitted distribution (log-normal default, as in the evacuation literature).
* Imperfect information: agents know road closures / fire position only through alerts and
  local observation (a perception radius) with a lag, so routes are re-planned on stale maps.
* Route choice: shortest expected travel time on the agent's believed network, with a
  preference for familiar major roads.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass
class AlertPolicy:
    zone_release_times_s: dict[str, float]  # evacuation zone -> warning issue time
    reach_probability: float = 0.85
    delay_lognormal_median_s: float = 900.0
    delay_lognormal_sigma: float = 0.8


@dataclass
class Household:
    hid: int
    node: int
    zone: str
    vehicles: int = 1
    alerted_at_s: float | None = None
    departs_at_s: float | None = None
    arrived_at_s: float | None = None
    route: list[int] = field(default_factory=list)


def sample_response_delays(policy: AlertPolicy, n: int, rng: np.random.Generator) -> np.ndarray:
    """Decision delay after alert receipt (s), log-normal with the given median and sigma."""
    return rng.lognormal(np.log(policy.delay_lognormal_median_s), policy.delay_lognormal_sigma, n)


def step_agents(*args, **kwargs):
    """TODO(M6): advance agent decisions and re-routing by one time step."""
    raise NotImplementedError("evacuation agents are milestone M6")
