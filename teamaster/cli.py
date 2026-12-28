from typing import Any

from .brewing import get_brewing_recommendation
from .calculator import (
    MAX_PARTICIPANTS,
    MAX_STEEPS,
    MAX_VESSEL_VOLUME_ML,
    MIN_PARTICIPANTS,
    MIN_STEEPS,
    MIN_VESSEL_VOLUME_ML,
    calculate_ceremony,
)
from .catalog import get_tea_by_id, load_catalog


MENU_ITEMS = (
    "1. Посмотреть каталог чаёв.",
    "2. Посмотреть информацию о чае.",
    "3. Получить рекомендации по завариванию.",
    "4. Рассчитать чайную церемонию.",
    "5. Выйти из приложения.",
)


class _UserExit(Exception):
    """Signal a clean exit caused by EOF or an interrupt."""


def _read_input(prompt: str) -> str:
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt) as error:
        print("\nЗавершение работы.")
        raise _UserExit from error


def _show_menu() -> None:
    print("\nГлавное меню")
    for item in MENU_ITEMS:
        print(item)


def _show_catalog(teas: list[dict[str, Any]]) -> None:
    print("\nКаталог чаёв")
    for number, tea in enumerate(teas, start=1):
        print(f"{number}. {tea['name_ru']} — {tea['category']}")


def _select_tea(teas: list[dict[str, Any]]) -> dict[str, Any]:
    while True:
        value = _read_input("Введите номер или ID чая: ")
        if not value:
            print("Некорректный выбор: введите номер или ID чая.")
            continue

        try:
            number = int(value)
        except ValueError:
            try:
                return get_tea_by_id(teas, value)
            except KeyError:
                print("Чай с таким ID не найден. Попробуйте ещё раз.")
                continue

        if 1 <= number <= len(teas):
            return teas[number - 1]
        print("Чай с таким номером не найден. Попробуйте ещё раз.")


def _show_tea_info(teas: list[dict[str, Any]]) -> None:
    tea = _select_tea(teas)
    print(f"\nИнформация о чае: {tea['name_ru']}")
    print(f"Международное название: {tea['name_en']}")
    print(f"Категория: {tea['category']}")
    print(f"Регион: {tea['origin']}")
    print(f"Описание: {tea['description']}")
    print(f"Температура воды: {tea['water_temperature_c']} °C")
    print(
        "Рекомендуемый объём посуды: "
        f"{tea['recommended_vessel_volume_ml']} мл"
    )
    print(f"Время первого пролива: {tea['first_steep_seconds']} секунд")
    print(f"Последующие проливы: {tea['later_steeps']}")


def _show_brewing(teas: list[dict[str, Any]]) -> None:
    tea = _select_tea(teas)
    recommendation = get_brewing_recommendation(tea)
    print("\nРекомендация по завариванию (ориентировочно)")
    print(f"Чай: {recommendation['tea_name']}")
    print(f"Масса чая: {recommendation['tea_mass_grams']} г")
    print(
        f"Объём посуды: {recommendation['vessel_volume_ml']} мл"
    )
    print(
        f"Вода на один пролив: {recommendation['water_volume_ml']} мл"
    )
    print(
        f"Температура воды: {recommendation['water_temperature_c']} °C"
    )
    print(
        "Первый пролив: "
        f"{recommendation['first_steep_seconds']} секунд"
    )
    print(
        "Последующие проливы: "
        f"{', '.join(map(str, recommendation['subsequent_steeps_seconds']))} секунд"
    )
    print(f"Рекомендация: {recommendation['brewing_note']}")


def _read_integer(
    prompt: str, name: str, minimum: int, maximum: int
) -> int:
    while True:
        value = _read_input(prompt)
        try:
            parsed = int(value)
        except ValueError:
            _print_invalid_integer(name, minimum, maximum)
            continue
        if minimum <= parsed <= maximum:
            return parsed
        _print_invalid_integer(name, minimum, maximum)


def _print_invalid_integer(name: str, minimum: int, maximum: int) -> None:
    print(
        f"Некорректное значение {name}: "
        f"ожидается целое число от {minimum} до {maximum}."
    )


def _show_calculation(teas: list[dict[str, Any]]) -> None:
    tea = _select_tea(teas)
    vessel_volume = _read_integer(
        "Введите объём посуды (мл): ",
        "vessel_volume_ml",
        MIN_VESSEL_VOLUME_ML,
        MAX_VESSEL_VOLUME_ML,
    )
    participants = _read_integer(
        "Введите количество участников: ",
        "participants",
        MIN_PARTICIPANTS,
        MAX_PARTICIPANTS,
    )
    steeps = _read_integer(
        "Введите количество проливов: ",
        "steeps",
        MIN_STEEPS,
        MAX_STEEPS,
    )
    result = calculate_ceremony(vessel_volume, participants, steeps)

    print("\nРасчёт чайной церемонии")
    print(f"Чай: {tea['name_ru']}")
    print(f"Объём посуды: {result['vessel_volume_ml']} мл")
    print(f"Количество участников: {result['participants']}")
    print(f"Количество проливов: {result['steeps']}")
    print(f"Масса чая: {result['tea_mass_grams']} г")
    print(f"Вода на один пролив: {result['water_per_steep_ml']} мл")
    print(f"Общий объём воды: {result['total_water_ml']} мл")
    print(
        "На одного участника: "
        f"{result['water_per_participant_ml']} мл"
    )
    print(
        "Время проливов: "
        f"{', '.join(map(str, result['steep_times_seconds']))} секунд"
    )
    print(
        "Общая продолжительность: "
        f"{result['total_duration_seconds']} секунд"
    )


def run() -> None:
    """Run the interactive TeaMaster console interface."""
    teas = load_catalog()
    try:
        while True:
            _show_menu()
            choice = _read_input("Выберите пункт меню: ")
            if choice == "1":
                _show_catalog(teas)
            elif choice == "2":
                _show_tea_info(teas)
            elif choice == "3":
                _show_brewing(teas)
            elif choice == "4":
                _show_calculation(teas)
            elif choice == "5":
                print("До свидания!")
                return
            else:
                print("Некорректный выбор. Введите число от 1 до 5.")
    except _UserExit:
        return
