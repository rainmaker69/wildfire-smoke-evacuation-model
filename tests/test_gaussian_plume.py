import numpy as np
import pytest

from wildfire.smoke.gaussian import briggs_sigmas, gaussian_plume
from wildfire.validation.plume_check import mass_flux_ratio


@pytest.mark.parametrize("stab", list("ABCDEF"))
def test_mass_flux_equals_emission(stab):
    assert mass_flux_ratio(100.0, 5.0, 50.0, stab, 1500.0) == pytest.approx(1.0, abs=1e-3)


def test_crosswind_symmetry_and_upwind_zero():
    c = gaussian_plume(1000.0, np.array([-200.0, 200.0]), 1.5, 50.0, 4.0, 30.0, "D")
    assert c[0] == pytest.approx(c[1])
    assert gaussian_plume(-10.0, 0.0, 0.0, 50.0, 4.0, 30.0, "D") == 0.0


def test_linear_in_emission_inverse_in_wind():
    base = gaussian_plume(800.0, 0.0, 0.0, 10.0, 2.0, 20.0, "C")
    assert gaussian_plume(800.0, 0.0, 0.0, 20.0, 2.0, 20.0, "C") == pytest.approx(2 * base)
    assert gaussian_plume(800.0, 0.0, 0.0, 10.0, 4.0, 20.0, "C") == pytest.approx(base / 2)


def test_ground_reflection_doubles_ground_source_at_ground():
    x, q, u = 1000.0, 1.0, 3.0
    sy, sz = briggs_sigmas(x, "D")
    expected = q / (np.pi * u * sy * sz)
    assert gaussian_plume(x, 0.0, 0.0, q, u, 0.0, "D") == pytest.approx(expected)


def test_sigmas_grow_and_unstable_is_wider():
    sy_a, sz_a = briggs_sigmas([500.0, 1000.0], "A")
    sy_f, sz_f = briggs_sigmas([500.0, 1000.0], "F")
    assert np.all(np.diff(sy_a) > 0) and np.all(sy_a > sy_f) and np.all(sz_a > sz_f)


def test_bad_inputs():
    with pytest.raises(ValueError):
        briggs_sigmas(100.0, "G")
    with pytest.raises(ValueError):
        gaussian_plume(100.0, 0, 0, 1.0, 0.0, 10.0, "D")
