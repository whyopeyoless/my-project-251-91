"""День 7, задание 1: вынести в функции проверку пароля, палиндром и шифр Цезаря.

Берём логику из дня 4, оформляем как переиспользуемые функции.
"""

import re


def check_password(password: str) -> list[str]:
    """Возвращает список замечаний к паролю (пустой — пароль надёжный)."""
    issues: list[str] = []
    if len(password) < 8:
        issues.append("не менее 8 символов")
    if not any(ch.isdigit() for ch in password):
        issues.append("хотя бы одну цифру")
    if not any(ch.isupper() for ch in password):
        issues.append("хотя бы одну заглавную букву")
    if not any(ch.islower() for ch in password):
        issues.append("хотя бы одну строчную букву")
    return issues


def is_palindrome(text: str) -> bool:
    """True, если фраза читается одинаково в обе стороны (без регистра и пробелов)."""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


def _shift_char(ch: str, shift: int) -> str:
    """Сдвиг одного символа в пределах своего алфавита (русский/латиница)."""
    if "а" <= ch <= "я":
        return chr((ord(ch) - ord("а") + shift) % 32 + ord("а"))
    if "А" <= ch <= "Я":
        return chr((ord(ch) - ord("А") + shift) % 32 + ord("А"))
    if "a" <= ch <= "z":
        return chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
    if "A" <= ch <= "Z":
        return chr((ord(ch) - ord("A") + shift) % 26 + ord("A"))
    return ch


def caesar(text: str, shift: int) -> str:
    """Шифр Цезаря: сдвиг букв на shift позиций."""
    return "".join(_shift_char(ch, shift) for ch in text)


def main() -> None:
    print("Пароль 'qwerty':", check_password("qwerty"))
    print("Пароль 'Qwerty1!':", check_password("Qwerty1!"))
    print("Палиндром 'А роза упала на лапу Азора':", is_palindrome("А роза упала на лапу Азора"))
    enc = caesar("Привет, Hello", 3)
    print("Цезарь +3:", enc, "| обратно:", caesar(enc, -3))


if __name__ == "__main__":
    main()
