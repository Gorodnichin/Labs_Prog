# Алгоритмическая обработка числовых рядов
Модульное консольное приложение на Python для генерации числовых рядов, загрузки/сохранения данных (`.json`, `.txt`, `.csv`), вычисления базовых статистических показателей и сглаживания методами скользящей средней (SMA, CMA, EMA).
## Требования
* **Python 3.10+**
* Для запуска полного набора тестов: `pytest` (либо запуск встроенных самопроверок без сторонних библиотек).
## Запуск программы
```bash
# Генерация синусоидального ряда и расчёт статистики / скользящих средних
python main.py --kind sine --n 20 --window 3 --alpha 0.3 --seed 7
# Генерация случайного ряда с сохранением в JSON
python main.py --kind random --n 50 --save data/random.json
# Загрузка ряда из файла (.json, .txt или .csv) и анализ
python main.py --load data/random.json --window 5
# Экспорт ряда в CSV и сравнение производительности list vs deque
python main.py --kind trend --n 30 --export out.csv --benchmark
# Вывод результата в формате JSON
python main.py --kind sine --n 15 --json
```
## Запуск тестов
```bash
# Запуск через pytest
pytest
# Запуск встроенных самопроверок без установки pytest
python run_self_tests.py
```
## Структура проекта
* `num_series/` — пакет обработки рядов:
  * `__init__.py` — публичный API пакета;
  * `generator.py` — генераторы рядов (`random_series`, `sine_series`, `trend_series`);
  * `stats.py` — расчёт среднего, медианы, размаха и сводки;
  * `moving_average.py` — алгоритмы SMA, CMA, EMA и бенчмарк;
  * `deque_average.py` — реализации скользящих средних на `collections.deque`;
  * `io_json.py`, `io_file.py` — чтение и запись `.json`, `.txt`, `.csv`.
* `tests/` — модульные и CLI-тесты для `pytest`.
* `main.py` — точка входа CLI (`argparse`).
* `run_self_tests.py` — автономный скрипт проверки работоспособности.
