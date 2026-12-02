"""День 4, задание 3: шифр Цезаря — шифрование и расшифровка.

Сдвиг букв на N позиций по алфавиту. Только русские и латинские буквы;
остальные символы пропускаются без изменений. Используем ord() и chr().
"""


def _shift_char(ch: str, shift: int) -> str:
    """Сдвигает один символ на shift позиций в пределах своего алфавита."""
    if "а" <= ch <= "я":
        base = ord("а")
        return chr((ord(ch) - base + shift) % 32 + base)
    if "А" <= ch <= "Я":
        base = ord("А")
        return chr((ord(ch) - base + shift) % 32 + base)
    if "a" <= ch <= "z":
        base = ord("a")
        return chr((ord(ch) - base + shift) % 26 + base)
    if "A" <= ch <= "Z":
        base = ord("A")
        return chr((ord(ch) - base + shift) % 26 + base)
    return ch  # не буква — без изменений


def caesar(text: str, shift: int) -> str:
    """Шифрует текст шифром Цезаря со сдвигом shift (может быть отрицательным)."""
    return "".join(_shift_char(ch, shift) for ch in text)


def main() -> None:
    text = input("Введите текст: ")
    shift = int(input("Сдвиг: "))
    encrypted = caesar(text, shift)
    decrypted = caesar(encrypted, -shift)
    print(f"Зашифровано: {encrypted}")
    print(f"Расшифровано: {decrypted}")


if __name__ == "__main__":
    main()
