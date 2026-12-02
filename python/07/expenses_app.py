"""День 7, проект недели: консольный «Учёт расходов».

Расход — словарь {"date", "category", "amount", "comment"}.
Меню: добавить, показать все, итог по категориям, самая дорогая таха,
удалить по номеру, выход. Каждый пункт — отдельная функция; main() — только меню.
Проверка ввода: сумма — положительное число, категория — из фиксированного списка.

В день 8 сюда добавится сохранение/загрузка JSON; в день 9 проект перепишется на классах.
"""

from datetime import date


CATEGORIES = ("еда", "транспорт", "жильё", "развлечения", "прочее")


def _ask_amount() -> float:
    """Переспрашивает, пока не получит положительное число."""
    while True:
        raw = input("Сумма, ₽: ").strip()
        try:
            value = float(raw)
        except ValueError:
            print("Это не число, попробуйте ещё раз.")
            continue
        if value <= 0:
            print("Сумма должна быть положительной.")
            continue
        return value


def _ask_category() -> str:
    """Переспрашивает, пока категория не окажется из списка."""
    print("Доступные категории:", ", ".join(CATEGORIES))
    while True:
        raw = input("Категория: ").strip().lower()
        if raw in CATEGORIES:
            return raw
        print("Нет такой категории, выберите из списка.")


def add_expense(expenses: list[dict]) -> None:
    """Спрашивает данные и добавляет новый расход в список."""
    print("\n— Добавление расхода —")
    amount = _ask_amount()
    category = _ask_category()
    comment = input("Комментарий (можно пусто): ").strip()
    expenses.append({
        "date": date.today().isoformat(),
        "category": category,
        "amount": amount,
        "comment": comment,
    })
    print("Расход добавлен.")


def show_all(expenses: list[dict]) -> None:
    """Печатает все расходы с номерами."""
    print("\n— Все расходы —")
    if not expenses:
        print("Расходов пока нет.")
        return
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['date']} | {exp['category']:14} | {exp['amount']:>8.2f} ₽ | {exp['comment']}")


def total_by_category(expenses: list[dict]) -> None:
    """Итог по каждой категории."""
    print("\n— Итог по категориям —")
    if not expenses:
        print("Расходов пока нет.")
        return
    totals: dict[str, float] = {}
    for exp in expenses:
        totals[exp["category"]] = totals.get(exp["category"], 0) + exp["amount"]
    for category in CATEGORIES:
        if category in totals:
            print(f"{category:14}: {totals[category]:>8.2f} ₽")


def most_expensive(expenses: list[dict]) -> None:
    """Самая дорогая трата."""
    print("\n— Самая дорогая трата —")
    if not expenses:
        print("Расходов пока нет.")
        return
    top = max(expenses, key=lambda e: e["amount"])
    print(
        f"{top['date']} | {top['category']} | {top['amount']:.2f} ₽ | {top['comment']}"
    )


def delete_by_number(expenses: list[dict]) -> None:
    """Удаляет расход по номеру из списка."""
    print("\n— Удаление расхода —")
    show_all(expenses)
    if not expenses:
        return
    raw = input("Номер для удаления: ").strip()
    try:
        number = int(raw)
    except ValueError:
        print("Нужно ввести номер.")
        return
    if not 1 <= number <= len(expenses):
        print("Нет такого номера.")
        return
    removed = expenses.pop(number - 1)
    print(f"Удалён: {removed['category']} на {removed['amount']:.2f} ₽")


MENU = [
    ("1", "Добавить расход", add_expense),
    ("2", "Показать все", show_all),
    ("3", "Итог по категориям", total_by_category),
    ("4", "Самая дорогая трата", most_expensive),
    ("5", "Удалить по номеру", delete_by_number),
]


def main() -> None:
    """Содержит только цикл меню — вся работа в отдельных функциях."""
    expenses: list[dict] = []
    print("=== Учёт расходов ===")
    while True:
        print("\nМеню:")
        for key, label, _ in MENU:
            print(f"  {key}. {label}")
        print("  0. Выход")
        choice = input("> ").strip()
        if choice == "0":
            print("Пока! Не забудьте закоммитить код в Git.")
            break
        action = next((fn for key, _, fn in MENU if key == choice), None)
        if action is None:
            print("Нет такого пункта меню.")
            continue
        action(expenses)


if __name__ == "__main__":
    main()
