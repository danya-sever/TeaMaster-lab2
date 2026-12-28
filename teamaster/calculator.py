from typing import Any


MIN_VESSEL_VOLUME_ML = 50
MAX_VESSEL_VOLUME_ML = 500
MIN_PARTICIPANTS = 1
MAX_PARTICIPANTS = 8
MIN_STEEPS = 1
MAX_STEEPS = 12

STEEP_TIMES_SECONDS = (
    15,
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


def _range_error(name: str, minimum: int, maximum: int) -> str:
    return f"{name} must be between {minimum} and {maximum}"


def _validate_integer_range(
    value: Any, name: str, minimum: int, maximum: int
) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{_range_error(name, minimum, maximum)} (integer)")
    if not minimum <= value <= maximum:
        raise ValueError(_range_error(name, minimum, maximum))


def calculate_ceremony(
    vessel_volume_ml: Any, participants: Any, steeps: Any
) -> dict[str, Any]:
    """Calculate water, tea and time parameters for a tea ceremony."""
    _validate_integer_range(
        vessel_volume_ml,
        "vessel_volume_ml",
        MIN_VESSEL_VOLUME_ML,
        MAX_VESSEL_VOLUME_ML,
    )
    _validate_integer_range(
        participants, "participants", MIN_PARTICIPANTS, MAX_PARTICIPANTS
    )
    _validate_integer_range(steeps, "steeps", MIN_STEEPS, MAX_STEEPS)

    total_water_ml = vessel_volume_ml * steeps
    steep_times = list(STEEP_TIMES_SECONDS[:steeps])

    return {
        "vessel_volume_ml": vessel_volume_ml,
        "participants": participants,
        "steeps": steeps,
        "tea_mass_grams": round(vessel_volume_ml / 20, 1),
        "water_per_steep_ml": vessel_volume_ml,
        "total_water_ml": total_water_ml,
        "water_per_participant_ml": round(
            total_water_ml / participants, 1
        ),
        "steep_times_seconds": steep_times,
        "total_duration_seconds": sum(steep_times),
    }
