"""Byte-faithful text I/O: UTF-8, and no newline translation (Windows would turn \n into \r\n)."""

from pathlib import Path


def read_exact(path: Path) -> str:
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def write_exact(path: Path, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
