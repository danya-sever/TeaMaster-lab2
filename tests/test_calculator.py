import pytest

from teamaster import calculator


def test_calculates_total_water_volume():
    result = calculator.calculate_ceremony(
        vessel_volume_ml=120, participants=3, steeps=4
    )

    assert result["total_water_ml"] == 480
    assert result["water_per_steep_ml"] == 120


def test_calculates_water_volume_per_participant_with_rounding():
    result = calculator.calculate_ceremony(
        vessel_volume_ml=100, participants=8, steeps=3
    )

    assert result["water_per_participant_ml"] == 37.5


def test_calculates_total_duration_as_sum_of_steep_times():
    result = calculator.calculate_ceremony(
        vessel_volume_ml=120, participants=2, steeps=4
    )

    assert result["steep_times_seconds"] == [15, 20, 25, 30]
    assert result["total_duration_seconds"] == 90


def test_uses_full_steep_time_sequence():
    result = calculator.calculate_ceremony(
        vessel_volume_ml=120, participants=2, steeps=12
    )

    assert result["steep_times_seconds"] == [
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
    ]


@pytest.mark.parametrize(
    ("vessel_volume_ml", "participants", "steeps"),
    [(50, 1, 1), (500, 8, 12)],
)
def test_accepts_minimum_and_maximum_values(
    vessel_volume_ml, participants, steeps
):
    result = calculator.calculate_ceremony(
        vessel_volume_ml=vessel_volume_ml,
        participants=participants,
        steeps=steeps,
    )

    assert result["vessel_volume_ml"] == vessel_volume_ml
    assert result["participants"] == participants
    assert result["steeps"] == steeps


@pytest.mark.parametrize("value", [None, "100", "abc", ""])
def test_rejects_non_numeric_vessel_volume(value):
    with pytest.raises(ValueError, match="vessel_volume_ml"):
        calculator.calculate_ceremony(
            vessel_volume_ml=value, participants=2, steeps=2
        )


@pytest.mark.parametrize("value", [None, "2", "abc", ""])
def test_rejects_non_numeric_participants(value):
    with pytest.raises(ValueError, match="participants"):
        calculator.calculate_ceremony(
            vessel_volume_ml=100, participants=value, steeps=2
        )


@pytest.mark.parametrize("value", [None, "2", "abc", ""])
def test_rejects_non_numeric_steeps(value):
    with pytest.raises(ValueError, match="steeps"):
        calculator.calculate_ceremony(
            vessel_volume_ml=100, participants=2, steeps=value
        )


@pytest.mark.parametrize(
    ("parameter", "value"),
    [
        ("vessel_volume_ml", 100.5),
        ("participants", 2.7),
        ("steeps", 2.7),
    ],
)
def test_rejects_fractional_values(parameter, value):
    values = {"vessel_volume_ml": 100, "participants": 2, "steeps": 2}
    values[parameter] = value

    with pytest.raises(ValueError, match=parameter):
        calculator.calculate_ceremony(**values)


@pytest.mark.parametrize("parameter", ["vessel_volume_ml", "participants", "steeps"])
@pytest.mark.parametrize("value", [True, False])
def test_rejects_boolean_values(parameter, value):
    values = {"vessel_volume_ml": 100, "participants": 2, "steeps": 2}
    values[parameter] = value

    with pytest.raises(ValueError, match=parameter):
        calculator.calculate_ceremony(**values)


@pytest.mark.parametrize(
    ("parameter", "value"),
    [
        ("vessel_volume_ml", 10**100),
        ("participants", 10**100),
        ("steeps", 10**100),
    ],
)
def test_rejects_very_large_values(parameter, value):
    values = {"vessel_volume_ml": 100, "participants": 2, "steeps": 2}
    values[parameter] = value

    with pytest.raises(ValueError, match=parameter):
        calculator.calculate_ceremony(**values)


@pytest.mark.parametrize("value", [0, -1, 49, 501])
def test_rejects_invalid_vessel_volume_range(value):
    with pytest.raises(ValueError, match="vessel_volume_ml"):
        calculator.calculate_ceremony(
            vessel_volume_ml=value, participants=2, steeps=2
        )


@pytest.mark.parametrize("value", [0, -1, 9])
def test_rejects_invalid_participants_range(value):
    with pytest.raises(ValueError, match="participants"):
        calculator.calculate_ceremony(
            vessel_volume_ml=100, participants=value, steeps=2
        )


@pytest.mark.parametrize("value", [0, -1, 13])
def test_rejects_invalid_steeps_range(value):
    with pytest.raises(ValueError, match="steeps"):
        calculator.calculate_ceremony(
            vessel_volume_ml=100, participants=2, steeps=value
        )


def test_rejects_several_invalid_arguments_at_once():
    with pytest.raises(ValueError, match="vessel_volume_ml"):
        calculator.calculate_ceremony(
            vessel_volume_ml=49, participants=0, steeps=13
        )
