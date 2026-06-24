"""Utilities for working with collections (lists, dicts, sets)."""

from typing import Any


MAX_FLATTEN_DEPTH = 100


def flatten(nested_list: list, _depth: int = 0) -> list:
    if _depth > MAX_FLATTEN_DEPTH:
        raise RecursionError(
            f"Maximum flatten depth ({MAX_FLATTEN_DEPTH}) exceeded — "
            "input may be circular or excessively nested"
        )
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item, _depth + 1))
        else:
            result.append(item)
    return result


def chunk(lst: list, size: int) -> list[list]:
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique(lst: list) -> list:
    seen = set()
    result = []
    for item in lst:
        key = repr(item)
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result


def deep_merge(base: dict, override: dict) -> dict:
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def invert_dict(d: dict) -> dict:
    result = {}
    for k, v in d.items():
        if v in result:
            raise ValueError(
                f"Cannot invert: duplicate value {v!r} found for keys {result[v]!r} and {k!r}"
            )
        result[v] = k
    return result


def group_by(items: list[dict], key: str) -> dict[str, list[dict]]:
    groups: dict[str, list[dict]] = {}
    for i, item in enumerate(items):
        if key not in item:
            raise KeyError(
                f"Item at index {i} is missing required key {key!r}"
            )
        group_key = item[key]
        if group_key not in groups:
            groups[group_key] = []
        groups[group_key].append(item)
    return groups


def pluck(items: list[dict], key: str) -> list:
    return [item.get(key) for item in items]


def partition(lst: list, predicate) -> tuple[list, list]:
    if not callable(predicate):
        raise TypeError(
            f"predicate must be callable, got {type(predicate).__name__}"
        )
    true_list = []
    false_list = []
    for item in lst:
        if predicate(item):
            true_list.append(item)
        else:
            false_list.append(item)
    return true_list, false_list


def sliding_window(lst: list, size: int) -> list[list]:
    if size <= 0:
        raise ValueError("Window size must be positive")
    if size > len(lst):
        return []
    return [lst[i : i + size] for i in range(len(lst) - size + 1)]


def zip_dicts(*dicts: dict) -> dict[str, list]:
    all_keys = set()
    for d in dicts:
        all_keys.update(d.keys())
    result: dict[str, list] = {}
    for key in all_keys:
        result[key] = [d.get(key) for d in dicts]
    return result


def frequency(lst: list) -> dict[Any, int]:
    counts: dict[Any, int] = {}
    for item in lst:
        counts[item] = counts.get(item, 0) + 1
    return counts
