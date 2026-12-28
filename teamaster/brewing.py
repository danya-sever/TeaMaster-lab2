from typing import Any


MIN_VESSEL_VOLUME_ML = 50
MAX_VESSEL_VOLUME_ML = 500
SUBSEQUENT_STEEP_TIMES = (
    20,
    25,
    30,
    40,
    50,
    60,
    75,
    90,
    120,
    150,
    180,
)


def get_brewing_recommendation(
    tea: dict[str, Any], vessel_volume_ml: int | float | None = None
) -> dict[str, Any]:
    """Build an approximate gongfu brewing recommendation for a tea."""
    volume = (
        tea["recommended_vessel_volume_ml"]
        if vessel_volume_ml is None
        else vessel_volume_ml
    )
    if isinstance(volume, bool) or not isinstance(volume, (int, float)):
        raise ValueError(
            "Vessel volume must be between "
            f"{MIN_VESSEL_VOLUME_ML} and {MAX_VESSEL_VOLUME_ML} ml"
        )
    if not MIN_VESSEL_VOLUME_ML <= volume <= MAX_VESSEL_VOLUME_ML:
        raise ValueError(
            "Vessel volume must be between "
            f"{MIN_VESSEL_VOLUME_ML} and {MAX_VESSEL_VOLUME_ML} ml"
        )

    return {
        "tea_name": tea["name_ru"],
        "tea_mass_grams": round(volume / 20, 1),
        "vessel_volume_ml": volume,
        "water_volume_ml": volume,
        "water_temperature_c": tea["water_temperature_c"],
        "first_steep_seconds": tea["first_steep_seconds"],
        "subsequent_steeps_seconds": list(SUBSEQUENT_STEEP_TIMES),
        "brewing_note": tea["later_steeps"],
    }
