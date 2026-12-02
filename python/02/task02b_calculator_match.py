"""День 2, задание 2 (версия match): калькулятор на match/case.

Та же логика, но через структурное сопоставление (Python 3.10+).
"""


def calculate_match(a: float, b: float, op: str) -> float | str:
    """Калькулятор на match. Возвращает число или сообщение об ошибке."""
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            return a / b if b != 0 else "Ошибка: деление на ноль"
        case _:
            return f"Неизвестная операция: {op}"


def main() -> None:
    a = float(input("Первое число: "))
    b = float(input("Второе число: "))
    op = input("Операция (+ - * /): ").strip()
    result = calculate_match(a, b, op)
    print(f"{a} {op} {b} = {result}")


if __name__ == "__main__":
    main()
