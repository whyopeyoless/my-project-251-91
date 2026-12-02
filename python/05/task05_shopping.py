"""День 5, задание 5: консольный список покупок.

Команды: add <товар>, del <товар>, show, exit.
Покажем, как список хранит состояние внутри программы.
"""


def main() -> None:
    shopping: list[str] = []
    print("=== Список покупок ===")
    print("Команды: add <товар>, del <товар>, show, exit")
    while True:
        command = input("> ").strip()
        if not command:
            continue
        parts = command.split(maxsplit=1)
        cmd = parts[0].lower()
        if cmd == "exit":
            print("Пока!")
            break
        if cmd == "show":
            if not shopping:
                print("Список пуст.")
            else:
                for i, item in enumerate(shopping, 1):
                    print(f"{i}. {item}")
        elif cmd == "add":
            if len(parts) < 2:
                print("Что добавить? Пример: add молоко")
                continue
            shopping.append(parts[1])
            print(f"Добавлено: {parts[1]}")
        elif cmd == "del":
            if len(parts) < 2:
                print("Что удалить? Пример: del молоко")
                continue
            target = parts[1]
            if target in shopping:
                shopping.remove(target)
                print(f"Удалено: {target}")
            else:
                print(f"«{target}» нет в списке.")
        else:
            print("Неизвестная команда. Доступны: add, del, show, exit")


if __name__ == "__main__":
    main()
