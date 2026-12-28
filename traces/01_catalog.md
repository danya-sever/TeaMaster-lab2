# Этап 01: каталог чаёв

## Цель

Подготовить первый модуль TeaMaster по TDD: локальный JSON-каталог из шести
реальных китайских чаёв и минимальные функции его загрузки и поиска по ID.
Рекомендации, калькулятор и CLI на этом этапе не создавались.

## Исходные инструкции

Запрос пользователя:

> Изучи файлы `SPEC.md`, `AGENTS.md` и `README.md` в текущем проекте TeaMaster.
> Сейчас НЕ начинай реализацию всего приложения.
> Подготовь первый этап разработки: модуль каталога чаёв.
> Работай строго по TDD: сначала тесты, реальный RED, минимальная реализация,
> GREEN, REFACTOR и повторный запуск тестов. Проверь шесть чаёв, уникальность
> ID, получение по ID, неизвестный ID и загрузку JSON. Не изменяй SPEC.md и
> не выполняй commit/push.

## Изучение проекта

Выполнены запросы:

```text
read SPEC.md
read AGENTS.md
read README.md
git status --short --branch
```

Обнаружено:

- `SPEC.md` требует локальный JSON-каталог из шести чаёв и задаёт поля
  записей;
- `AGENTS.md` требует Python 3.12+, pytest и цикл RED → GREEN → REFACTOR;
- `README.md` описывает общий проект и TDD;
- прямого противоречия текущему этапу не обнаружено.

## RED

Сначала создан только файл `tests/test_catalog.py` с пятью тестами. Реализация
и JSON-каталог на этот момент отсутствовали.

Первый запуск:

```bash
python3 -m pytest tests/test_catalog.py
```

Первоначально pytest отсутствовал в окружении:

```text
/Library/Frameworks/Python.framework/Versions/3.14/bin/python3:
No module named pytest
```

После установки pytest в пользовательское окружение повторный запуск дал
реальный RED:

```text
collected 0 items / 1 error
ModuleNotFoundError: No module named 'teamaster'
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!
```

## GREEN

После RED созданы:

- `teamaster/__init__.py`;
- `teamaster/catalog.py` с функциями `load_catalog` и `get_tea_by_id`;
- `data/catalog.json` с шестью записями каталога.

Запуск:

```bash
python3 -m pytest tests/test_catalog.py
```

Результат:

```text
collected 5 items
tests/test_catalog.py .....                                              [100%]
5 passed in 0.02s
```

## REFACTOR

Функция поиска по ID упрощена с обычного цикла до `next(...)/StopIteration`
с сохранением публичного поведения и `KeyError` для неизвестного ID.
Идентификатор шу пуэра приведён к формату `shu-puerh`.

Повторный запуск:

```bash
python3 -m pytest
```

Результат:

```text
collected 5 items
tests/test_catalog.py .....                                              [100%]
5 passed in 0.02s
```

## Тесты

В `tests/test_catalog.py` проверяются:

1. наличие ровно шести реальных чаёв;
2. соответствие названий каталога спецификации;
3. уникальность ID;
4. получение Лунцзина по ID;
5. `KeyError` для неизвестного ID;
6. загрузка JSON и наличие обязательных идентификационных полей.

## Итог

Этап каталога завершён. Рекомендации по завариванию, калькулятор, обработка
интерактивного ввода и CLI остаются для следующих этапов.

## Дополнение: корректировка расположения каталога и RED

### Причина изменения

По уточнённому требованию JSON-каталог должен располагаться по пути
`teamaster/data/teas.json`. Первоначальный каталог находился в
`data/catalog.json`, поэтому он перенесён без изменения набора записей.

### Проверка исходного RED

Первоначальный RED из раздела выше действительно был:

```text
ModuleNotFoundError: No module named 'teamaster'
```

Это ошибка импорта пакета, а не проверка отсутствующей функциональности
каталога. История не переписывалась и этот результат не объявляется
корректным функциональным RED.

### Отдельный корректный RED

Сначала добавлен тест `test_load_catalog_uses_application_default_path`,
требующий загрузку каталога вызовом `load_catalog()` без аргумента. До
изменения реализации выполнен запрос:

```bash
python3 -m pytest tests/test_catalog.py
```

Реальный результат:

```text
collected 6 items
tests/test_catalog.py .....F                                             [100%]
FAILED test_load_catalog_uses_application_default_path
TypeError: load_catalog() missing 1 required positional argument: 'path'
1 failed, 5 passed in 0.04s
```

Это функциональный RED: пакет импортируется, пять существующих проверок
проходят, а новый тест падает на отсутствующем поведении загрузки каталога
из приложения.

### Исправление и повторная проверка

Каталог перенесён в `teamaster/data/teas.json`. В `catalog.py` добавлен
`DEFAULT_CATALOG_PATH`, вычисляемый относительно файла приложения, а
`load_catalog` получил этот путь как значение по умолчанию.

Запуск:

```bash
python3 -m pytest tests/test_catalog.py
```

Результат:

```text
collected 6 items
tests/test_catalog.py ......                                             [100%]
6 passed in 0.02s
```

После этого также выполнен полный запуск:

```bash
python3 -m pytest
```

Результат: `6 passed`.
