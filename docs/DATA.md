# Data requirements

Real event inputs go under `data/events/<event_name>/` (not committed if licensing forbids).

| Input | Format | Source suggestions | Used by |
|-------|--------|--------------------|---------|
| Fuel model raster | GeoTIFF, FBFM13 or FBFM40 codes | LANDFIRE | fire spread |
| DEM | GeoTIFF | USGS 3DEP / LANDFIRE | slope, aspect |
| Weather | CSV time series (20-ft wind speed/dir, RH, temp) | RAWS station | spread, smoke |
| Fuel moisture | YAML or CSV | RAWS / NFDRS | Rothermel |
| Ignition(s) | lon/lat + time | incident report | spread |
| Burn scar | GeoJSON polygon + end time | MTBS, NIFC perimeters | criterion 2 |
| Road network | `.osm` XML (later `.osm.pbf`) | OSM extract (Geofabrik, overpass export) | evacuation |
| Population | household points or raster | OSM buildings, census blocks | evacuation |
| Event log | CSV, schema in `validation/eventlog_reconcile.py` | agency alerts, after-action reports | criterion 4 |

All files in `data/samples/` are synthetic and only exercise the pipeline.
