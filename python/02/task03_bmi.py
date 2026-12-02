"""День 2, задание 3: индекс массы тела (ИМТ) с категорией.

ИМТ = вес / рост² (рост в метрах).
"""


def bmi_category(weight: float, height: float) -> tuple[float, str]:
    """Возвращает (значение ИМТ, название категории)."""
    index = weight / height ** 2
    if index < 18.5:
        category = "Недостаточный вес"
    elif index < 25:
        category = "Норма"
    elif index < 30:
        category = "Избыточный вес"
    else:
        category = "Ожирение"
    return index, category


def main() -> None:
    weight = float(input("Вес, кг: "))
    height = float(input("Рост, м: "))
    index, category = bmi_category(weight, height)
    print(f"ИМТ = {index:.1f} — {category}")


if __name__ == "__main__":
    main()
