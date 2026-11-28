"""Commute inhaled PM2.5 dose estimator across 5 urban transit modes."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class TransitMode:
    """Physical exposure parameters for a commute mode."""

    code: str
    label_en: str
    label_hi: str
    speed_kmh: float
    inhalation_m3_per_hr: float
    cabin_factor: float


TRANSIT_MODES: tuple[TransitMode, ...] = (
    TransitMode("metro", "Metro / AC Rail", "मेट्रो / एसी रेल", 34.0, 0.60, 0.35),
    TransitMode("ac_bus", "AC Bus / Carpool", "एसी बस / कारपूल", 22.0, 0.60, 0.55),
    TransitMode("two_wheeler", "Two-Wheeler (No Mask)", "दोपहिया (बिना मास्क)", 26.0, 0.85, 1.15),
    TransitMode("two_wheeler_n95", "Two-Wheeler + N95", "दोपहिया + N95 मास्क", 26.0, 0.85, 0.22),
    TransitMode("walk_cycle", "Walk / Cycle", "पैदल / साइकिल", 10.0, 1.50, 1.00),
)


def compare_commute_modes(pm25: float, one_way_km: float) -> list[dict[str, float | str]]:
    """Rank transit modes by lowest round-trip inhaled PM2.5 dose (ug)."""
    round_trip_km = one_way_km * 2.0
    rows: list[dict[str, float | str]] = []
    for mode in TRANSIT_MODES:
        hours = round_trip_km / mode.speed_kmh
        dose_ug = round(pm25 * mode.cabin_factor * mode.inhalation_m3_per_hr * hours, 1)
        rows.append(
            {
                "mode": mode.code,
                "label_en": mode.label_en,
                "label_hi": mode.label_hi,
                "duration_min": round(hours * 60.0),
                "inhaled_pm25_ug": dose_ug,
            }
        )
    return sorted(rows, key=lambda item: float(item["inhaled_pm25_ug"]))
