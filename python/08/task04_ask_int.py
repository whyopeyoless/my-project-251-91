"""День 8, задание 4: безопасный ввод ask_int(prompt, min_value, max_value).

Переспрашивает, пока не получит целое число в диапазоне [min_value, max_value].
В бесконечном цикле невалидный ввод не роняет программу.
"""


def ask_int(prompt: str, min_value: int | None = None, max_value: int | None = None) -> int:
    """Возвращает целое число в диапазоне. Переспрашивает при ошибках."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Это не целое число, попробуйте ещё раз.")
            continue
        if min_value is not None and value < min_value:
            print(f"Число должно быть не меньше {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Число должно быть не больше {max_value}.")
            continue
        return value


def main() -> None:
    print("=== Демо ask_int ===")
    age = ask_int("Сколько вам лет? ", 0, 150)
    print(f"Возраст: {age}")
    grade = ask_int("Оценка от 1 до 5: ", 1, 5)
    print(f"Оценка: {grade}")
    free = ask_int("Любое целое число: ")
    print(f"Введено: {free}")


if __name__ == "__main__":
    main()
