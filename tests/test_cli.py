import builtins

import pytest

from teamaster import cli
from teamaster import __main__ as entrypoint


def provide_input(monkeypatch, values):
    iterator = iter(values)
    monkeypatch.setattr(
        builtins, "input", lambda prompt="": next(iterator)
    )


def test_main_menu_displays_all_five_items(monkeypatch, capsys):
    provide_input(monkeypatch, ["5"])

    cli.run()

    output = capsys.readouterr().out
    assert "1. Посмотреть каталог чаёв." in output
    assert "2. Посмотреть информацию о чае." in output
    assert "3. Получить рекомендации по завариванию." in output
    assert "4. Рассчитать чайную церемонию." in output
    assert "5. Выйти из приложения." in output


def test_catalog_menu_item_displays_all_teas(monkeypatch, capsys):
    provide_input(monkeypatch, ["1", "5"])

    cli.run()

    output = capsys.readouterr().out
    assert "Лунцзин" in output
    assert "Би Ло Чунь" in output
    assert "Те Гуань Инь" in output
    assert "Да Хун Пао" in output
    assert "Бай Му Дань" in output
    assert "Шу Пуэр" in output


def test_info_menu_item_displays_selected_tea_details(monkeypatch, capsys):
    provide_input(monkeypatch, ["2", "1", "5"])

    cli.run()

    output = capsys.readouterr().out
    assert "Лунцзин" in output
    assert "Longjing" in output
    assert "Ханчжоу, Чжэцзян" in output
    assert "Категория" in output


def test_brewing_menu_item_displays_recommendation(monkeypatch, capsys):
    provide_input(monkeypatch, ["3", "1", "5"])

    cli.run()

    output = capsys.readouterr().out
    assert "Рекомендация по завариванию" in output
    assert "Масса чая" in output
    assert "Первый пролив" in output


def test_calculator_menu_item_displays_calculation(monkeypatch, capsys):
    provide_input(monkeypatch, ["4", "1", "100", "2", "3", "5"])

    cli.run()

    output = capsys.readouterr().out
    assert "Общий объём воды: 300 мл" in output
    assert "На одного участника: 150.0 мл" in output
    assert "Общая продолжительность: 60 секунд" in output


def test_each_operation_returns_to_main_menu(monkeypatch, capsys):
    provide_input(monkeypatch, ["1", "5"])

    cli.run()

    output = capsys.readouterr().out
    assert output.count("Главное меню") == 2


def test_menu_exit_is_correct(monkeypatch, capsys):
    provide_input(monkeypatch, ["5"])

    result = cli.run()

    assert result is None
    assert "До свидания" in capsys.readouterr().out


def test_invalid_menu_choices_are_repeated_until_valid(monkeypatch, capsys):
    provide_input(monkeypatch, ["", "abc", "-1", "0", "999", "5"])

    cli.run()

    output = capsys.readouterr().out
    assert output.count("Некорректный выбор") == 5
    assert "До свидания" in output


def test_unknown_tea_id_allows_retry(monkeypatch, capsys):
    provide_input(monkeypatch, ["2", "unknown", "1", "5"])

    cli.run()

    output = capsys.readouterr().out
    assert "Чай с таким ID не найден" in output
    assert "Лунцзин" in output


def test_empty_tea_selection_allows_retry(monkeypatch, capsys):
    provide_input(monkeypatch, ["2", "", "1", "5"])

    cli.run()

    output = capsys.readouterr().out
    assert "Некорректный выбор" in output
    assert "Лунцзин" in output


def test_whitespace_is_ignored_in_menu_and_tea_selection(
    monkeypatch, capsys
):
    provide_input(monkeypatch, [" 2 ", " 1 ", " 5 "])

    cli.run()

    assert "Лунцзин" in capsys.readouterr().out


def test_calculator_rejects_bad_values_and_recovers(
    monkeypatch, capsys
):
    provide_input(
        monkeypatch,
        [
            "4",
            "1",
            "-1",
            "0",
            "100.5",
            str(10**100),
            "120",
            "-1",
            "0",
            "2.7",
            str(10**100),
            "2",
            "-1",
            "0",
            "13",
            "2.7",
            "3",
            "5",
        ],
    )

    cli.run()

    output = capsys.readouterr().out
    assert output.count("Некорректное значение") >= 12
    assert "Общий объём воды: 360 мл" in output
    assert "До свидания" in output


@pytest.mark.parametrize("exception", [EOFError, KeyboardInterrupt])
def test_eof_and_keyboard_interrupt_exit_cleanly(
    monkeypatch, capsys, exception
):
    def interrupting_input(prompt=""):
        raise exception

    monkeypatch.setattr(builtins, "input", interrupting_input)

    cli.run()

    assert "Завершение работы" in capsys.readouterr().out


def test_entrypoint_calls_cli(monkeypatch):
    called = False

    def fake_run():
        nonlocal called
        called = True

    monkeypatch.setattr(entrypoint, "run", fake_run)

    entrypoint.main()

    assert called
