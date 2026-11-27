# Factorial app with CI (GitHub Actions)

[![Tests](https://github.com/skadi-bloodyhoney/factorial-ci/actions/workflows/tests.yml/badge.svg)](https://github.com/skadi-bloodyhoney/factorial-ci/actions/workflows/tests.yml)

Застосунок для обчислення факторіала числа з автоматичним запуском тестів при кожному push.

## Структура
- `factorial_app/factorial.py` — функції `factorial(n)` і `factorial_sequence(n)` (перевірка типу та знака аргументу).
- `factorial_app/__main__.py` — консольний інтерфейс.
- `tests/` — тести pytest: відомі значення, порівняння з `math.factorial`, рекурентна формула,
  помилки для від'ємних і нецілих аргументів, CLI.
- `.github/workflows/tests.yml` — workflow GitHub Actions: на кожен push і pull request запускає тести
  на Python 3.10–3.13 зі звітом покриття (поріг 100 %).

## Запуск
```sh
python -m factorial_app 10             # 10! = 3628800
python -m factorial_app 5 --sequence   # 0! .. 5!
pip install -r requirements-dev.txt
pytest -v --cov=factorial_app --cov-report=term-missing
```
