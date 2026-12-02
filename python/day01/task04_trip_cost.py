"""День 1, задание 4: расчёт стоимости поездки.

Ввод: расстояние (км), расход топлива на 100 км (л), цена литра (₽).
"""


def trip_cost(distance: float, consumption_per_100: float, price_per_liter: float) -> float:
    """Стоимость поездки = (расстояние / 100) * расход * цена за литр."""
    liters_needed = distance / 100 * consumption_per_100
    return liters_needed * price_per_liter


def main() -> None:
    distance = float(input("Расстояние, км: "))
    consumption = float(input("Расход топлива на 100 км, л: "))
    price = float(input("Цена литра, ₽: "))
    cost = trip_cost(distance, consumption, price)
    print(f"Стоимость поездки: {cost:.2f} ₽")


if __name__ == "__main__":
    main()
