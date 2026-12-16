from pathlib import Path

import numpy as np
import pytest

from wildfire.validation.burn_scar import jaccard, sorensen
from wildfire.validation.eventlog_reconcile import read_event_log

ROOT = Path(__file__).resolve().parents[1]


def test_overlap_metrics():
    a = np.zeros((10, 10), bool)
    b = np.zeros((10, 10), bool)
    a[:, :5] = True
    b[:, 2:7] = True
    assert sorensen(a, a) == 1.0
    assert sorensen(a, b) == pytest.approx(2 * 30 / 100)
    assert jaccard(a, b) == pytest.approx(30 / 70)
    assert sorensen(np.zeros(3, bool), np.zeros(3, bool)) == 1.0


def test_sample_event_log_parses():
    rows = read_event_log(ROOT / "data/samples/event_log_sample.csv")
    assert sum(r["event_type"] == "ARRIVED_SHELTER" for r in rows) == 2
