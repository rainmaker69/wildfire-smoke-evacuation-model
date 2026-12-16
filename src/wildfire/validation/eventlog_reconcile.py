"""Acceptance criterion 4: simulated evacuation times vs an event log (milestone M8).

Event log schema (CSV, see data/samples/event_log_sample.csv):
    event_time_utc, event_type, zone, household_id, node_id, detail
event_type in {ALERT_ISSUED, ALERT_RECEIVED, DEPARTED, ARRIVED_SHELTER, ROAD_CLOSED}.

Reconciliation rule (stated in README): the count of DEPARTED and ARRIVED_SHELTER events
must match exactly, and each household's simulated arrival time must lie within +/-10 % of the
logged clearance time (arrival minus zone alert issue time).
"""

from __future__ import annotations

import csv
from pathlib import Path

EVENT_TYPES = {"ALERT_ISSUED", "ALERT_RECEIVED", "DEPARTED", "ARRIVED_SHELTER", "ROAD_CLOSED"}
TIME_TOLERANCE = 0.10


def read_event_log(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open() as fh:
        rows = list(csv.DictReader(fh))
    bad = {r["event_type"] for r in rows} - EVENT_TYPES
    if bad:
        raise ValueError(f"unknown event types in {path}: {sorted(bad)}")
    return rows


def reconcile(*args, **kwargs):
    """TODO(M8): match simulated household timelines to the log."""
    raise NotImplementedError("event-log reconciliation is milestone M8")
