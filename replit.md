# Калькулятор амортизации основных средств

## Overview
Приложение на Python для расчета амортизации основных средств с использованием различных методов. Поддерживает командную строку для удобного использования.

## User Preferences
Предпочтительный стиль общения: простой, повседневный язык.
Язык интерфейса: русский

## System Architecture
- Основной файл: `depreciation_calculator.py`
- Язык программирования: Python 3.11
- Структура: единый модуль с классом DepreciationCalculator
- Интерфейс: командная строка с использованием argparse

## Features
- Прямолинейный метод амортизации
- Метод уменьшающегося остатка (с настраиваемым коэффициентом)
- Метод суммы лет
- Валидация входных данных
- Форматированный вывод в рублях
- Возможность выбора конкретного метода или всех методов сразу

## External Dependencies
- Стандартная библиотека Python (без внешних зависимостей)

## Usage Examples
```bash
python depreciation_calculator.py --cost 100000 --salvage 10000 --life 5
python depreciation_calculator.py --cost 100000 --salvage 10000 --life 5 --method all
python depreciation_calculator.py --cost 100000 --salvage 10000 --life 5 --method declining --rate 2.0
```