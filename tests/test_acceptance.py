"""The four acceptance criteria from the README. Pending ones xfail until implemented."""

import pytest

from wildfire.validation import plume_check, rothermel_check

pytestmark = pytest.mark.acceptance


def test_criterion1_rothermel_matches_reference():
    res = rothermel_check.run()
    if res.status == "PENDING":
        pytest.xfail(res.summary)
    assert res.status == "PASS", res.details


def test_criterion2_burn_scar_overlap():
    pytest.xfail("burn-scar comparison is milestone M8")


def test_criterion3_gridded_smoke_matches_gaussian_plume():
    res = plume_check.run()
    assert res.status != "FAIL", res.details  # analytic self-consistency must hold now
    pytest.xfail("gridded smoke solver comparison is milestone M4")


def test_criterion4_evacuation_times_reconcile_with_event_log():
    pytest.xfail("event-log reconciliation is milestone M8")
