import math

import pytest

from wildfire.fire.spread import ellipse_ros, length_to_breadth, simulate_spread


def test_length_to_breadth_calm_is_circle_and_capped():
    assert length_to_breadth(0.0) == pytest.approx(1.0)
    assert length_to_breadth(100.0) == 8.0
    assert length_to_breadth(10.0) > length_to_breadth(5.0)


def test_ellipse_head_and_back_rates():
    lb, head = 3.0, 10.0
    ecc = math.sqrt(lb**2 - 1) / lb
    assert ellipse_ros(head, lb, 0.0) == pytest.approx(head)
    assert ellipse_ros(head, lb, math.pi) == pytest.approx(head * (1 - ecc) / (1 + ecc))
    assert ellipse_ros(head, 1.0, 2.0) == head


@pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="milestone M2")
def test_spread_solver():
    simulate_spread()
