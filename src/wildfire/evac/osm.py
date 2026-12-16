"""OpenStreetMap road network ingestion (milestone M5).

Contract: ``load_road_graph(path) -> networkx.MultiDiGraph`` from an uploaded ``.osm`` XML
(or ``.osm.pbf`` later) extract. Nodes carry ``x``/``y`` (projected metres, UTM zone chosen
from the extract centroid) and ``lon``/``lat``; edges carry ``length_m``, ``highway``,
``lanes``, ``maxspeed_m_s``, ``capacity_veh_h`` and ``oneway`` handling (reverse edge added
when not one-way). Missing lanes/speeds are imputed from ``highway`` class defaults in
``ROAD_DEFAULTS``. Only drivable ``highway`` values are kept.
"""

from __future__ import annotations

from pathlib import Path

# highway class -> (lanes per direction, free-flow speed km/h, capacity veh/h/lane)
ROAD_DEFAULTS: dict[str, tuple[int, float, float]] = {
    "motorway": (2, 105.0, 2000.0),
    "trunk": (2, 90.0, 1800.0),
    "primary": (1, 70.0, 1500.0),
    "secondary": (1, 60.0, 1200.0),
    "tertiary": (1, 50.0, 1000.0),
    "residential": (1, 40.0, 800.0),
    "unclassified": (1, 40.0, 800.0),
    "service": (1, 20.0, 400.0),
}


def load_road_graph(path: str | Path):
    """TODO(M5): parse .osm XML into a projected, attributed MultiDiGraph."""
    raise NotImplementedError("OSM ingestion is milestone M5")
