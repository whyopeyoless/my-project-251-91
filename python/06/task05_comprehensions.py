"""День 6, задание 5: переписать три цикла из прошлых дней через генераторы.

1) Квадраты чётных чисел (из теории дня 6) — было циклом, стало списковым генератором.
2) Длины слов словаря — словарный генератор.
3) Топ-5 слов из дня 6 — было циклом, теперь через Counter + генераторное выражение.
"""

from collections import Counter


def squares_of_even(limit: int) -> list[int]:
    """Генератор списка: квадраты чётных чисел от 0 до limit-1."""
    return [x ** 2 for x in range(limit) if x % 2 == 0]


def word_lengths(words: list[str]) -> dict[str, int]:
    """Генератор словаря: слово → его длина."""
    return {w: len(w) for w in words}


def top5_words(text: str) -> list[tuple[str, int]]:
    """Топ-5 слов: Counter над генератором очищенных слов."""
    import re
    cleaned = (w for w in re.split(r"[^a-zа-яё0-9]+", text.lower()) if w)
    return Counter(cleaned).most_common(5)


def main() -> None:
    print("Квадраты чётных от 0 до 9:", squares_of_even(10))
    print("Длины слов:", word_lengths(["кот", "собака", "ёж", "попугай"]))
    print("Топ-5 слов:", top5_words(
        "раз два раз три раз два раз раз пять четыре три два раз"
    ))


if __name__ == "__main__":
    main()
