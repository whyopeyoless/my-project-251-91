"""День 5, задание 3: развернуть список тремя способами.

1) срезом [::-1], 2) методом list.reverse(), 3) циклом.
Все три функции не меняют исходный список (возвращают новый),
кроме варианта с reverse(), который меняет копию.
"""


def reverse_slice(items: list) -> list:
    """Разворот срезом — создаёт новый список."""
    return items[::-1]


def reverse_method(items: list) -> list:
    """Разворот методом .reverse() — на копии, исходник не трогаем."""
    copy = items.copy()
    copy.reverse()
    return copy


def reverse_loop(items: list) -> list:
    """Разворот циклом — собираем новый список с конца."""
    result: list = []
    for item in items:
        result.insert(0, item)
    return result


def main() -> None:
    items = [1, 2, 3, 4, 5]
    print("Исходный:    ", items)
    print("Срезом:      ", reverse_slice(items))
    print("Методом:     ", reverse_method(items))
    print("Циклом:      ", reverse_loop(items))
    print("Исходный ещё:", items, "(не изменился)")


if __name__ == "__main__":
    main()
