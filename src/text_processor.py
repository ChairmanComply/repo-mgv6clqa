"""Text processing and string manipulation utilities."""

import re

from src.shared import EMAIL_PATTERN, URL_PATTERN, count_frequency, deduplicate


def word_count(text: str) -> int:
    if not text or not text.strip():
        return 0
    return len(text.split())


def char_count(text: str, ignore_spaces: bool = False) -> int:
    if ignore_spaces:
        return len(text.replace(" ", ""))
    return len(text)


def reverse_string(text: str) -> str:
    return text[::-1]


def is_palindrome(text: str) -> bool:
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    return cleaned == cleaned[::-1]


def capitalize_words(text: str) -> str:
    return " ".join(word.capitalize() for word in text.split())


def count_vowels(text: str) -> int:
    return sum(1 for char in text.lower() if char in "aeiou")


def count_consonants(text: str) -> int:
    return sum(1 for char in text.lower() if char.isalpha() and char not in "aeiou")


def remove_duplicates(text: str) -> str:
    return "".join(deduplicate(text))


def frequency_analysis(text: str) -> dict[str, int]:
    return count_frequency(text.lower())


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    if len(text) <= max_length:
        return text
    if max_length <= len(suffix):
        return text[:max_length]
    return text[: max_length - len(suffix)] + suffix


def extract_emails(text: str) -> list[str]:
    return re.findall(EMAIL_PATTERN, text)


def extract_urls(text: str) -> list[str]:
    return re.findall(URL_PATTERN, text)


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def camel_to_snake(name: str) -> str:
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def snake_to_camel(name: str) -> str:
    components = name.split("_")
    return components[0] + "".join(x.title() for x in components[1:])
