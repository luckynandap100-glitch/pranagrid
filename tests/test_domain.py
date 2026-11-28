"""Unit tests for pure domain exposure, AQI, CADR, and impact engines."""

from __future__ import annotations

from src.domain.aqi_bands import classify_aqi
from src.domain.cadr import calculate_room_cadr
from src.domain.commute import compare_commute_modes
from src.domain.impact import simulate_impact
from src.domain.smog_curve import build_24h_curve, compute_adjusted_metrics


def test_classify_aqi_bands() -> None:
    assert classify_aqi(40).code == "good"
    assert classify_aqi(150).code == "moderate"
    assert classify_aqi(318).code == "very_poor"
    assert classify_aqi(450).code == "severe"


def test_smog_curve_has_24_hours_and_midday_dip() -> None:
    aqi, pm25 = compute_adjusted_metrics("delhi", "residential")
    assert aqi == 318 and pm25 == 168.0
    curve = build_24h_curve(pm25)
    assert len(curve) == 24
    assert float(curve[14]["pm25"]) < float(curve[8]["pm25"])


def test_commute_modes_sorted_by_lowest_dose() -> None:
    rows = compare_commute_modes(168.0, 10.0)
    assert len(rows) == 5
    doses = [float(r["inhaled_pm25_ug"]) for r in rows]
    assert doses == sorted(doses)


def test_room_cadr_scaling() -> None:
    small = calculate_room_cadr(158.0)
    large = calculate_room_cadr(500.0)
    assert small["recommended_cadr_m3h"] == 193
    assert small["diy_box_fan_units"] == 1
    assert large["diy_box_fan_units"] == 3


def test_impact_simulator_compounding_and_dedup() -> None:
    res = simulate_impact(["public_transit", "public_transit", "diy_merv13_filter"])
    assert res["active_swaps"] == 2
    assert res["weekly_co2_kg"] == 12.6
    assert res["pm25_reduction_pct"] == 54.8
