"""День 1, задание 3: часы, минуты, секунды из числа секунд.

Используем целочисленное деление // и остаток %.
"""


def seconds_to_hms(total_seconds: int) -> tuple[int, int, int]:
    """Возвращает (часы, минуты, секунды) для заданного числа секунд."""
    hours = total_seconds // 3600
    minutes = total_seconds % 3600 // 60
    seconds = total_seconds % 60
    return hours, minutes, seconds


def main() -> None:
    total = int(input("Введите количество секунд: "))
    h, m, s = seconds_to_hms(total)
    print(f"{total} с = {h} ч {m} мин {s} с")


if __name__ == "__main__":
    main()
