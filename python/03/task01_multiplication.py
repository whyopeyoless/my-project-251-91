"""День 3, задание 1: таблица умножения 10×10.

Вложенными циклами, с выравниванием через f"{x:4}".
"""


def multiplication_table(size: int = 10) -> None:
    """Печатает таблицу умножения size×size."""
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            print(f"{i * j:4}", end="")
        print()  # переход на новую строку после каждой строки таблицы


if __name__ == "__main__":
    multiplication_table()
