#!/usr/bin/env python3
"""
Калькулятор амортизации основных средств
Depreciation Calculator for Fixed Assets

Поддерживает следующие методы амортизации:
- Прямолинейный метод (Straight-line)
- Метод уменьшающегося остатка (Declining balance)
- Метод суммы лет (Sum-of-years-digits)
"""

import argparse
from datetime import datetime
from typing import List, Tuple, Dict


class DepreciationCalculator:
    """Класс для расчета амортизации основных средств"""
    
    def __init__(self, cost: float, salvage_value: float, useful_life: int, start_year: int | None = None):
        """
        Инициализация калькулятора амортизации
        
        Args:
            cost: Первоначальная стоимость актива
            salvage_value: Остаточная стоимость
            useful_life: Срок полезного использования (в годах)
            start_year: Начальный год (по умолчанию текущий год)
        """
        if cost <= 0:
            raise ValueError("Первоначальная стоимость должна быть больше 0")
        if salvage_value < 0:
            raise ValueError("Остаточная стоимость не может быть отрицательной")
        if salvage_value >= cost:
            raise ValueError("Остаточная стоимость должна быть меньше первоначальной стоимости")
        if useful_life <= 0:
            raise ValueError("Срок полезного использования должен быть больше 0")
        
        self.cost = cost
        self.salvage_value = salvage_value
        self.useful_life = useful_life
        self.start_year = start_year or datetime.now().year
        self.depreciable_base = cost - salvage_value
    
    def straight_line_depreciation(self) -> List[Dict]:
        """
        Прямолинейный метод амортизации
        
        Формула: Годовая амортизация = (Первоначальная стоимость - Остаточная стоимость) / Срок службы
        """
        annual_depreciation = self.depreciable_base / self.useful_life
        
        schedule = []
        accumulated_depreciation = 0
        book_value = self.cost
        
        for year in range(self.useful_life):
            current_year = self.start_year + year
            accumulated_depreciation += annual_depreciation
            book_value = self.cost - accumulated_depreciation
            
            schedule.append({
                'year': current_year,
                'beginning_book_value': self.cost - (accumulated_depreciation - annual_depreciation),
                'depreciation_expense': annual_depreciation,
                'accumulated_depreciation': accumulated_depreciation,
                'ending_book_value': book_value
            })
        
        return schedule
    
    def declining_balance_depreciation(self, rate: float = 2.0) -> List[Dict]:
        """
        Метод уменьшающегося остатка (ускоренная амортизация)
        
        Args:
            rate: Коэффициент ускорения (обычно 2.0 для двойного уменьшающегося остатка)
        """
        if rate <= 0:
            raise ValueError("Коэффициент должен быть больше 0")
        
        depreciation_rate = rate / self.useful_life
        
        schedule = []
        book_value = self.cost
        accumulated_depreciation = 0
        
        for year in range(self.useful_life):
            current_year = self.start_year + year
            beginning_book_value = book_value
            
            # Рассчитываем амортизацию за год
            depreciation_expense = book_value * depreciation_rate
            
            # Проверяем, чтобы балансовая стоимость не была меньше остаточной стоимости
            if book_value - depreciation_expense < self.salvage_value:
                depreciation_expense = book_value - self.salvage_value
            
            accumulated_depreciation += depreciation_expense
            book_value -= depreciation_expense
            
            schedule.append({
                'year': current_year,
                'beginning_book_value': beginning_book_value,
                'depreciation_expense': depreciation_expense,
                'accumulated_depreciation': accumulated_depreciation,
                'ending_book_value': book_value
            })
            
            # Если достигли остаточной стоимости, прекращаем амортизацию
            if book_value <= self.salvage_value:
                break
        
        return schedule
    
    def sum_of_years_digits_depreciation(self) -> List[Dict]:
        """
        Метод суммы лет (ускоренная амортизация)
        
        Формула: Годовая амортизация = (Оставшиеся годы / Сумма лет) × Амортизируемая база
        """
        sum_of_years = sum(range(1, self.useful_life + 1))
        
        schedule = []
        accumulated_depreciation = 0
        book_value = self.cost
        
        for year in range(self.useful_life):
            current_year = self.start_year + year
            beginning_book_value = book_value
            remaining_years = self.useful_life - year
            
            # Рассчитываем амортизацию за год
            depreciation_expense = (remaining_years / sum_of_years) * self.depreciable_base
            
            accumulated_depreciation += depreciation_expense
            book_value = self.cost - accumulated_depreciation
            
            schedule.append({
                'year': current_year,
                'beginning_book_value': beginning_book_value,
                'depreciation_expense': depreciation_expense,
                'accumulated_depreciation': accumulated_depreciation,
                'ending_book_value': book_value
            })
        
        return schedule


