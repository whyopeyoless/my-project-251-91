"""День 8, задание 3: CSV с оценками → CSV со средним баллом каждого.

Читает input.csv (колонки: name,math,physics,history), пишет output.csv
с колонками name,average. Использует csv.DictReader/DictWriter.
Для учебного примера создаёт input.csv автоматически, если его нет.
"""

import csv
from pathlib import Path

INPUT_FILE = Path(__file__).with_name("input.csv")
OUTPUT_FILE = Path(__file__).with_name("output.csv")
SUBJECTS = ("math", "physics", "history")


def make_sample_input() -> None:
    """Создаёт пример input.csv, если файла ещё нет."""
    if INPUT_FILE.exists():
        return
    rows = [
        {"name": "Аня", "math": "5", "physics": "4", "history": "5"},
        {"name": "Боря", "math": "3", "physics": "3", "history": "4"},
        {"name": "Вася", "math": "4", "physics": "5", "history": "5"},
    ]
    with INPUT_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", *SUBJECTS])
        writer.writeheader()
        writer.writerows(rows)


def average_grades(input_path: Path, output_path: Path) -> None:
    """Считает средний балл каждого ученика и пишет новый CSV."""
    with input_path.open(encoding="utf-8", newline="") as f_in:
        reader = csv.DictReader(f_in)
        rows = list(reader)
    with output_path.open("w", encoding="utf-8", newline="") as f_out:
        writer = csv.DictWriter(f_out, fieldnames=["name", "average"])
        writer.writeheader()
        for row in rows:
            grades = [int(row[subj]) for subj in SUBJECTS if row.get(subj)]
            avg = sum(grades) / len(grades) if grades else 0
            writer.writerow({"name": row["name"], "average": f"{avg:.2f}"})


def main() -> None:
    make_sample_input()
    average_grades(INPUT_FILE, OUTPUT_FILE)
    print(f"Прочитано: {INPUT_FILE.name}")
    print(f"Записано: {OUTPUT_FILE.name}")
    with OUTPUT_FILE.open(encoding="utf-8") as f:
        print(f.read())


if __name__ == "__main__":
    main()
