"""День 5, задание 1: среднее, медиана и второе по величине значение.

Вводятся числа через пробел.
"""


def stats(numbers: list[float]) -> tuple[float, float, float | None]:
    """Возвращает (среднее, медиана, второе по величине)."""
    if not numbers:
        raise ValueError("Список пуст")
    mean = sum(numbers) / len(numbers)
    ordered = sorted(numbers)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 1:
        median = ordered[mid]
    else:
        median = (ordered[mid - 1] + ordered[mid]) / 2
    # Второе по величине: самое большое среди тех, что меньше максимума.
    unique_desc = sorted(set(numbers), reverse=True)
    second = unique_desc[1] if len(unique_desc) >= 2 else None
    return mean, median, second


def main() -> None:
    raw = input("Введите числа через пробел: ")
    numbers = [float(x) for x in raw.split()]
    mean, median, second = stats(numbers)
    print(f"Среднее: {mean}")
    print(f"Медиана: {median}")
    print(f"Второе по величине: {second}")


if __name__ == "__main__":
    main()
