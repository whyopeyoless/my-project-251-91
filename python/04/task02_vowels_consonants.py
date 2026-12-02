"""День 4, задание 2: подсчёт гласных и согласных во введённом тексте.

Считаем только буквы; «ь», «ъ», «y» и т. п. не относим ни к тем, ни к другим.
"""


def count_vowels_consonants(text: str) -> tuple[int, int]:
    """Возвращает (количество гласных, количество согласных)."""
    vowels = set("аеёиоуыэюяaeiou")
    cons = set("бвгджзйклмнпрстфхцчшщbcdfghjklmnpqrstvwxyz")
    n_v, n_c = 0, 0
    for ch in text.lower():
        if ch in vowels:
            n_v += 1
        elif ch in cons:
            n_c += 1
    return n_v, n_c


def main() -> None:
    text = input("Введите текст: ")
    v, c = count_vowels_consonants(text)
    print(f"Гласных: {v}, согласных: {c}")


if __name__ == "__main__":
    main()
