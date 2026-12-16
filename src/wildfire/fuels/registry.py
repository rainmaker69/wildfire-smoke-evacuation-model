"""Fuel model registry.

Particle classes are ordered (dead 1-h, dead 10-h, dead 100-h, live herb, live woody).
Loads are stored in lb/ft^2 and SAV in 1/ft, ready for :mod:`wildfire.fire.rothermel`.

TODO(M1): add Scott & Burgan (2005) 40 dynamic models with herbaceous curing transfer.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from wildfire.units import TONS_PER_ACRE_TO_LB_PER_FT2

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "fuels"

CLASSES = ("d1", "d10", "d100", "lh", "lw")
DEAD = (0, 1, 2)
LIVE = (3, 4)


@dataclass(frozen=True)
class FuelModel:
    code: str
    name: str
    load: tuple[float, float, float, float, float]  # lb/ft^2
    sav: tuple[float, float, float, float, float]  # 1/ft
    depth_ft: float
    mx_dead: float  # fraction
    heat_btu_lb: float = 8000.0
    particle_density_lb_ft3: float = 32.0
    total_mineral: float = 0.0555
    effective_mineral: float = 0.010
    dynamic: bool = False

    @property
    def has_live(self) -> bool:
        return any(self.load[i] > 0 for i in LIVE)


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open() as fh:
        rows = (line for line in fh if not line.startswith("#"))
        return list(csv.DictReader(rows))


@lru_cache(maxsize=1)
def load_anderson13(path: Path | None = None) -> dict[str, FuelModel]:
    path = path or DATA_DIR / "anderson13.csv"
    out: dict[str, FuelModel] = {}
    k = TONS_PER_ACRE_TO_LB_PER_FT2
    for r in _read_csv(path):
        code = r["model"].strip()
        out[code] = FuelModel(
            code=code,
            name=r["name"],
            load=(
                float(r["load_1h"]) * k,
                float(r["load_10h"]) * k,
                float(r["load_100h"]) * k,
                float(r["load_live_herb"]) * k,
                float(r["load_live_woody"]) * k,
            ),
            sav=(
                float(r["sav_1h"]),
                109.0,
                30.0,
                float(r["sav_live_herb"]),
                float(r["sav_live_woody"]),
            ),
            depth_ft=float(r["depth_ft"]),
            mx_dead=float(r["mx_dead_pct"]) / 100.0,
        )
    return out


def get_fuel_model(code: str | int) -> FuelModel:
    models = load_anderson13()
    key = str(code)
    if key not in models:
        raise KeyError(f"Unknown fuel model {code!r}; available: {sorted(models, key=int)}")
    return models[key]
