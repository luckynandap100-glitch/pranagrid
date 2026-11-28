"""Indian NAQI category classification."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class AqiBand:
    """NAQI severity band."""

    code: str
    label_en: str
    label_hi: str


_BANDS: tuple[tuple[int, AqiBand], ...] = (
    (50, AqiBand("good", "Good", "अच्छा")),
    (100, AqiBand("satisfactory", "Satisfactory", "संतोषजनक")),
    (200, AqiBand("moderate", "Moderate", "मध्यम")),
    (300, AqiBand("poor", "Poor", "खराब")),
    (400, AqiBand("very_poor", "Very Poor", "बहुत खराब")),
)

_SEVERE = AqiBand("severe", "Severe", "गंभीर")


def classify_aqi(aqi: int) -> AqiBand:
    """Classify an AQI integer into its Indian NAQI band."""
    for upper, band in _BANDS:
        if aqi <= upper:
            return band
    return _SEVERE