def format_currency(amount: float) -> str:
    """Форматирование денежных сумм"""
    return f"{amount:,.2f} ₽"


def print_depreciation_schedule(schedule: List[Dict], method_name: str):
    """Печать графика амортизации"""
    print(f"\n{'='*80}")
    print(f"ГРАФИК АМОРТИЗАЦИИ - {method_name.upper()}")
    print(f"{'='*80}")
    print(f"{'Год':<6} {'Нач. стоимость':<15} {'Амортизация':<15} {'Накопл. амор.':<15} {'Остат. стоимость':<15}")
    print("-" * 80)
    
    for entry in schedule:
        print(f"{entry['year']:<6} "
              f"{format_currency(entry['beginning_book_value']):<15} "
              f"{format_currency(entry['depreciation_expense']):<15} "
              f"{format_currency(entry['accumulated_depreciation']):<15} "
              f"{format_currency(entry['ending_book_value']):<15}")


def main():
    """Основная функция программы"""
    parser = argparse.ArgumentParser(
        description="Калькулятор амортизации основных средств",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры использования:
  python depreciation_calculator.py --cost 100000 --salvage 10000 --life 5
  python depreciation_calculator.py --cost 100000 --salvage 10000 --life 5 --method declining
  python depreciation_calculator.py --cost 100000 --salvage 10000 --life 5 --method sum-of-years
        """
    )
    
    parser.add_argument("--cost", type=float, required=True,
                       help="Первоначальная стоимость актива (руб.)")
    parser.add_argument("--salvage", type=float, required=True,
                       help="Остаточная стоимость актива (руб.)")
    parser.add_argument("--life", type=int, required=True,
                       help="Срок полезного использования (лет)")
    parser.add_argument("--start-year", type=int,
                       help="Начальный год (по умолчанию текущий год)")
    parser.add_argument("--method", choices=["straight", "declining", "sum-of-years", "all"],
                       default="straight",
                       help="Метод амортизации (по умолчанию: straight)")
    parser.add_argument("--rate", type=float, default=2.0,
                       help="Коэффициент для метода уменьшающегося остатка (по умолчанию: 2.0)")
    
    args = parser.parse_args()
    
    try:
        # Создаем калькулятор
        calc = DepreciationCalculator(args.cost, args.salvage, args.life, args.start_year)
        
        # Выводим информацию об активе
        print(f"\nИНФОРМАЦИЯ ОБ АКТИВЕ:")
        print(f"Первоначальная стоимость: {format_currency(args.cost)}")
        print(f"Остаточная стоимость: {format_currency(args.salvage)}")
        print(f"Срок полезного использования: {args.life} лет")
        print(f"Амортизируемая база: {format_currency(calc.depreciable_base)}")
        
        # Рассчитываем амортизацию по выбранному методу
        if args.method == "straight" or args.method == "all":
            schedule = calc.straight_line_depreciation()
            print_depreciation_schedule(schedule, "Прямолинейный метод")
        
        if args.method == "declining" or args.method == "all":
            schedule = calc.declining_balance_depreciation(args.rate)
            print_depreciation_schedule(schedule, f"Уменьшающийся остаток (коэф. {args.rate})")
        
        if args.method == "sum-of-years" or args.method == "all":
            schedule = calc.sum_of_years_digits_depreciation()
            print_depreciation_schedule(schedule, "Сумма лет")
            
    except ValueError as e:
        print(f"Ошибка: {e}")
        return 1
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())