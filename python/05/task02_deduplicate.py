"""День 5, задание 2: удалить дубликаты из списка, сохранив порядок.

Используем множество как «уже видели», но порядок поддерживаем вручную.
"""


def deduplicate(items: list) -> list:
    """Возвращает список без дубликатов в порядке первого появления."""
    seen: set = set()
    result: list = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def main() -> None:
    raw = input("Введите элементы через пробел: ")
    items = raw.split()
    print("Без дубликатов:", deduplicate(items))


if __name__ == "__main__":
    main()
