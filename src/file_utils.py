"""File system utility functions."""

import csv
import hashlib
import json
import os
from pathlib import Path


def read_json(filepath: str) -> dict:
    with open(filepath, "r") as f:
        return json.load(f)


def write_json(filepath: str, data: dict, indent: int = 2) -> None:
    with open(filepath, "w") as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath: str) -> list[dict]:
    with open(filepath, "r", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath: str, data: list[dict], fieldnames: list[str] | None = None) -> None:
    if not data:
        return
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
    except OSError:
        return False


def find_files(directory: str, pattern: str) -> list[str]:
    return sorted(str(p) for p in Path(directory).rglob(pattern))
