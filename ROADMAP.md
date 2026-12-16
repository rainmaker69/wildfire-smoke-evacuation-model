# Roadmap

Estimated effort for the full build: 20–30 hours of agent work. Each milestone should end
with green tests and an updated status column in the README.

- [x] **M0 – Skeleton (this commit).** Package layout, CLI, config, Anderson 13 table, Rothermel
  ROS, analytic Gaussian plume, ellipse geometry, overlap metrics, acceptance-test harness.
- [ ] **M1 – Fuel and Rothermel completion (~2 h).**
  - [ ] Fill `rothermel_reference.csv` with BehavePlus 6 values; criterion 1 to PASS.
  - [ ] Scott & Burgan 40 models with dynamic herbaceous curing.
  - [ ] Non-aligned wind/slope vector combination; wind adjustment factor from 20-ft wind.
- [ ] **M2 – Raster spread (~4 h).** Fuel/DEM raster I/O; slope/aspect; minimum-travel-time
  (cellular-automaton) spread on a 16-neighbour stencil; arrival-time raster to perimeters;
  convergence vs analytic ellipse in homogeneous fuel. M2b: level-set option.
- [ ] **M3 – Fire–atmosphere coupling (~3 h).** Heat release to buoyancy flux, Briggs plume
  rise, potential-flow indraft perturbation of the wind; feedback test (ROS change near
  large heat release); smoke injection height.
- [ ] **M4 – Smoke transport (~3 h).** Emissions from fuel consumed; flux-limited 2-D
  advection–diffusion; contour polygons; criterion 3 against the Gaussian case.
- [ ] **M5 – OSM road network (~2 h).** .osm XML (then .pbf) to projected MultiDiGraph with
  capacities; shelter/exit detection; tests on `synthetic_town.osm`.
- [ ] **M6 – Evacuation agents and traffic (~4 h).** Household placement, alert channels,
  log-normal response delay, perception radius and stale closure information, re-routing;
  link-queue traffic with storage/outflow capacity; road closures from fire/smoke.
- [ ] **M7 – Coupled orchestrator (~2 h).** Time loop, snapshotting, `wildfire run`, output
  folder format (GeoJSON per step + metrics JSON), deterministic seeds.
- [ ] **M8 – Validation against real events (~3 h).** Load an uploaded burn scar and event
  log; Sørensen ≥ 0.70 (criterion 2); event-log reconciliation (criterion 4); calibration
  notes.
- [ ] **M9 – Chrome map (~2 h).** Leaflet HTML with time slider and four layers; Playwright
  screenshots at deviceScaleFactor 2.
- [ ] **M10 – Casualty-risk report (~2 h).** Scenario matrix runner, exposure/dose and
  overrun metrics, ODT via odfpy, PDF via `soffice --headless --convert-to pdf`.
- [ ] **M11 – Hardening (~2 h).** Performance (vectorize/numba if needed), CI workflow, docs.

## Open decisions

* Real event for criteria 2 and 4: pick a fire whose MTBS/NIFC perimeter, OSM extract and
  evacuation timeline can be uploaded (see `docs/DATA.md`).
* Wind-limit default (none vs Andrews 2013) once BehavePlus references are in.
