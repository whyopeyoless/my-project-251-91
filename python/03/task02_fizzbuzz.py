"""День 3, задание 2: FizzBuzz от 1 до 100.

Числа, кратные 3 — Fizz, кратные 5 — Buzz, кратные 15 — FizzBuzz.
"""


def fizzbuzz(limit: int = 100) -> list[str]:
    """Возвращает список строк FizzBuzz для чисел от 1 до limit."""
    result: list[str] = []
    for n in range(1, limit + 1):
        if n % 15 == 0:
            result.append("FizzBuzz")
        elif n % 3 == 0:
            result.append("Fizz")
        elif n % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(n))
    return result


if __name__ == "__main__":
    for line in fizzbuzz():
        print(line)
