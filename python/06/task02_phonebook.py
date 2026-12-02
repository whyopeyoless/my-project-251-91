"""День 6, задание 2: телефонная книжка на словаре.

Команды: add <имя> <телефон>, find <имя>, del <имя>, show, exit.
"""


def main() -> None:
    phonebook: dict[str, str] = {}
    print("=== Телефонная книжка ===")
    print("Команды: add <имя> <телефон>, find <имя>, del <имя>, show, exit")
    while True:
        command = input("> ").strip()
        if not command:
            continue
        parts = command.split()
        cmd = parts[0].lower()
        if cmd == "exit":
            print("Пока!")
            break
        if cmd == "add":
            if len(parts) < 3:
                print("Пример: add иван +79991234567")
                continue
            name, phone = parts[1], parts[2]
            phonebook[name] = phone
            print(f"Добавлен/обновлён: {name} → {phone}")
        elif cmd == "find":
            if len(parts) < 2:
                print("Пример: find иван")
                continue
            name = parts[1]
            print(phonebook.get(name, f"«{name}» не найден"))
        elif cmd == "del":
            if len(parts) < 2:
                print("Пример: del иван")
                continue
            name = parts[1]
            if phonebook.pop(name, None) is not None:
                print(f"Удалён: {name}")
            else:
                print(f"«{name}» нет в книжке")
        elif cmd == "show":
            if not phonebook:
                print("Книжка пуста.")
            else:
                for name, phone in phonebook.items():
                    print(f"{name} → {phone}")
        else:
            print("Неизвестная команда. Доступны: add, find, del, show, exit")


if __name__ == "__main__":
    main()
