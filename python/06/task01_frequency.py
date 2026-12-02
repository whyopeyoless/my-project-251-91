"""День 6, задание 1: частотный словарь — топ-5 слов.

Сначала вручную (через dict.get), потом через collections.Counter.
Без учёта регистра и знаков препинания.
"""

from collections import Counter


def clean_text(text: str) -> list[str]:
    """Разбивает текст на слова: нижний регистр, удаление пунктуации."""
    import re
    return [w for w in re.split(r"[^a-zа-яё0-9]+", text.lower()) if w]


def top_words_manual(text: str, n: int = 5) -> list[tuple[str, int]]:
    """Топ-n слов вручную через dict.get."""
    counts: dict[str, int] = {}
    for word in clean_text(text):
        counts[word] = counts.get(word, 0) + 1
    return sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:n]


def top_words_counter(text: str, n: int = 5) -> list[tuple[str, int]]:
    """Тот же результат через Counter.most_common."""
    return Counter(clean_text(text)).most_common(n)


def main() -> None:
    sample = (
        "Раз, раз — раз два, ТРИ! Два два два; раз четыре четыре четыре четыре "
        "пять пять пять пять пять."
    )
    print("Топ-5 вручную: ", top_words_manual(sample))
    print("Топ-5 Counter: ", top_words_counter(sample))
    assert top_words_manual(sample) == top_words_counter(sample)


if __name__ == "__main__":
    main()
