# wildfire-smoke-evacuation-model

A coupled simulation of wildfire spread, fire–atmosphere feedback, smoke transport, and
community evacuation over road networks built from OpenStreetMap data.

* **Fire:** Rothermel (1972) surface spread on a raster, with an elliptical fire shape.
* **Weather feedback:** fire heat release drives plume rise and a near-surface indraft that
  changes the wind the fire sees.
* **Smoke:** plumes are carried downwind by advection–diffusion. An analytic Gaussian plume
  serves as the reference solution.
* **Evacuation:** residents on the OSM road graph respond to alerts after a delay and act on
  imperfect information. A queue-based traffic model produces congestion.
* **Outputs:**
  * a map viewed in Chrome (fire perimeter, smoke contours, and route congestion over time);
  * a LibreOffice report of casualty-risk scenarios.

> **Status: v0.0.1 skeleton (~1 %).** Rothermel ROS, the analytic Gaussian plume, fire-ellipse
> geometry, overlap metrics, config loading and the CLI work; every other module is a stub
> that raises `NotImplementedError`. See [ROADMAP.md](ROADMAP.md).

## Quickstart

```bash
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
```

```bash
.venv/bin/pytest
```

```bash
.venv/bin/wildfire ros --model 4 --wind 5 --slope 20
```

```bash
.venv/bin/wildfire validate
```

## Acceptance criteria ("done when")

| # | Criterion | Stated threshold | Check | Status |
|---|-----------|------------------|-------|--------|
| 1 | Rate of spread matches Rothermel for the stated fuel models | \|ROS − ref\| / ref ≤ **5 %** for every case in `data/reference/rothermel_reference.csv` (Anderson FM 1, 2, 4, 8, 10; no wind limit) | `validation/rothermel_check.py` | Model done; **reference values pending** (BehavePlus 6) |
| 2 | Simulated perimeter overlaps a historical burn scar | Sørensen (Dice) coefficient ≥ **0.70** at the stated end time | `validation/burn_scar.py` | Metric done; comparison M8 |
| 3 | Smoke plume matches a Gaussian-plume solution | Relative L2 error ≤ **10 %**, x ∈ [500, 5000] m, case `data/reference/gaussian_plume_case.yaml` | `validation/plume_check.py` | Analytic solution done; gridded solver M4 |
| 4 | Evacuation times reconcile with the event log | Departure/arrival counts match exactly; each household's clearance time within **±10 %** | `validation/eventlog_reconcile.py` | Log schema done; M8 |

`wildfire validate` reports each check as PASS / FAIL / PENDING; `tests/test_acceptance.py`
xfails pending criteria so they turn green automatically once implemented.

## Layout

```
configs/scenarios/        YAML scenarios (demo_synthetic.yaml wires every sub-model)
data/fuels/               Anderson 13 fuel models (Scott & Burgan 40 planned)
data/reference/           acceptance-test reference cases
data/samples/             tiny SYNTHETIC .osm / burn scar / event log for tests
docs/                     data requirements, design notes
src/wildfire/
  fuels/registry.py       fuel model tables -> FuelModel
  fire/rothermel.py       Rothermel ROS, intensity, flame length          [working]
  fire/spread.py          ellipse geometry [working]; raster spread solver [M2]
  weather/coupling.py     fire-induced winds, plume rise                   [M3]
  smoke/gaussian.py       analytic Gaussian plume, Briggs sigmas            [working]
  smoke/transport.py      gridded advection-diffusion                       [M4]
  evac/osm.py             .osm -> projected road graph                      [M5]
  evac/agents.py          alerts, response delay, imperfect info            [M6]
  evac/traffic.py         link-queue congestion                             [M6]
  coupling/orchestrator.py  time-stepping loop                              [M7]
  validation/             the four acceptance checks                        [M8]
  viz/map.py              Leaflet HTML map + Playwright screenshots         [M9]
  report/odt.py           ODT report -> PDF via LibreOffice                 [M10]
  cli.py                  `wildfire` command
tests/                    pytest suite (one file per area + acceptance)
```

## Conventions

* Fire behavior internals use Rothermel's US customary units (lb, ft, min, BTU); everything
  else is SI. Conversions live in `wildfire/units.py`.
* Spatial data is projected to UTM metres; GeoJSON outputs are WGS84.
* Unimplemented functionality raises `NotImplementedError("... milestone Mx")` and is
  covered by a test so it can't silently pass.

## License

MIT, see [LICENSE](LICENSE). Fuel-model parameters in `data/fuels/` are from
Anderson (1982), USDA Forest Service INT-GTR-122, a US Government publication in the
public domain.
