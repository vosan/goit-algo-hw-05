import timeit
from utils.boyer_moore_search import boyer_moore_search
from utils.kmp_search import kmp_search
from utils.rabin_karp_search import rabin_karp_search


def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def pick_existing_substring(text: str, length: int = 24) -> str:
    """Обрати підрядок, який гарантовано є у тексті (з середини тексту)."""
    if not text:
        return ""
    start = max(0, (len(text) // 2) - (length // 2))
    # Розширюємо вправо, якщо попадаємо на переноси рядків/пробіли лише
    candidate = text[start:start + length]
    if not candidate.strip():
        # спробуємо інший зсув
        start = max(0, len(text) // 3)
        candidate = text[start:start + length]
    # Якщо раптом текст коротший за length
    if not candidate:
        candidate = text
    return candidate


def pick_missing_substring(text: str, base: str = "неіснуючий_підрядок") -> str:
    """Згенерувати підрядок, якого немає в тексті."""
    suffix = 1
    candidate = f"{base}_{suffix}"
    while candidate in text:
        suffix += 1
        candidate = f"{base}_{suffix}"
    return candidate


def measure(func, text: str, pattern: str, number: int = 50, repeat: int = 5) -> float:
    """Повертає середній час (сек) за декілька повторів."""
    t = timeit.repeat(lambda: func(text, pattern), number=number, repeat=repeat)
    # Середнє значення дозволяє згладити коливання
    return sum(t) / len(t)


def main():
    files = [
        ("files/file1.txt", "file1"),
        ("files/file2.txt", "file2"),
    ]

    algorithms = [
        ("Boyer-Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin-Karp", rabin_karp_search),
    ]

    results = {}

    for path, label in files:
        text = read_text(path)
        existing = pick_existing_substring(text)
        missing = pick_missing_substring(text)

        print(f"\n=== {label} ===")
        print(f"Довжина тексту: {len(text)} символів")
        print(f"Існуючий підрядок (приклад): {existing[:50]!r}")
        print(f"Вигаданий підрядок: {missing!r}")

        file_results = {}

        for name, func in algorithms:
            t_exist = measure(func, text, existing)
            t_missing = measure(func, text, missing)
            total = t_exist + t_missing
            file_results[name] = {
                "exist": t_exist,
                "missing": t_missing,
                "total": total,
            }
            print(
                f"{name:>12} | існуючий: {t_exist:.6f} c | вигаданий: {t_missing:.6f} c | разом: {total:.6f} c"
            )

        # Знайдемо найшвидший для цього файлу
        fastest_name = min(file_results, key=lambda k: file_results[k]["total"])
        print(f"Найшвидший для {label}: {fastest_name}\n")
        results[label] = file_results

    # Підсумок по обох файлах
    overall = {}
    for label, file_results in results.items():
        for name, data in file_results.items():
            overall[name] = overall.get(name, 0.0) + data["total"]

    overall_fastest = min(overall, key=overall.get)

    print("=== Підсумок (загалом) ===")
    for name in overall:
        print(f"{name:>12} | сумарний час: {overall[name]:.6f} c")
    print(f"Найшвидший загалом: {overall_fastest}")


if __name__ == "__main__":
    main()
