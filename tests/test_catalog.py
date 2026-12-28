from pathlib import Path

import pytest

from teamaster.catalog import get_tea_by_id, load_catalog


CATALOG_PATH = Path(__file__).parents[1] / "teamaster" / "data" / "teas.json"


def test_catalog_contains_six_real_chinese_teas():
    teas = load_catalog(CATALOG_PATH)

    assert len(teas) == 6
    assert {tea["name_ru"] for tea in teas} == {
        "Лунцзин",
        "Би Ло Чунь",
        "Те Гуань Инь",
        "Да Хун Пао",
        "Бай Му Дань",
        "Шу Пуэр",
    }


def test_catalog_ids_are_unique():
    teas = load_catalog(CATALOG_PATH)

    ids = [tea["id"] for tea in teas]

    assert len(ids) == len(set(ids))


def test_get_tea_by_id_returns_requested_tea():
    teas = load_catalog(CATALOG_PATH)

    tea = get_tea_by_id(teas, "longjing")

    assert tea["name_ru"] == "Лунцзин"
    assert tea["name_en"] == "Longjing"


def test_get_tea_by_id_raises_for_unknown_id():
    teas = load_catalog(CATALOG_PATH)

    with pytest.raises(KeyError, match="unknown"):
        get_tea_by_id(teas, "unknown")


def test_load_catalog_reads_json_file():
    teas = load_catalog(CATALOG_PATH)

    assert isinstance(teas, list)
    assert all(isinstance(tea, dict) for tea in teas)
    assert all({"id", "name_ru", "name_en"} <= tea.keys() for tea in teas)


def test_load_catalog_uses_application_default_path():
    teas = load_catalog()

    assert len(teas) == 6
