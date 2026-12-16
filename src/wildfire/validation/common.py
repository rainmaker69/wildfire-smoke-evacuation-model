from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

Status = Literal["PASS", "FAIL", "PENDING"]


@dataclass
class CheckResult:
    name: str
    status: Status
    summary: str
    details: list[dict] = field(default_factory=list)
