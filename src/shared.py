"""Shared utilities and constants used across modules."""

import re
from collections import Counter
from typing import Any, Callable, Iterable, TypeVar

# ---------------------------------------------------------------------------
# Shared regex patterns (unanchored — usable for both validation and extraction)
# ---------------------------------------------------------------------------
EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
URL_PATTERN = r"https?://[^\s<>\"']+"

# ---------------------------------------------------------------------------
# Regex helpers
# ---------------------------------------------------------------------------

def matches_pattern(pattern: str, value: str, flags: int = 0) -> bool:
    """Return True if *value* fully matches the anchored *pattern*."""
    return bool(re.match(pattern, value, flags))


# ---------------------------------------------------------------------------
# Deduplication
# ---------------------------------------------------------------------------
T = TypeVar("T")


def deduplicate(
    items: Iterable[T],
    key_fn: Callable[[T], Any] | None = None,
) -> list[T]:
    """Remove duplicates from *items* while preserving first-seen order.

    *key_fn* is called on each element to produce the identity key used for
    duplicate detection.  When ``None``, the element itself is used as the key.
    """
    seen: set[Any] = set()
    result: list[T] = []
    for item in items:
        k = key_fn(item) if key_fn is not None else item
        if k not in seen:
            seen.add(k)
            result.append(item)
    return result


# ---------------------------------------------------------------------------
# Frequency counting
# ---------------------------------------------------------------------------

def count_frequency(items: Iterable[Any]) -> dict[Any, int]:
    """Return a ``{item: count}`` mapping for each element in *items*."""
    return dict(Counter(items))


# ---------------------------------------------------------------------------
# Formatting / cleaning
# ---------------------------------------------------------------------------

def strip_formatting(text: str, extra_chars: str = "") -> str:
    """Remove whitespace and any characters in *extra_chars* from *text*."""
    remove = set(extra_chars)
    return "".join(c for c in text if not c.isspace() and c not in remove)
