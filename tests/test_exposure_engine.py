"""Unit tests for deterministic AQI profiles, smog curves, CADR, and impact math."""

from src.domain.aqi_profiles import classify_aqi, get_city_profile
from src.domain.exposure_engine import (
    compute_commute_comparison,
    compute_diurnal_curve,
    compute_impact_simulation,
    compute_room_cadr,
)


def test_city_profile_known_and_fallback() -> None:
    delhi = get_city_profile("Delhi")
    assert delhi.aqi > 300
    custom = get_city_profile("Siliguri")
    assert custom.city == "Siliguri"
    assert custom.aqi == 224


def test_aqi_classification_boundaries() -> None:
    assert classify_aqi(40)["category"] == "Good"
    assert classify_aqi(95)["category"] == "Satisfactory"
    assert classify_aqi(180)["category"] == "Moderate"
    assert classify_aqi(260)["category"] == "Poor"
    assert classify_aqi(360)["category"] == "Very Poor"
    assert classify_aqi(450)["category"] == "Severe"


def test_diurnal_curve_has_24_hours_and_zone_scaling() -> None:
    res = compute_diurnal_curve("Kolkata", "residential")
    road = compute_diurnal_curve("Kolkata", "main_road")
    assert len(res["hourly"]) == 24
    assert road["baseline_pm25"] > res["baseline_pm25"]


def test_impact_simulation_compounding_never_exceeds_100_percent() -> None:
    all_ids = ["transit_shift", "induction_cooking", "diy_merv13", "offpeak_outdoor", "wet_mopping"]
    sim = compute_impact_simulation("Delhi", all_ids, "residential")
    assert 0 < sim["pm25_reduction_pct"] < 100
    assert sim["projected_pm25"] < sim["baseline_pm25"]
    assert sim["weekly_co2_saved_kg"] > 20


def test_commute_comparison_sorted_by_lowest_dose() -> None:
    modes = compute_commute_comparison("Kolkata", 12.0, "main_road")
    doses = [m["inhaled_pm25_ug"] for m in modes]
    assert doses == sorted(doses)
    assert modes[0]["mode_id"] == "metro"


def test_room_cadr_math() -> None:
    cadr = compute_room_cadr(200.0, 10.0)
    assert cadr["room_volume_m3"] > 50
    assert cadr["required_cadr_m3h"] >= 250
    assert cadr["diy_corsi_rosenthal_units"] >= 1
