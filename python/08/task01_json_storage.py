"""День 8, задание 1: сохранение/загрузка «Учёта расходов» в JSON.

Файл expenses.json создаётся рядом с этим скриптом. Если файла нет
или он повреждён — программа не падает, а начинает с пустого списка.

Это самостоятельная мини-версия проекта, чтобы отработать работу с JSON.
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.json")
CATEGORIES = ("еда", "транспорт", "жильё", "развлечения", "прочее")


def load_expenses() -> list[dict]:
    """Загружает расходы из JSON. При любой ошибке возвращает пустой список."""
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open(encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        print(f"Не удалось прочитать {DATA_FILE.name}: {exc}. Начинаем с пустого списка.")
        return []
    if not isinstance(data, list):
        print("Файл повреждён: ожидался список. Начинаем с пустого списка.")
        return []
    return data


def save_expenses(expenses: list[dict]) -> None:
    """Сохраняет расходы в JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


def demo() -> None:
    """Демонстрация: грузим, добавляем пару трат, сохраняем, снова грузим."""
    expenses = load_expenses()
    print(f"Загружено записей: {len(expenses)}")
    expenses.append({"date": "2026-12-02", "category": "еда", "amount": 250, "comment": "кофе"})
    expenses.append({"date": "2026-12-02", "category": "транспорт", "amount": 60, "comment": "метро"})
    save_expenses(expenses)
    print(f"Сохранено записей: {len(expenses)}")
    print("Перечитываем:", load_expenses())


if __name__ == "__main__":
    demo()
