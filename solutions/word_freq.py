import re


def count_words(text: str) -> dict[str, int]:
    words = re.findall(r"[a-zA-Z0-9']+", text.lower())
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def top_n(text: str, n: int) -> list[tuple[str, int]]:
    if n <= 0:
        raise ValueError("n must be strictly positive")
    freq = count_words(text)
    sorted_words = sorted(freq.items(), key=lambda x: (-x[1], x[0]))
    return sorted_words[:n]


def frequency_report(text: str) -> str:
    freq = count_words(text)
    if not freq:
        return "No words found."
    sorted_words = sorted(freq.items(), key=lambda x: (-x[1], x[0]))
    total = sum(freq.values())
    lines = [f"Total words: {total}", ""]
    for word, count in sorted_words:
        bar = '#' * count
        lines.append(f"{word:<20} {count:>4}  {bar}")
    return "\n".join(lines)
