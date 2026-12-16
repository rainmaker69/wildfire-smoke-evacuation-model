"""Gridded smoke transport (milestone M4).

Planned: 2-D (column-integrated or fixed-layer) advection-diffusion of PM2.5 on the fire
grid, source = emission factor x fuel consumed per step, injection height from plume rise,
upwind/flux-limited advection with the (coupled) wind field and K-diffusion tied to
stability class. Output: concentration rasters and contour polygons (e.g. 35, 55, 150,
250 ug/m^3 thresholds) per output step.
"""

from __future__ import annotations


def advect_diffuse(*args, **kwargs):
    """TODO(M4): one transport step on the grid."""
    raise NotImplementedError("gridded smoke transport is milestone M4")
