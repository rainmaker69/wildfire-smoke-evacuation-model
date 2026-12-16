"""Every planned-but-unimplemented entry point must fail loudly, not silently."""

import pytest

from wildfire.coupling.orchestrator import run_scenario
from wildfire.evac.agents import step_agents
from wildfire.evac.osm import load_road_graph
from wildfire.evac.traffic import step_traffic
from wildfire.report.odt import build_report
from wildfire.smoke.transport import advect_diffuse
from wildfire.validation.burn_scar import compare_to_scar
from wildfire.validation.eventlog_reconcile import reconcile
from wildfire.viz.map import write_map
from wildfire.weather.coupling import fire_induced_wind

STUBS = [
    fire_induced_wind,
    advect_diffuse,
    load_road_graph,
    step_agents,
    step_traffic,
    run_scenario,
    compare_to_scar,
    reconcile,
    write_map,
    build_report,
]


@pytest.mark.parametrize("fn", STUBS, ids=lambda f: f.__module__ + "." + f.__name__)
def test_stub_raises(fn):
    with pytest.raises(NotImplementedError):
        fn(None)
