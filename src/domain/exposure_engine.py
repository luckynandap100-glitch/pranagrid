"""Deterministic modeling for 24-hour smog curves, commute dose, CADR, and lifestyle impact."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from src.domain.aqi_profiles import ZONE_MULTIPLIERS, classify_aqi, get_city_profile

# Hourly winter boundary-layer thermal inversion multipliers (00:00 -> 23:00)
DIURNAL_INVERSION_FACTORS: tuple[float, ...] = (
    1.16, 1.12, 1.08, 1.06, 1.10, 1.18,
    1.28, 1.38, 1.42, 1.32, 1.15, 0.92,
    0.78, 0.72, 0.70, 0.74, 0.84, 0.98,
    1.16, 1.32, 1.40, 1.38, 1.30, 1.22,
)


@dataclass(frozen=True)
class LifestyleSwap:
    """Quantified daily habit intervention with weekly CO2 and PM2.5 benefits."""

    id: str
    label_en: str
    label_hi: str
    category: str
    weekly_co2_kg: float
    pm25_reduction_pct: float
    summary_en: str
    summary_hi: str


LIFESTYLE_SWAPS: tuple[LifestyleSwap, ...] = (
    LifestyleSwap(
        id="transit_shift",
        label_en="Switch solo car/bike commute to Metro or Electric Bus (3x/week)",
        label_hi="हफ़्ते में 3 दिन अकेली गाड़ी की जगह मेट्रो या इलेक्ट्रिक बस अपनाएं",
        category="Mobility",
        weekly_co2_kg=18.4,
        pm25_reduction_pct=16.0,
        summary_en="Cuts tailpipe emissions by 18.4 kg CO2/week and lowers roadside PM2.5 dose by 16%.",
        summary_hi="हर हफ़्ते 18.4 kg CO2 बचता है और सड़क के PM2.5 का असर 16% कम होता है।",
    ),
    LifestyleSwap(
        id="induction_cooking",
        label_en="Use Induction / Pressure Cooking + Kitchen Exhaust",
        label_hi="इंडक्शन / प्रेशर कुकर और किचन एग्ज़ॉस्ट का उपयोग करें",
        category="Indoor Air",
        weekly_co2_kg=6.2,
        pm25_reduction_pct=28.0,
        summary_en="Eliminates indoor combustion smoke spikes, cutting kitchen PM2.5 by up to 28%.",
        summary_hi="रसोई के धुएं के स्पाइक्स खत्म होते हैं और इनडोर PM2.5 28% तक घटता है।",
    ),
    LifestyleSwap(
        id="diy_merv13",
        label_en="Run DIY Corsi-Rosenthal MERV-13 / HEPA Air Purifier",
        label_hi="DIY MERV-13 बॉक्स फैन या HEPA एयर प्यूरीफायर चलाएं",
        category="Filtration",
        weekly_co2_kg=0.8,
        pm25_reduction_pct=38.0,
        summary_en="Captures fine indoor particulates continuously, reducing bedroom PM2.5 by ~38%.",
        summary_hi="बेडरूम के सूक्ष्म कणों को फ़िल्टर करके PM2.5 स्तर ~38% तक कम करता है।",
    ),
    LifestyleSwap(
        id="offpeak_outdoor",
        label_en="Shift Outdoor Walks & Errands to Midday Window (11:30 AM – 4:00 PM)",
        label_hi="सुबह की वॉक और बाज़ार के काम दोपहर की सुरक्षित विंडो में शिफ्ट करें",
        category="Routine",
        weekly_co2_kg=1.5,
        pm25_reduction_pct=24.0,
        summary_en="Avoids morning thermal inversion traps, cutting inhaled outdoor PM2.5 by ~24%.",
        summary_hi="सुबह के थर्मल इनवर्जन स्मॉग से बचाता है और साँस में जाने वाला PM2.5 ~24% घटता है।",
    ),
    LifestyleSwap(
        id="wet_mopping",
        label_en="Wet-Mop Floors & Seal Door Gaps During Evening Inversion",
        label_hi="सूखी झाड़ू की जगह गीला पोछा लगाएं और शाम को दरवाज़ों की दरारें सील करें",
        category="Indoor Air",
        weekly_co2_kg=0.5,
        pm25_reduction_pct=14.0,
        summary_en="Prevents settled dust resuspension and limits outdoor smog infiltration by ~14%.",
        summary_hi="जमी धूल को उड़ने से रोकता है और बाहरी स्मॉग का प्रवेश ~14% कम करता है।",
    ),
)

# Commute exposure factors (relative roadside concentration * breathing ventilation factor)
COMMUTE_MODES: dict[str, dict[str, Any]] = {
    "two_wheeler": {"label": "Two-Wheeler (Open)", "exposure_factor": 1.45, "co2_g_per_km": 68.0},
    "walking": {"label": "Walking (Roadside)", "exposure_factor": 1.35, "co2_g_per_km": 0.0},
    "car_ac": {"label": "Car (Recirculated AC)", "exposure_factor": 0.72, "co2_g_per_km": 170.0},
    "metro": {"label": "Metro / Rail Transit", "exposure_factor": 0.48, "co2_g_per_km": 28.0},
    "electric_bus": {"label": "Electric AC Bus", "exposure_factor": 0.62, "co2_g_per_km": 35.0},
}


def compute_diurnal_curve(city_name: str, zone: str = "residential") -> dict[str, Any]:
    """Compute 24-hour winter smog PM2.5 curve and ventilation windows for a city and zone."""
    profile = get_city_profile(city_name)
    zone_key = zone if zone in ZONE_MULTIPLIERS else "residential"
    zone_mult = ZONE_MULTIPLIERS[zone_key]

    hourly: list[dict[str, Any]] = []
    for hour, inv_factor in enumerate(DIURNAL_INVERSION_FACTORS):
        pm25 = round(profile.pm25_ugm3 * zone_mult * inv_factor, 1)
        est_aqi = min(500, max(20, round(profile.aqi * zone_mult * inv_factor)))
        status = "safe" if inv_factor <= 0.85 else ("moderate" if inv_factor <= 1.15 else "peak")
        hourly.append(
            {
                "hour": hour,
                "label": f"{hour:02d}:00",
                "pm25": pm25,
                "aqi": est_aqi,
                "status": status,
            }
        )

    adjusted_aqi = min(500, round(profile.aqi * zone_mult))
    classification = classify_aqi(adjusted_aqi)

    return {
        "city": profile.city,
        "zone": zone_key,
        "baseline_aqi": adjusted_aqi,
        "baseline_pm25": round(profile.pm25_ugm3 * zone_mult, 1),
        "baseline_pm10": round(profile.pm10_ugm3 * zone_mult, 1),
        "dominant_pollutant": profile.dominant_pollutant,
        "category": classification["category"],
        "severity": classification["severity"],
        "safer_window": profile.safer_window,
        "peak_inversion_window": profile.peak_inversion_window,
        "hourly": hourly,
    }


def compute_impact_simulation(
    city_name: str,
    selected_swap_ids: list[str],
    zone: str = "residential",
) -> dict[str, Any]:
    """Calculate weekly CO2 saved and compounded PM2.5 exposure reduction."""
    profile = get_city_profile(city_name)
    zone_mult = ZONE_MULTIPLIERS.get(zone, 1.0)
    baseline_pm25 = round(profile.pm25_ugm3 * zone_mult, 1)

    selected_set = set(selected_swap_ids)
    chosen = [swap for swap in LIFESTYLE_SWAPS if swap.id in selected_set]

    weekly_co2 = round(sum(s.weekly_co2_kg for s in chosen), 2)
    remaining_exposure = 1.0
    for swap in chosen:
        remaining_exposure *= 1.0 - (swap.pm25_reduction_pct / 100.0)

    combined_reduction_pct = round((1.0 - remaining_exposure) * 100.0, 1)
    projected_pm25 = round(baseline_pm25 * remaining_exposure, 1)

    return {
        "city": profile.city,
        "baseline_pm25": baseline_pm25,
        "projected_pm25": projected_pm25,
        "weekly_co2_saved_kg": weekly_co2,
        "annual_co2_saved_kg": round(weekly_co2 * 52.0, 1),
        "pm25_reduction_pct": combined_reduction_pct,
        "active_swaps_count": len(chosen),
        "active_swap_ids": [s.id for s in chosen],
    }


def compute_commute_comparison(
    city_name: str,
    distance_km: float,
    zone: str = "main_road",
) -> list[dict[str, Any]]:
    """Compare estimated inhaled PM2.5 dose (µg) and trip CO2 (kg) across transit modes."""
    profile = get_city_profile(city_name)
    zone_mult = ZONE_MULTIPLIERS.get(zone, 1.24)
    ambient_pm25 = profile.pm25_ugm3 * zone_mult
    dist = max(1.0, min(100.0, distance_km))

    results: list[dict[str, Any]] = []
    for mode_id, cfg in COMMUTE_MODES.items():
        # Average commute duration heuristic (hours) & ventilation volume (~0.9 m3/hr)
        speed_kmh = 26.0 if mode_id in {"metro", "car_ac"} else (18.0 if mode_id != "walking" else 5.0)
        duration_hr = dist / speed_kmh
        inhaled_pm25_ug = round(ambient_pm25 * cfg["exposure_factor"] * duration_hr * 0.9, 1)
        weekly_co2_kg = round((cfg["co2_g_per_km"] * dist * 10.0) / 1000.0, 2)  # 10 trips/week
        results.append(
            {
                "mode_id": mode_id,
                "label": cfg["label"],
                "inhaled_pm25_ug": inhaled_pm25_ug,
                "weekly_co2_kg": weekly_co2_kg,
            }
        )
    return sorted(results, key=lambda item: item["inhaled_pm25_ug"])


def compute_room_cadr(room_area_sqft: float, ceiling_height_ft: float = 10.0) -> dict[str, Any]:
    """Calculate recommended Clean Air Delivery Rate (CADR) for 4.8 air changes per hour."""
    area = max(40.0, min(2000.0, room_area_sqft))
    height = max(7.0, min(20.0, ceiling_height_ft))
    volume_m3 = round((area * height) * 0.0283168, 1)
    required_cadr_m3h = round(volume_m3 * 4.8)
    diy_fans_needed = max(1, round(required_cadr_m3h / 260.0))
    return {
        "room_volume_m3": volume_m3,
        "required_cadr_m3h": required_cadr_m3h,
        "diy_corsi_rosenthal_units": diy_fans_needed,
    }
