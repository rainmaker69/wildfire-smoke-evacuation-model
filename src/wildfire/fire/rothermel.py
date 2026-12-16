"""Rothermel (1972) surface fire rate-of-spread model, with the Albini (1976) multi-class
extension and the size-class (g_ij) net-load weighting used by BehavePlus.

References
----------
Rothermel, R.C. (1972) A mathematical model for predicting fire spread in wildland fuels.
    USDA FS Res. Pap. INT-115.
Albini, F.A. (1976) Estimating wildfire behavior and effects. USDA FS Gen. Tech. Rep. INT-30.
Andrews, P.L. (2018) The Rothermel surface fire spread model and associated developments.
    USDA FS Gen. Tech. Rep. RMRS-GTR-371.

Units are US customary throughout (lb, ft, min, BTU); see :mod:`wildfire.units`.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Literal

from wildfire.fuels.registry import DEAD, LIVE, FuelModel

# Size-class bins used for net-load weighting (SAV thresholds, 1/ft).
_SAV_BINS = (1200.0, 192.0, 96.0, 48.0, 16.0)


@dataclass(frozen=True)
class FuelMoisture:
    """Fuel moisture contents as fractions of oven-dry weight."""

    d1: float
    d10: float
    d100: float
    lh: float
    lw: float

    def as_tuple(self) -> tuple[float, float, float, float, float]:
        return (self.d1, self.d10, self.d100, self.lh, self.lw)


@dataclass(frozen=True)
class RothermelResult:
    ros_ft_min: float
    reaction_intensity_btu_ft2_min: float
    phi_wind: float
    phi_slope: float
    packing_ratio: float
    optimum_packing_ratio: float
    sav_char: float
    propagating_flux_ratio: float
    heat_sink_btu_ft3: float
    mx_live: float
    effective_wind_ft_min: float
    wind_limited: bool

    @property
    def ros_m_min(self) -> float:
        return self.ros_ft_min * 0.3048

    @property
    def heat_per_unit_area_btu_ft2(self) -> float:
        """Rothermel heat per unit area, I_R * t_r with residence time t_r = 384 / sigma."""
        return self.reaction_intensity_btu_ft2_min * 384.0 / self.sav_char


def _size_bin(sav: float) -> int:
    for k, edge in enumerate(_SAV_BINS):
        if sav >= edge:
            return k
    return len(_SAV_BINS)


def _moisture_damping(mf: float, mx: float) -> float:
    if mx <= 0:
        return 0.0
    rm = min(mf / mx, 1.0)
    return max(0.0, 1.0 - 2.59 * rm + 5.11 * rm**2 - 3.52 * rm**3)


def live_moisture_of_extinction(fm: FuelModel, m: FuelMoisture) -> float:
    """Live fuel moisture of extinction (Albini 1976 / Rothermel 1972 eq. 88)."""
    mm = m.as_tuple()
    live_fine = sum(fm.load[i] * math.exp(-500.0 / fm.sav[i]) for i in LIVE if fm.load[i] > 0)
    if live_fine <= 0:
        return fm.mx_dead
    dead_fine_w = [fm.load[i] * math.exp(-138.0 / fm.sav[i]) for i in DEAD if fm.load[i] > 0]
    dead_fine_m = [mm[i] for i in DEAD if fm.load[i] > 0]
    dead_fine = sum(dead_fine_w)
    if dead_fine <= 0:
        return fm.mx_dead
    mf_dead = sum(w * mo for w, mo in zip(dead_fine_w, dead_fine_m, strict=True)) / dead_fine
    w_ratio = dead_fine / live_fine
    mx_live = 2.9 * w_ratio * (1.0 - mf_dead / fm.mx_dead) - 0.226
    return max(mx_live, fm.mx_dead)


def rothermel_ros(
    fm: FuelModel,
    moisture: FuelMoisture,
    midflame_wind_ft_min: float = 0.0,
    slope_tan: float = 0.0,
    wind_limit: Literal["none", "rothermel1972", "andrews2013"] = "none",
) -> RothermelResult:
    """Head-fire rate of spread for wind and slope aligned (upslope wind).

    TODO(M1): vector combination of non-aligned wind and slope (Rothermel 1983 / BehavePlus).
    """
    if midflame_wind_ft_min < 0:
        raise ValueError("midflame wind must be non-negative")
    w0 = fm.load
    sav = fm.sav
    mm = moisture.as_tuple()
    rho_p = fm.particle_density_lb_ft3
    present = [i for i in range(5) if w0[i] > 0 and sav[i] > 0]
    if not present or fm.depth_ft <= 0:
        raise ValueError(f"fuel model {fm.code} has no burnable fuel")

    cats = {0: [i for i in present if i in DEAD], 1: [i for i in present if i in LIVE]}

    # Surface-area weighting factors.
    area = {i: sav[i] * w0[i] / rho_p for i in present}
    area_cat = {j: sum(area[i] for i in idx) for j, idx in cats.items()}
    area_tot = sum(area_cat.values())
    f_ij = {i: area[i] / area_cat[j] for j, idx in cats.items() for i in idx}
    f_j = {j: area_cat[j] / area_tot for j in cats}

    # Size-class weighting for net load (BehavePlus convention).
    g_ij: dict[int, float] = {}
    for _j, idx in cats.items():
        bins: dict[int, float] = {}
        for i in idx:
            bins[_size_bin(sav[i])] = bins.get(_size_bin(sav[i]), 0.0) + f_ij[i]
        for i in idx:
            g_ij[i] = bins[_size_bin(sav[i])]

    sigma = sum(f_j[j] * sum(f_ij[i] * sav[i] for i in idx) for j, idx in cats.items())

    # Packing ratios.
    w_total = sum(w0[i] for i in present)
    rho_b = w_total / fm.depth_ft
    beta = rho_b / rho_p
    beta_op = 3.348 * sigma**-0.8189
    ratio = beta / beta_op

    # Optimum reaction velocity.
    gamma_max = sigma**1.5 / (495.0 + 0.0594 * sigma**1.5)
    a_exp = 133.0 * sigma**-0.7913
    gamma = gamma_max * ratio**a_exp * math.exp(a_exp * (1.0 - ratio))

    # Moisture of extinction per category.
    mx = {0: fm.mx_dead, 1: live_moisture_of_extinction(fm, moisture)}

    # Reaction intensity.
    eta_s = min(0.174 * fm.effective_mineral**-0.19, 1.0)
    ir = 0.0
    for j, idx in cats.items():
        if not idx:
            continue
        wn = sum(g_ij[i] * w0[i] * (1.0 - fm.total_mineral) for i in idx)
        mf = sum(f_ij[i] * mm[i] for i in idx)
        ir += gamma * wn * fm.heat_btu_lb * _moisture_damping(mf, mx[j]) * eta_s

    # Propagating flux ratio.
    xi = math.exp((0.792 + 0.681 * sigma**0.5) * (beta + 0.1)) / (192.0 + 0.2595 * sigma)

    # Wind and slope factors.
    c = 7.47 * math.exp(-0.133 * sigma**0.55)
    b = 0.02526 * sigma**0.54
    e = 0.715 * math.exp(-3.59e-4 * sigma)
    u = midflame_wind_ft_min
    wind_limited = False
    if wind_limit != "none" and ir > 0:
        u_max = 0.9 * ir if wind_limit == "rothermel1972" else 96.8 * ir ** (1.0 / 3.0)
        if u > u_max:
            u, wind_limited = u_max, True
    phi_w = c * u**b * ratio**-e if u > 0 else 0.0
    phi_s = 5.275 * beta**-0.3 * slope_tan**2

    # Heat sink.
    heat_sink = 0.0
    for j, idx in cats.items():
        heat_sink += f_j[j] * sum(
            f_ij[i] * math.exp(-138.0 / sav[i]) * (250.0 + 1116.0 * mm[i]) for i in idx
        )
    heat_sink *= rho_b

    ros = ir * xi * (1.0 + phi_w + phi_s) / heat_sink if heat_sink > 0 else 0.0

    # Effective wind speed: the wind that alone would give phi_w + phi_s.
    phi_e = phi_w + phi_s
    u_eff = (phi_e * ratio**e / c) ** (1.0 / b) if phi_e > 0 else 0.0

    return RothermelResult(
        ros_ft_min=ros,
        reaction_intensity_btu_ft2_min=ir,
        phi_wind=phi_w,
        phi_slope=phi_s,
        packing_ratio=beta,
        optimum_packing_ratio=beta_op,
        sav_char=sigma,
        propagating_flux_ratio=xi,
        heat_sink_btu_ft3=heat_sink,
        mx_live=mx[1],
        effective_wind_ft_min=u_eff,
        wind_limited=wind_limited,
    )


def byram_fireline_intensity_btu_ft_s(result: RothermelResult) -> float:
    """Byram fireline intensity I_B = H_A * R / 60 (BTU/ft/s)."""
    return result.heat_per_unit_area_btu_ft2 * result.ros_ft_min / 60.0


def flame_length_ft(result: RothermelResult) -> float:
    """Byram (1959) flame length, L = 0.45 * I_B^0.46 (ft, I_B in BTU/ft/s)."""
    ib = byram_fireline_intensity_btu_ft_s(result)
    return 0.45 * ib**0.46 if ib > 0 else 0.0
