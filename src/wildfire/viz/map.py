"""Interactive map output (milestone M9).

Writes ``outputs/<scenario>/map.html``: a self-contained Leaflet page (OSM tiles) with a time
slider over output steps and layers for
  * fire perimeter polygons (GeoJSON, colored by arrival time),
  * smoke-plume concentration contours (PM2.5 thresholds),
  * road edges colored by congestion (density / v_free speed ratio),
  * household dots by status (unalerted / alerted / departed / arrived / overrun).
``screenshot(map_html, png)`` renders it headless in Chromium via Playwright for the report.
"""

from __future__ import annotations


def write_map(*args, **kwargs):
    """TODO(M9): emit Leaflet HTML with time-sliced GeoJSON layers."""
    raise NotImplementedError("map output is milestone M9")


def screenshot(*args, **kwargs):
    """TODO(M9): Playwright screenshot of the map at selected time steps."""
    raise NotImplementedError("map screenshots are milestone M9")
