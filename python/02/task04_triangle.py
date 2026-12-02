"""День 2, задание 4: тип треугольника по трём сторонам.

Проверяет, можно ли построить треугольник, и определяет его тип.
"""


def triangle_type(a: float, b: float, c: float) -> str:
    """Возвращает тип треугольника или сообщение, что построить нельзя."""
    sides = sorted([a, b, c])
    if sides[0] + sides[1] <= sides[2]:
        return "Треугольник построить нельзя"
    if a <= 0 or b <= 0 or c <= 0:
        return "Стороны должны быть положительными"
    if a == b == c:
        return "Равносторонний"
    if a == b or b == c or a == c:
        return "Равнобедренный"
    return "Разносторонний"


def main() -> None:
    a = float(input("Сторона a: "))
    b = float(input("Сторона b: "))
    c = float(input("Сторона c: "))
    print(triangle_type(a, b, c))


if __name__ == "__main__":
    main()
