"""День 3, задание 4: все простые числа до N.

Проверка простоты через for ... else: else срабатывает, если не было break.
"""


def is_prime(n: int) -> bool:
    """Возвращает True, если n — простое число (> 1)."""
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False  # составное — break не нужен, return прерывает цикл
    return True


def primes_up_to(n: int) -> list[int]:
    """Возвращает список простых чисел от 2 до n включительно.

    Здесь намеренно используется for ... else, чтобы отработать приём из теории:
    else у for выполняется, если цикл не прерван break.
    """
    primes: list[int] = []
    for candidate in range(2, n + 1):
        for divisor in range(2, int(candidate ** 0.5) + 1):
            if candidate % divisor == 0:
                break  # нашли делитель — составное
        else:
            # ни одного делителя не нашли — простое
            primes.append(candidate)
    return primes


def main() -> None:
    n = int(input("До какого числа искать простые? "))
    print(primes_up_to(n))


if __name__ == "__main__":
    main()
