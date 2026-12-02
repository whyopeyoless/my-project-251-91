"""День 7, задание 3: рекурсия — числа Фибоначчи и сумма вложенного списка.

Пример вложенного списка: [1, [2, [3, 4]], 5] → 15.
"""


def fibonacci(n: int) -> int:
    """n-е число Фибоначчи (0, 1, 1, 2, 3, 5, ...). Рекурсивно."""
    if n < 0:
        raise ValueError("n должно быть неотрицательным")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def deep_sum(items: list) -> int:
    """Сумма чисел во вложенной структуре вида [1, [2, [3, 4]], 5]."""
    total = 0
    for item in items:
        if isinstance(item, list):
            total += deep_sum(item)
        elif isinstance(item, (int, float)):
            total += item
    return total


def main() -> None:
    print("Фибоначчи 0..10:", [fibonacci(i) for i in range(11)])
    nested = [1, [2, [3, 4]], 5]
    print(f"Сумма вложенного списка {nested} = {deep_sum(nested)}")


if __name__ == "__main__":
    main()
