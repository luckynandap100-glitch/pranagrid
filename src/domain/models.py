"""Pydantic request and response schemas."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from src.config.limits import (
    MAX_CEILING_FT,
    MAX_COMMUTE_KM,
    MAX_NOTE_LENGTH,
    MAX_ROOM_SQFT,
    MIN_CEILING_FT,
    MIN_COMMUTE_KM,
    MIN_ROOM_SQFT,
)

CityCode = Literal["delhi", "kolkata", "mumbai", "bengaluru", "lucknow", "patna"]
MicroZone = Literal["arterial_road", "industrial", "residential", "green_belt"]
Household = Literal["general", "children_seniors", "asthma_sensitive", "outdoor_worker"]
Commute = Literal["two_wheeler", "car", "metro_bus", "walk_cycle", "wfh"]
HomeSetup = Literal["natural_vent", "ac_no_purifier", "hepa_purifier", "diy_filter"]
Language = Literal["en", "hi"]


class ActionPlanRequest(BaseModel):
    """Input payload for personalized smog action plan."""

    city: CityCode = "delhi"
    micro_zone: MicroZone = "residential"
    household: Household = "general"
    commute: Commute = "metro_bus"
    home_setup: HomeSetup = "natural_vent"
    language: Language = "en"
    custom_note: str = Field(default="", max_length=MAX_NOTE_LENGTH)


class ExposureRequest(BaseModel):
    """Input payload for commute dose and room CADR calculations."""

    city: CityCode = "delhi"
    micro_zone: MicroZone = "residential"
    commute_km: float = Field(default=10.0, ge=MIN_COMMUTE_KM, le=MAX_COMMUTE_KM)
    room_sqft: float = Field(default=180.0, ge=MIN_ROOM_SQFT, le=MAX_ROOM_SQFT)
    ceiling_ft: float = Field(default=9.0, ge=MIN_CEILING_FT, le=MAX_CEILING_FT)


class ImpactRequest(BaseModel):
    """Input payload for direct impact simulation."""

    swaps: list[str] = Field(default_factory=list, max_length=10)
