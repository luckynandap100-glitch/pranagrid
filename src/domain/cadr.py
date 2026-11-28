"""Bedroom purifier CADR and DIY Corsi-Rosenthal box-fan sizing."""

from __future__ import annotations

import math

from src.config.limits import DIY_BOX_FAN_CADR, TARGET_ACH

_SQFT_TO_SQM = 0.092903
_FT_TO_M = 0.3048


def calculate_room_cadr(area_sqft: float, ceiling_ft: float = 9.0) -> dict[str, float | int]:
    """Compute required Clean Air Delivery Rate (m3/h) at 4.8 ACH."""
    volume_m3 = area_sqft * _SQFT_TO_SQM * ceiling_ft * _FT_TO_M
    recommended_cadr = round(volume_m3 * TARGET_ACH)
    diy_units = max(1, math.ceil(recommended_cadr / DIY_BOX_FAN_CADR))
    return {
        "room_volume_m3": round(volume_m3, 1),
        "target_ach": TARGET_ACH,
        "recommended_cadr_m3h": recommended_cadr,
        "diy_box_fan_units": diy_units,
    }
