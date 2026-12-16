"""Acceptance criterion 2: simulated final perimeter vs historical burn scar.

Metrics on co-registered boolean rasters (burned = True). Threshold: Sorensen >= 0.70.
TODO(M8): rasterize an uploaded burn-scar polygon (MTBS/NIFC GeoJSON) onto the fire grid and
compare against the simulated arrival-time raster at the stated end time.
"""

from __future__ import annotations

import numpy as np

SORENSEN_THRESHOLD = 0.70


def sorensen(sim: np.ndarray, obs: np.ndarray) -> float:
    sim, obs = np.asarray(sim, bool), np.asarray(obs, bool)
    denom = sim.sum() + obs.sum()
    return 2.0 * np.logical_and(sim, obs).sum() / denom if denom else 1.0


def jaccard(sim: np.ndarray, obs: np.ndarray) -> float:
    sim, obs = np.asarray(sim, bool), np.asarray(obs, bool)
    union = np.logical_or(sim, obs).sum()
    return np.logical_and(sim, obs).sum() / union if union else 1.0


def compare_to_scar(*args, **kwargs):
    """TODO(M8): full burn-scar comparison against an uploaded perimeter."""
    raise NotImplementedError("burn-scar comparison is milestone M8")
