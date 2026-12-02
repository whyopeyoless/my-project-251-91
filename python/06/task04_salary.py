"""День 6, задание 4: средняя зарплата по отделам.

Из списка словарей сотрудников через defaultdict(list).
"""

from collections import defaultdict


def average_salary_by_dept(employees: list[dict]) -> dict[str, float]:
    """Группирует зарплаты по отделам и возвращает средние."""
    buckets: dict[str, list[float]] = defaultdict(list)
    for emp in employees:
        buckets[emp["dept"]].append(emp["salary"])
    return {dept: sum(salaries) / len(salaries) for dept, salaries in buckets.items()}


def main() -> None:
    employees = [
        {"name": "Аня", "dept": "IT", "salary": 120_000},
        {"name": "Боря", "dept": "IT", "salary": 150_000},
        {"name": "Вася", "dept": "HR", "salary": 80_000},
        {"name": "Галя", "dept": "HR", "salary": 90_000},
        {"name": "Даша", "dept": "IT", "salary": 200_000},
        {"name": "Егор", "dept": "Sales", "salary": 110_000},
    ]
    for dept, avg in average_salary_by_dept(employees).items():
        print(f"{dept}: средняя зарплата {avg:,.0f} ₽")


if __name__ == "__main__":
    main()
