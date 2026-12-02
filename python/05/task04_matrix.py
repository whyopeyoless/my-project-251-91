"""День 5, задание 4: матрица 3×3 — транспонирование и сумма диагонали.

Матрица задаётся в коде; для учебных целей так нагляднее.
"""


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    """Возвращает транспонированную матрицу (строки ↔ столбцы)."""
    return [[matrix[r][c] for r in range(len(matrix))] for c in range(len(matrix[0]))]


def diagonal_sum(matrix: list[list[int]]) -> int:
    """Сумма элементов главной диагонали квадратной матрицы."""
    return sum(matrix[i][i] for i in range(len(matrix)))


def main() -> None:
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    print("Исходная матрица:")
    for row in matrix:
        print(row)
    print("Транспонированная:")
    for row in transpose(matrix):
        print(row)
    print(f"Сумма главной диагонали: {diagonal_sum(matrix)}")


if __name__ == "__main__":
    main()
