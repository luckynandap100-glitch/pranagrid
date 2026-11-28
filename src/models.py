"""Strict Pydantic v2 request and response schemas for PranaGrid API."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, field_validator

from src.security import sanitize_text


class ActionPlanRequest(BaseModel):
    """Input payload for generating a personalized urban air quality action plan."""

    city: str = Field(default="Kolkata", min_length=2, max_length=60)
    zone: Literal["residential", "main_road", "industrial", "green_belt"] = "residential"
    household_profile: str = Field(default="Family with Children / Elderly", min_length=2, max_length=80)
    commute_mode: str = Field(default="Two-Wheeler / Scooter", min_length=2, max_length=60)
    home_setup: str = Field(default="Apartment without Air Purifier", min_length=2, max_length=80)
    language: Literal["en", "hi"] = "en"

    @field_validator("city", "household_profile", "commute_mode", "home_setup")
    @classmethod
    def clean_user_fields(cls, value: str) -> str:
        return sanitize_text(value)


class ImpactSimulationRequest(BaseModel):
    """Input payload for the live Direct Impact Simulator."""

    city: str = Field(default="Kolkata", min_length=2, max_length=60)
    zone: Literal["residential", "main_road", "industrial", "green_belt"] = "residential"
    selected_swap_ids: list[str] = Field(default_factory=list, max_length=10)

    @field_validator("city")
    @classmethod
    def clean_city(cls, value: str) -> str:
        return sanitize_text(value)


class CommuteRequest(BaseModel):
    """Input payload for comparing commute exposure and weekly CO2 across transit modes."""

    city: str = Field(default="Kolkata", min_length=2, max_length=60)
    zone: Literal["residential", "main_road", "industrial", "green_belt"] = "main_road"
    distance_km: float = Field(default=10.0, ge=1.0, le=100.0)

    @field_validator("city")
    @classmethod
    def clean_city(cls, value: str) -> str:
        return sanitize_text(value)


class CadrRequest(BaseModel):
    """Input payload for indoor room CADR purifier sizing."""

    room_area_sqft: float = Field(default=180.0, ge=40.0, le=2000.0)
    ceiling_height_ft: float = Field(default=10.0, ge=7.0, le=20.0)
