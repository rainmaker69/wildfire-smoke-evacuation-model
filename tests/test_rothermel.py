import math

import pytest

from wildfire.fire.rothermel import (
    FuelMoisture,
    flame_length_ft,
    live_moisture_of_extinction,
    rothermel_ros,
)
from wildfire.fuels.registry import get_fuel_model, load_anderson13
from wildfire.units import mph_to_ft_min

DRY = FuelMoisture(0.06, 0.07, 0.08, 0.60, 0.90)


def test_all_13_models_load_and_burn():
    models = load_anderson13()
    assert sorted(models, key=int) == [str(i) for i in range(1, 14)]
    for code in models:
        r = rothermel_ros(get_fuel_model(code), DRY, midflame_wind_ft_min=mph_to_ft_min(5))
        assert r.ros_ft_min > 0, code
        assert r.reaction_intensity_btu_ft2_min > 0, code


def test_single_class_characteristic_sav_and_optimum_packing():
    r = rothermel_ros(get_fuel_model(1), DRY)
    assert r.sav_char == pytest.approx(3500.0)
    assert r.optimum_packing_ratio == pytest.approx(3.348 * 3500.0**-0.8189)
    # FM1 packing ratio: 0.74 t/ac over 1 ft depth, particle density 32 lb/ft3.
    assert r.packing_ratio == pytest.approx(0.74 * 2000 / 43560 / 1.0 / 32.0)


@pytest.mark.parametrize("code", ["1", "2", "4", "8", "10"])
def test_ros_increases_with_wind_and_slope(code):
    fm = get_fuel_model(code)
    calm = rothermel_ros(fm, DRY).ros_ft_min
    windy = rothermel_ros(fm, DRY, midflame_wind_ft_min=mph_to_ft_min(10)).ros_ft_min
    steep = rothermel_ros(fm, DRY, slope_tan=0.5).ros_ft_min
    assert windy > calm and steep > calm


@pytest.mark.parametrize("code", ["1", "3", "9"])
def test_ros_decreases_with_dead_moisture(code):
    fm = get_fuel_model(code)
    wet = FuelMoisture(0.10, 0.11, 0.12, 0.60, 0.90)
    assert rothermel_ros(fm, wet).ros_ft_min < rothermel_ros(fm, DRY).ros_ft_min


def test_no_spread_at_or_above_extinction_moisture():
    fm = get_fuel_model(1)  # Mx = 12 %, dead fuel only
    r = rothermel_ros(fm, FuelMoisture(0.12, 0.12, 0.12, 0.6, 0.9))
    assert r.ros_ft_min == pytest.approx(0.0, abs=1e-12)


def test_live_extinction_moisture_at_least_dead():
    fm = get_fuel_model(4)
    assert live_moisture_of_extinction(fm, DRY) >= fm.mx_dead


def test_wind_limit_caps_effective_wind():
    fm = get_fuel_model(8)  # low intensity litter, easily wind-limited
    u = mph_to_ft_min(60)
    free = rothermel_ros(fm, DRY, midflame_wind_ft_min=u)
    capped = rothermel_ros(fm, DRY, midflame_wind_ft_min=u, wind_limit="rothermel1972")
    assert capped.wind_limited and capped.ros_ft_min < free.ros_ft_min


def test_effective_wind_inverts_phi_w_without_slope():
    u = mph_to_ft_min(7)
    r = rothermel_ros(get_fuel_model(2), DRY, midflame_wind_ft_min=u)
    assert r.effective_wind_ft_min == pytest.approx(u, rel=1e-9)


def test_unit_conversion_and_flame_length_positive():
    r = rothermel_ros(get_fuel_model(4), DRY, midflame_wind_ft_min=mph_to_ft_min(5))
    assert r.ros_m_min == pytest.approx(r.ros_ft_min * 0.3048)
    assert flame_length_ft(r) > 0 and math.isfinite(flame_length_ft(r))


def test_negative_wind_rejected():
    with pytest.raises(ValueError):
        rothermel_ros(get_fuel_model(1), DRY, midflame_wind_ft_min=-1)
