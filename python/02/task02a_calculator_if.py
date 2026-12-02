"""День 2, задание 2: калькулятор на if/elif.

Два числа и операция (+ - * /) с защитой от деления на ноль.
"""


def calculate_if(a: float, b: float, op: str) -> float | str:
    """Калькулятор на if/elif. Возвращает число или сообщение об ошибке."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return "Ошибка: деление на ноль"
        return a / b
    return f"Неизвестная операция: {op}"


def main() -> None:
    a = float(input("Первое число: "))
    b = float(input("Второе число: "))
    op = input("Операция (+ - * /): ").strip()
    result = calculate_if(a, b, op)
    print(f"{a} {op} {b} = {result}")


if __name__ == "__main__":
    main()
