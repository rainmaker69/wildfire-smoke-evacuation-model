"""Scenario configuration loaded from YAML (see configs/scenarios/)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


@dataclass
class Scenario:
    name: str
    duration_h: float
    time_step_s: float
    fire: dict[str, Any]
    weather: dict[str, Any]
    smoke: dict[str, Any] = field(default_factory=dict)
    evacuation: dict[str, Any] = field(default_factory=dict)
    validation: dict[str, Any] = field(default_factory=dict)
    seed: int = 0


REQUIRED = ("name", "duration_h", "time_step_s", "fire", "weather")


def load_scenario(path: str | Path) -> Scenario:
    data = yaml.safe_load(Path(path).read_text())
    if not isinstance(data, dict):
        raise ValueError(f"{path}: scenario must be a mapping")
    missing = [k for k in REQUIRED if k not in data]
    if missing:
        raise ValueError(f"{path}: missing required keys {missing}")
    if data["time_step_s"] <= 0 or data["duration_h"] <= 0:
        raise ValueError(f"{path}: duration_h and time_step_s must be positive")
    known = set(Scenario.__dataclass_fields__)
    unknown = set(data) - known
    if unknown:
        raise ValueError(f"{path}: unknown keys {sorted(unknown)}")
    return Scenario(**data)
