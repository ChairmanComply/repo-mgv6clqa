"""File system utility functions."""

import csv
import hashlib
import json
import os
from pathlib import Path

ALLOWED_HASH_ALGORITHMS = frozenset({"md5", "sha1", "sha224", "sha256", "sha384", "sha512"})


def _resolve_within_base(filepath: str, base_dir: str | None = None) -> str:
    """Resolve filepath and ensure it stays within base_dir (prevents path traversal).

    If base_dir is None, no containment check is performed (caller trusts the path).
    """
    resolved = os.path.realpath(filepath)
    if base_dir is not None:
        base = os.path.realpath(base_dir)
        if not resolved.startswith(base + os.sep) and resolved != base:
            raise ValueError(
                f"Path traversal detected: '{filepath}' resolves outside base directory"
            )
    return resolved


def read_json(filepath: str) -> dict:
    with open(filepath, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"Invalid JSON in '{filepath}': {exc}"
            ) from exc


def write_json(filepath: str, data: dict, indent: int = 2) -> None:
    with open(filepath, "w") as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath: str) -> list[dict]:
    with open(filepath, "r", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath: str, data: list[dict], fieldnames: list[str] | None = None) -> None:
    if not data:
        raise ValueError("Cannot write CSV: data list is empty")
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def read_lines(filepath: str) -> list[str]:
    with open(filepath, "r") as f:
        return [line.rstrip("\n") for line in f]


def write_lines(filepath: str, lines: list[str]) -> None:
    with open(filepath, "w") as f:
        for line in lines:
            f.write(line + "\n")


def file_checksum(filepath: str, algorithm: str = "sha256") -> str:
    if algorithm not in ALLOWED_HASH_ALGORITHMS:
        raise ValueError(
            f"Unsupported hash algorithm '{algorithm}'. "
            f"Allowed: {sorted(ALLOWED_HASH_ALGORITHMS)}"
        )
    h = hashlib.new(algorithm)
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_directory(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def list_files(directory: str, extension: str | None = None) -> list[str]:
    files = []
    for entry in os.listdir(directory):
        full_path = os.path.join(directory, entry)
        if os.path.isfile(full_path):
            if extension is None or entry.endswith(extension):
                files.append(full_path)
    return sorted(files)


def file_size(filepath: str) -> int:
    return os.path.getsize(filepath)


def get_extension(filepath: str) -> str:
    return Path(filepath).suffix


def safe_delete(filepath: str) -> bool:
    try:
        os.remove(filepath)
        return True
    except FileNotFoundError:
        return False


def find_files(directory: str, pattern: str) -> list[str]:
    resolved_dir = os.path.realpath(directory)
    results = []
    for p in Path(resolved_dir).rglob(pattern):
        rp = os.path.realpath(str(p))
        if rp.startswith(resolved_dir + os.sep) or rp == resolved_dir:
            results.append(str(p))
    return sorted(results)
