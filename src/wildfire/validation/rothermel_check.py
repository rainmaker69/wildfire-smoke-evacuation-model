"""Acceptance criterion 1: Rothermel ROS vs independent reference values."""

from __future__ import annotations

import csv
from pathlib import Path

from wildfire.fire.rothermel import FuelMoisture, rothermel_ros
from wildfire.fuels.registry import get_fuel_model
from wildfire.units import mph_to_ft_min, slope_pct_to_tan
from wildfire.validation.common import CheckResult

REFERENCE = Path(__file__).resolve().parents[3] / "data" / "reference" / "rothermel_reference.csv"
TOLERANCE = 0.05  # relative


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open() as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def compute_case(row: dict[str, str]) -> float:
    fm = get_fuel_model(row["model"])
    m = FuelMoisture(
        float(row["m_1h"]),
        float(row["m_10h"]),
        float(row["m_100h"]),
        float(row["m_live_herb"]),
        float(row["m_live_woody"]),
    )
    res = rothermel_ros(
        fm,
        m,
        midflame_wind_ft_min=mph_to_ft_min(float(row["midflame_wind_mph"])),
        slope_tan=slope_pct_to_tan(float(row["slope_pct"])),
    )
    return res.ros_ft_min


def run(path: Path = REFERENCE, tolerance: float = TOLERANCE) -> CheckResult:
    details, n_ref, n_fail = [], 0, 0
    for row in _rows(path):
        ros = compute_case(row)
        ref_s = (row.get("ros_ref_ftmin") or "").strip()
        d = {"case": row["case_id"], "model": row["model"], "ros_ft_min": round(ros, 3)}
        if ref_s:
            ref = float(ref_s)
            err = abs(ros - ref) / ref
            d.update(ref_ft_min=ref, rel_err=round(err, 4), ok=err <= tolerance)
            n_ref += 1
            n_fail += err > tolerance
        details.append(d)
    if n_ref == 0:
        return CheckResult(
            "rothermel_ros",
            "PENDING",
            f"{len(details)} cases computed; no reference values filled in yet",
            details,
        )
    status = "PASS" if n_fail == 0 and n_ref == len(details) else "FAIL"
    if n_fail == 0 and n_ref < len(details):
        status = "PENDING"
    return CheckResult(
        "rothermel_ros",
        status,
        f"{n_ref - n_fail}/{n_ref} referenced cases within {tolerance:.0%} "
        f"({len(details) - n_ref} without reference)",
        details,
    )
