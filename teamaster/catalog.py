import json
from pathlib import Path
from typing import Any


DEFAULT_CATALOG_PATH = Path(__file__).parent / "data" / "teas.json"


def load_catalog(path: str | Path = DEFAULT_CATALOG_PATH) -> list[dict[str, Any]]:
    """Load tea records from a UTF-8 JSON file."""
    with Path(path).open(encoding="utf-8") as catalog_file:
        return json.load(catalog_file)


def get_tea_by_id(
    teas: list[dict[str, Any]], tea_id: str
) -> dict[str, Any]:
    """Return a tea by its identifier."""
    try:
        return next(tea for tea in teas if tea["id"] == tea_id)
    except StopIteration:
        raise KeyError(tea_id) from None
