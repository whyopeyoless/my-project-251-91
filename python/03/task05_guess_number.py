"""День 3, задание 5: «Угадай число» с лимитом 7 попыток и повтором игры.

Компьютер загадывает число от 1 до 100, у игрока 7 попыток.
После каждого раунда предлагается сыграть ещё.
"""

import random


def play_round() -> bool:
    """Один раунд игры. Возвращает True, если игрок угадал."""
    secret = random.randint(1, 100)
    max_attempts = 7
    print(f"\nЯ загадал число от 1 до 100. У вас {max_attempts} попыток.")
    for attempt in range(1, max_attempts + 1):
        guess = int(input(f"Попытка {attempt}/{max_attempts}. Ваш вариант: "))
        if guess < secret:
            print("Больше")
        elif guess > secret:
            print("Меньше")
        else:
            print(f"Угадали за {attempt} попыток!")
            return True
    print(f"Попытки кончились. Загаданное число было {secret}.")
    return False


def main() -> None:
    print("=== Угадай число ===")
    while True:
        play_round()
        again = input("Сыграть ещё? (да/нет): ").strip().lower()
        if again not in ("да", "yes", "y", "д", "lf"):
            print("Спасибо за игру!")
            break


if __name__ == "__main__":
    main()
