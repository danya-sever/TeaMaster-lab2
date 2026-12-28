import pytest

from teamaster.brewing import get_brewing_recommendation
from teamaster.catalog import get_tea_by_id, load_catalog


@pytest.fixture
def tieguanyin():
    return get_tea_by_id(load_catalog(), "tieguanyin")


def test_calculates_tea_mass_from_vessel_volume(tieguanyin):
    recommendation = get_brewing_recommendation(tieguanyin, vessel_volume_ml=120)

    assert recommendation["tea_mass_grams"] == 6.0
    assert recommendation["water_volume_ml"] == 120


def test_uses_recommended_vessel_volume_by_default(tieguanyin):
    recommendation = get_brewing_recommendation(tieguanyin)

    assert recommendation["vessel_volume_ml"] == 120
    assert recommendation["tea_mass_grams"] == 6.0


def test_accepts_custom_vessel_volume(tieguanyin):
    recommendation = get_brewing_recommendation(tieguanyin, vessel_volume_ml=200)

    assert recommendation["vessel_volume_ml"] == 200
    assert recommendation["water_volume_ml"] == 200
    assert recommendation["tea_mass_grams"] == 10.0


def test_uses_selected_tea_first_steep_time():
    tea = get_tea_by_id(load_catalog(), "baimudan")

    recommendation = get_brewing_recommendation(tea)

    assert recommendation["first_steep_seconds"] == 25


def test_returns_common_subsequent_steep_sequence(tieguanyin):
    recommendation = get_brewing_recommendation(tieguanyin)

    assert recommendation["subsequent_steeps_seconds"] == [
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


@pytest.mark.parametrize("volume", [50, 500])
def test_accepts_volume_boundaries(tieguanyin, volume):
    recommendation = get_brewing_recommendation(
        tieguanyin, vessel_volume_ml=volume
    )

    assert recommendation["vessel_volume_ml"] == volume


@pytest.mark.parametrize("volume", [0, -1, 49, 501])
def test_rejects_volume_outside_allowed_range(tieguanyin, volume):
    with pytest.raises(ValueError, match="50.*500"):
        get_brewing_recommendation(tieguanyin, vessel_volume_ml=volume)
