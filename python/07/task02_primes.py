"""День 7, задание 2: is_prime и primes_up_to, где вторая использует первую.

Простые числа — те, что делятся только на 1 и на себя.
"""

from math import isqrt


def is_prime(n: int) -> bool:
    """Возвращает True, если n — простое число (> 1)."""
    if n < 2:
        return False
    for divisor in range(2, isqrt(n) + 1):
        if n % divisor == 0:
            return False
    return True


def primes_up_to(n: int) -> list[int]:
    """Список простых чисел от 2 до n включительно, через is_prime."""
    return [x for x in range(2, n + 1) if is_prime(x)]


def main() -> None:
    print("is_prime(1):", is_prime(1))
    print("is_prime(2):", is_prime(2))
    print("is_prime(17):", is_prime(17))
    print("is_prime(20):", is_prime(20))
    print("Простые до 50:", primes_up_to(50))


if __name__ == "__main__":
    main()
