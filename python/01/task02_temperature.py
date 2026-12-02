"""День 1, задание 2: конвертер температуры °C → °F.

Формула: F = C × 9/5 + 32.
"""


def c_to_f(celsius: float) -> float:
    """Переводит градусы Цельсия в Фаренгейты."""
    return celsius * 9 / 5 + 32


def main() -> None:
    c = float(input("Введите температуру в °C: "))
    f = c_to_f(c)
    print(f"{c} °C = {f:.1f} °F")


if __name__ == "__main__":
    main()
