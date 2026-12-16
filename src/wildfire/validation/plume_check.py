"""Acceptance criterion 3: gridded smoke transport vs analytic Gaussian plume.

Implemented now: a self-consistency check of the analytic solution (crosswind/vertical mass
flux through a downwind plane equals the emission rate). TODO(M4): run the gridded solver on
``data/reference/gaussian_plume_case.yaml`` and compare by relative L2 error <= 10 %.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import yaml

from wildfire.smoke.gaussian import briggs_sigmas, gaussian_plume
from wildfire.validation.common import CheckResult

CASE = Path(__file__).resolve().parents[3] / "data" / "reference" / "gaussian_plume_case.yaml"


def mass_flux_ratio(q: float, u: float, h: float, stability: str, x: float) -> float:
    """Integral of u*C over the half-space z >= 0 at distance x, divided by Q."""
    sy, sz = briggs_sigmas(x, stability)
    y = np.linspace(-8 * sy, 8 * sy, 801)
    z = np.linspace(0.0, h + 8 * sz, 1201)
    yy, zz = np.meshgrid(y, z, indexing="ij")
    c = gaussian_plume(x, yy, zz, q, u, h, stability)
    flux = np.trapezoid(np.trapezoid(c, z, axis=1), y) * u
    return float(flux / q)


def run(case_path: Path = CASE) -> CheckResult:
    case = yaml.safe_load(case_path.read_text())
    q, u = case["emission_rate_g_s"], case["wind_speed_m_s"]
    h, s = case["effective_height_m"], case["stability_class"]
    details = []
    ok = True
    for x in (500.0, 1000.0, 2000.0, 5000.0):
        r = mass_flux_ratio(q, u, h, s, x)
        details.append({"x_m": x, "flux_over_Q": round(r, 5)})
        ok &= abs(r - 1.0) < 1e-3
    return CheckResult(
        "gaussian_plume",
        "PENDING" if ok else "FAIL",
        "analytic plume conserves mass" if ok else "analytic plume mass balance failed",
        details + [{"note": "gridded-solver comparison pending (milestone M4)"}],
    )
