"""Compounded weekly CO2 and PM2.5 exposure reduction simulator."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SwapOption:
    """Measurable impact of a single daily sustainable swap."""

    code: str
    co2_kg_week: float
    pm25_reduction_frac: float


SWAP_CATALOG: dict[str, SwapOption] = {
    "public_transit": SwapOption("public_transit", 11.4, 0.22),
    "induction_cooking": SwapOption("induction_cooking", 4.8, 0.18),
    "diy_merv13_filter": SwapOption("diy_merv13_filter", 1.2, 0.42),
    "off_peak_ventilation": SwapOption("off_peak_ventilation", 0.6, 0.16),
    "wet_mopping": SwapOption("wet_mopping", 0.4, 0.12),
}


def simulate_impact(selected_swaps: list[str]) -> dict[str, float | int]:
    """Compute total weekly/annual CO2 saved and compounded PM2.5 reduction."""
    weekly_co2 = 0.0
    remaining_exposure = 1.0
    valid_count = 0

    for code in dict.fromkeys(selected_swaps):
        swap = SWAP_CATALOG.get(code)
        if swap is None:
            continue
        valid_count += 1
        weekly_co2 += swap.co2_kg_week
        remaining_exposure *= 1.0 - swap.pm25_reduction_frac

    pm25_reduction_pct = round((1.0 - remaining_exposure) * 100.0, 1)
    return {
        "active_swaps": valid_count,
        "weekly_co2_kg": round(weekly_co2, 1),
        "annual_co2_kg": round(weekly_co2 * 52.0, 1),
        "pm25_reduction_pct": pm25_reduction_pct,
    }
