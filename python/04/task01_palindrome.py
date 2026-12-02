"""День 4, задание 1: палиндром без учёта регистра и пробелов.

Пример: «А роза упала на лапу Азора» — палиндром.
"""


def is_palindrome(text: str) -> bool:
    """Возвращает True, если фраза читается одинаково в обе стороны."""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


def main() -> None:
    text = input("Введите фразу: ")
    if is_palindrome(text):
        print("Это палиндром.")
    else:
        print("Это не палиндром.")


if __name__ == "__main__":
    main()
