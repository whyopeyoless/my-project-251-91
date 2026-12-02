"""День 4, задание 4: ФИО в формате «Фамилия И. О.».

Пример: «иванов иван иванович» → «Иванов И. И.»
"""


def format_full_name(full_name: str) -> str:
    """Превращает «фамилия имя отчество» в «Фамилия И. О.»."""
    parts = full_name.split()
    if len(parts) < 2:
        return full_name.title()  # только фамилия — оставляем как есть
    surname = parts[0].capitalize()
    initials = " ".join(f"{p[0].upper()}." for p in parts[1:])
    return f"{surname} {initials}"


def main() -> None:
    full_name = input("Введите ФИО: ").strip()
    print(format_full_name(full_name))


if __name__ == "__main__":
    main()
