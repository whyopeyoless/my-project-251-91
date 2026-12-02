"""День 4, задание 5: проверка пароля.

Требования: не менее 8 символов, есть цифра, есть заглавная и строчная буквы.
Выводит, чего именно не хватает.
"""


def password_issues(password: str) -> list[str]:
    """Возвращает список замечаний к паролю (пустой список — пароль надёжный)."""
    issues: list[str] = []
    if len(password) < 8:
        issues.append("не менее 8 символов")
    if not any(ch.isdigit() for ch in password):
        issues.append("хотя бы одну цифру")
    if not any(ch.isupper() for ch in password):
        issues.append("хотя бы одну заглавную букву")
    if not any(ch.islower() for ch in password):
        issues.append("хотя бы одну строчную букву")
    return issues


def main() -> None:
    password = input("Введите пароль: ")
    issues = password_issues(password)
    if not issues:
        print("Пароль надёжный.")
    else:
        print("Паролю не хватает: " + "; ".join(issues) + ".")


if __name__ == "__main__":
    main()
