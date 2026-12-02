"""День 2, задание 1: високосный ли год.

Год високосный, если делится на 4 и не делится на 100,
либо делится на 400.
"""


def is_leap(year: int) -> bool:
    """Возвращает True, если год високосный."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def main() -> None:
    year = int(input("Введите год: "))
    if is_leap(year):
        print(f"{year} — високосный год (366 дней).")
    else:
        print(f"{year} — невисокосный год (365 дней).")


if __name__ == "__main__":
    main()
