# Clickbait Analysis

CLI-приложение для анализа метрик видео на YouTube. Формирует отчёт о кликбейтных видео.

## Установка

1. Клонировать репозиторий:

```bash
git clone <https://github.com/Mu1asame7/clickbait_analysis.git>
cd название-репозитория
```

2. Установить зависимости:

```bash
pip install -r requirements.txt
```

## Использование

```bash
python -m app.main --files <файлы.csv> --report clickbait
```

Параметры:

```bash
--files — пути к CSV-файлам (можно указать несколько)
--report — название отчёта (clickbait)
```

## Пример

```bash
python -m app.main --files data/stats1.csv data/stats2.csv --report clickbait
```

## Пример вывода

![Пример запуска](screenshots/example.png)

## Отчёт clickbait

Отбирает видео, у которых:
ctr > 15
retention_rate < 40

Выводит колонки: title, ctr, retention_rate. Сортировка по убыванию CTR.

## Тесты

pytest tests/

## Зависимости

tabulate
pytest
