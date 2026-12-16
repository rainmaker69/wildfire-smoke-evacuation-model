"""Unit conversions. Fire behavior internals use the US customary units of Rothermel (1972);
everything else (grid, smoke, evacuation) is SI."""

TONS_PER_ACRE_TO_LB_PER_FT2 = 2000.0 / 43560.0
FT_TO_M = 0.3048
MPH_TO_FT_PER_MIN = 88.0
MPH_TO_M_PER_S = 0.44704
M_PER_S_TO_FT_PER_MIN = 196.850394
FT_PER_MIN_TO_M_PER_MIN = FT_TO_M
FT_PER_MIN_TO_CH_PER_H = 60.0 / 66.0
BTU_PER_FT2_MIN_TO_KW_PER_M2 = 0.18924


def ft_min_to_m_min(v: float) -> float:
    return v * FT_PER_MIN_TO_M_PER_MIN


def mph_to_ft_min(v: float) -> float:
    return v * MPH_TO_FT_PER_MIN


def slope_pct_to_tan(pct: float) -> float:
    return pct / 100.0
