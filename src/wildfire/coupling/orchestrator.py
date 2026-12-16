"""Time-stepping loop tying the sub-models together (milestone M7).

Per step dt (default 60 s):
  1. wind = ambient(t) + fire_induced_wind(heat_release)          [weather.coupling]
  2. fire  <- spread(fire, wind, fuels, terrain, dt)               [fire.spread]
  3. smoke <- advect_diffuse(smoke, emissions(fire), wind, dt)     [smoke.transport]
  4. alerts issued by policy triggers (fire distance, zone timing) [evac.agents]
  5. agents decide / re-route on believed state; traffic advances  [evac.agents, evac.traffic]
  6. road closures from fire arrival + smoke visibility; record exposure (dose) per agent
  7. snapshot output (perimeter, smoke contours, edge congestion) every output interval
"""

from __future__ import annotations

from wildfire.config import Scenario


def run_scenario(scenario: Scenario):
    """TODO(M7): run the coupled simulation and write outputs/<scenario>/."""
    raise NotImplementedError("coupled orchestrator is milestone M7")
