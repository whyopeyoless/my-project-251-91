"""День 6, задание 3: два списка учеников — кто ходит в оба, кто только в один.

Используем операции над множествами: &, -.
"""


def compare_groups(group_a: list[str], group_b: list[str]) -> dict[str, list[str]]:
    """Возвращает словарь с тремя списками: both, only_a, only_b."""
    a, b = set(group_a), set(group_b)
    return {
        "both": sorted(a & b),
        "only_a": sorted(a - b),
        "only_b": sorted(b - a),
    }


def main() -> None:
    group_a = ["Аня", "Боря", "Вася", "Галя"]
    group_b = ["Вася", "Галя", "Даша", "Егор"]
    result = compare_groups(group_a, group_b)
    print("Ходят в оба кружка :", result["both"])
    print("Только в первом    :", result["only_a"])
    print("Только во втором   :", result["only_b"])


if __name__ == "__main__":
    main()
